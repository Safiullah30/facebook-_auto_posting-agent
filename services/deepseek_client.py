"""
DeepSeek LLM client for AI Social Media Agent.

Provides a reusable client for making LLM API calls to DeepSeek API with
built-in retry logic, error handling, and response parsing.
DeepSeek uses OpenAI-compatible API interface.
"""

import logging
import time
from typing import Optional
import requests

logger = logging.getLogger(__name__)


class DeepSeekError(Exception):
    """Base exception for DeepSeek client errors."""
    pass


class DeepSeekClient:
    """
    Client for interacting with DeepSeek API.

    Uses OpenAI-compatible API interface.
    Handles:
    - LLM text generation requests
    - Automatic retry with exponential backoff
    - Structured error handling and logging
    - Response parsing and validation
    """

    def __init__(self, api_key: str, model: str = "deepseek-chat",
                 temperature: float = 0.7, max_tokens: int = 1500,
                 timeout: int = 30, max_retries: int = 3):
        """
        Initialize DeepSeek client.

        Args:
            api_key: DeepSeek API key
            model: Model name (default: deepseek-chat)
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum tokens to generate
            timeout: Request timeout in seconds
            max_retries: Number of retries for failed requests
        """
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.timeout = timeout
        self.max_retries = max_retries
        self.base_url = "https://api.deepseek.com/v1"

        logger.info(f"DeepSeekClient initialized with model: {self.model}")

    def generate(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        system_message: Optional[str] = None
    ) -> str:
        """
        Generate text using DeepSeek API with retry logic.

        Args:
            prompt: The user prompt
            temperature: Optional override for temperature
            max_tokens: Optional override for max tokens
            system_message: Optional system message

        Returns:
            Generated text response

        Raises:
            DeepSeekError: If all retries exhausted or API error
        """
        temp = temperature if temperature is not None else self.temperature
        tokens = max_tokens if max_tokens is not None else self.max_tokens

        # Build messages
        messages = []
        if system_message:
            messages.append({"role": "system", "content": system_message})
        messages.append({"role": "user", "content": prompt})

        last_error = None
        for attempt in range(1, self.max_retries + 1):
            try:
                logger.debug(f"DeepSeek API call attempt {attempt}/{self.max_retries}")

                response = self._make_request(
                    messages=messages,
                    temperature=temp,
                    max_tokens=tokens
                )

                content = response.strip()

                if not content:
                    logger.warning("Empty response from DeepSeek API")
                    raise DeepSeekError("Empty response from API")

                logger.debug(f"DeepSeek API call succeeded on attempt {attempt}")
                return content

            except Exception as e:
                error_str = str(e)

                # Check for rate limit or temporary errors
                if any(code in error_str for code in ["429", "500", "502", "503"]):
                    last_error = DeepSeekError(f"Temporary API error on attempt {attempt}: {error_str}")
                    logger.warning(f"DeepSeek temporary error on attempt {attempt} - retrying... {error_str}")

                # Auth errors - don't retry
                elif any(code in error_str for code in ["401", "403", "Unauthorized", "Invalid API key"]):
                    error_msg = f"Authentication error: {error_str}"
                    logger.error(f"DeepSeek API error: {error_msg}")
                    raise DeepSeekError(error_msg)

                else:
                    last_error = DeepSeekError(f"Error on attempt {attempt}: {error_str}")
                    logger.warning(f"DeepSeek error on attempt {attempt} - retrying... {error_str}")

                # Exponential backoff
                if attempt < self.max_retries:
                    wait_time = 2 ** (attempt - 1)
                    logger.debug(f"Waiting {wait_time}s before retry...")
                    time.sleep(wait_time)

        # All retries exhausted
        error_msg = f"Failed after {self.max_retries} attempts. Last error: {last_error}"
        logger.error(error_msg)
        raise DeepSeekError(error_msg)

    def _make_request(self, messages: list, temperature: float, max_tokens: int) -> str:
        """
        Make request to DeepSeek API.

        Args:
            messages: List of message dicts
            temperature: Temperature parameter
            max_tokens: Max tokens to generate

        Returns:
            Text response from API

        Raises:
            Exception: On API errors
        """
        logger.debug(f"Making request to DeepSeek API with model {self.model}")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                json=payload,
                headers=headers,
                timeout=self.timeout
            )

            if response.status_code != 200:
                error_msg = f"HTTP {response.status_code}: {response.text}"
                logger.error(f"DeepSeek API error: {error_msg}")
                raise DeepSeekError(error_msg)

            data = response.json()

            if "error" in data:
                error_msg = f"API Error: {data['error']}"
                logger.error(f"DeepSeek API error: {error_msg}")
                raise DeepSeekError(error_msg)

            if "choices" not in data or len(data["choices"]) == 0:
                raise DeepSeekError("No choices in API response")

            text = data["choices"][0]["message"]["content"]

            if not text:
                raise DeepSeekError("Empty response content from DeepSeek API")

            return text

        except requests.exceptions.RequestException as e:
            logger.error(f"Request error: {str(e)}")
            raise DeepSeekError(f"Request error: {str(e)}")

    def validate_connection(self) -> bool:
        """
        Validate that the API connection works.

        Returns:
            True if connection is valid, False otherwise
        """
        try:
            logger.info("Validating DeepSeek connection...")
            response = self.generate(
                prompt="Say 'OK'",
                max_tokens=10
            )
            if "OK" in response or "ok" in response.lower():
                logger.info("DeepSeek connection validated successfully")
                return True
            else:
                logger.warning("DeepSeek returned unexpected validation response")
                return False
        except Exception as e:
            logger.error(f"Failed to validate DeepSeek connection: {str(e)}")
            return False
