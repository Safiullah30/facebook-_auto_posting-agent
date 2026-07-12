"""
OpenRouter LLM client for AI Social Media Agent.

Provides a reusable HTTP client for making LLM API calls to OpenRouter with
built-in retry logic, error handling, and response parsing.
"""

import logging
import requests
import time
from typing import Dict, Any, Optional, List
from config import OpenRouterConfig

logger = logging.getLogger(__name__)


class OpenRouterError(Exception):
    """Base exception for OpenRouter client errors."""
    pass


class OpenRouterClient:
    """
    Client for interacting with OpenRouter API.

    Handles:
    - LLM text generation requests
    - Automatic retry with exponential backoff for transient failures
    - Structured error handling and logging
    - Response parsing and validation
    """

    def __init__(self, config: OpenRouterConfig):
        """
        Initialize OpenRouter client.

        Args:
            config: OpenRouterConfig with API key and parameters
        """
        self.config = config
        self.api_key = config.api_key
        self.base_url = config.base_url
        self.model = config.model
        self.temperature = config.temperature
        self.max_tokens = config.max_tokens
        self.timeout = config.timeout
        self.max_retries = config.max_retries

    def generate(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        system_message: Optional[str] = None
    ) -> str:
        """
        Generate text using OpenRouter API with retry logic.

        Args:
            prompt: The user prompt to send to the model
            temperature: Optional override for temperature parameter
            max_tokens: Optional override for max tokens
            system_message: Optional system message for the model

        Returns:
            Generated text response from the model

        Raises:
            OpenRouterError: If all retries are exhausted or API returns error
        """
        temp = temperature if temperature is not None else self.temperature
        tokens = max_tokens if max_tokens is not None else self.max_tokens

        messages = []
        if system_message:
            messages.append({"role": "system", "content": system_message})
        messages.append({"role": "user", "content": prompt})

        last_error = None
        for attempt in range(1, self.max_retries + 1):
            try:
                logger.debug(f"OpenRouter API call attempt {attempt}/{self.max_retries}")

                response = self._make_request(
                    messages=messages,
                    temperature=temp,
                    max_tokens=tokens
                )

                content = response.get("choices", [{}])[0].get("message", {}).get("content", "").strip()

                if not content:
                    logger.warning("Empty response received from OpenRouter API")
                    raise OpenRouterError("Empty response from API")

                logger.debug(f"OpenRouter API call succeeded on attempt {attempt}")
                return content

            except requests.exceptions.Timeout:
                last_error = OpenRouterError(f"API timeout on attempt {attempt}")
                logger.warning(f"OpenRouter timeout on attempt {attempt} - retrying...")

            except requests.exceptions.ConnectionError as e:
                last_error = OpenRouterError(f"Connection error on attempt {attempt}: {str(e)}")
                logger.warning(f"OpenRouter connection error on attempt {attempt} - retrying...")

            except requests.exceptions.HTTPError as e:
                status_code = e.response.status_code if hasattr(e, 'response') else "unknown"

                # Rate limit or temporary server error - retry
                if status_code in [429, 500, 502, 503]:
                    last_error = OpenRouterError(f"API error {status_code} on attempt {attempt}")
                    logger.warning(f"OpenRouter error {status_code} on attempt {attempt} - retrying...")

                # Authentication or permanent error - don't retry
                else:
                    error_msg = f"HTTP {status_code}: {str(e)}"
                    logger.error(f"OpenRouter API error: {error_msg}")
                    raise OpenRouterError(error_msg)

            except requests.exceptions.RequestException as e:
                last_error = OpenRouterError(f"Request error on attempt {attempt}: {str(e)}")
                logger.warning(f"OpenRouter request error on attempt {attempt} - retrying...")

            except Exception as e:
                error_msg = f"Unexpected error: {type(e).__name__} - {str(e)}"
                logger.error(error_msg, exc_info=True)
                raise OpenRouterError(error_msg)

            # Exponential backoff: 1s, 2s, 4s
            if attempt < self.max_retries:
                wait_time = 2 ** (attempt - 1)
                logger.debug(f"Waiting {wait_time}s before retry...")
                time.sleep(wait_time)

        # All retries exhausted
        error_msg = f"Failed after {self.max_retries} attempts. Last error: {last_error}"
        logger.error(error_msg)
        raise OpenRouterError(error_msg)

    def _make_request(
        self,
        messages: List[Dict[str, str]],
        temperature: float,
        max_tokens: int
    ) -> Dict[str, Any]:
        """
        Make HTTP request to OpenRouter API.

        Args:
            messages: List of message dicts with role and content
            temperature: Temperature parameter for generation
            max_tokens: Maximum tokens to generate

        Returns:
            Parsed JSON response from API

        Raises:
            requests.exceptions.RequestException: On network/HTTP errors
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }

        logger.debug(f"Making request to {self.base_url}/chat/completions")

        response = requests.post(
            f"{self.base_url}/chat/completions",
            headers=headers,
            json=payload,
            timeout=self.timeout
        )

        response.raise_for_status()  # Raise exception for bad status codes
        return response.json()

    def validate_connection(self) -> bool:
        """
        Validate that the API connection works.

        Returns:
            True if connection is valid, False otherwise
        """
        try:
            logger.info("Validating OpenRouter connection...")
            response = self.generate(
                prompt="Say 'OK'",
                max_tokens=10
            )
            if "OK" in response or "ok" in response.lower():
                logger.info("OpenRouter connection validated successfully")
                return True
            else:
                logger.warning("OpenRouter returned unexpected validation response")
                return False
        except Exception as e:
            logger.error(f"Failed to validate OpenRouter connection: {str(e)}")
            return False
