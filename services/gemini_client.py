"""
Gemini LLM client for AI Social Media Agent.

Provides a reusable client for making LLM API calls to Google Gemini API with
built-in retry logic, error handling, and response parsing.
"""

import logging
import time
from typing import Dict, Any, Optional, List
from config import GeminiConfig
import google.generativeai as genai
from google.api_core import retry

logger = logging.getLogger(__name__)


class GeminiError(Exception):
    """Base exception for Gemini client errors."""
    pass


class GeminiClient:
    """
    Client for interacting with Google Gemini API.

    Handles:
    - LLM text generation requests
    - Automatic retry with exponential backoff for transient failures
    - Structured error handling and logging
    - Response parsing and validation
    """

    def __init__(self, config: GeminiConfig):
        """
        Initialize Gemini client.

        Args:
            config: GeminiConfig with API key and parameters
        """
        self.config = config
        self.api_key = config.api_key
        self.model_name = config.model
        self.temperature = config.temperature
        self.max_tokens = config.max_tokens
        self.timeout = config.timeout
        self.max_retries = config.max_retries

        # Configure Gemini API
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(self.model_name)

    def generate(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        system_message: Optional[str] = None
    ) -> str:
        """
        Generate text using Gemini API with retry logic.

        Args:
            prompt: The user prompt to send to the model
            temperature: Optional override for temperature parameter
            max_tokens: Optional override for max tokens
            system_message: Optional system message for the model

        Returns:
            Generated text response from the model

        Raises:
            GeminiError: If all retries are exhausted or API returns error
        """
        temp = temperature if temperature is not None else self.temperature
        tokens = max_tokens if max_tokens is not None else self.max_tokens

        # Build the full message
        if system_message:
            full_prompt = f"{system_message}\n\n{prompt}"
        else:
            full_prompt = prompt

        last_error = None
        for attempt in range(1, self.max_retries + 1):
            try:
                logger.debug(f"Gemini API call attempt {attempt}/{self.max_retries}")

                response = self._make_request(
                    prompt=full_prompt,
                    temperature=temp,
                    max_tokens=tokens
                )

                content = response.strip()

                if not content:
                    logger.warning("Empty response received from Gemini API")
                    raise GeminiError("Empty response from API")

                logger.debug(f"Gemini API call succeeded on attempt {attempt}")
                return content

            except Exception as e:
                error_str = str(e)

                # Check if it's a rate limit or temporary error
                if any(code in error_str for code in ["429", "500", "502", "503", "RESOURCE_EXHAUSTED", "DEADLINE_EXCEEDED"]):
                    last_error = GeminiError(f"Temporary API error on attempt {attempt}: {error_str}")
                    logger.warning(f"Gemini temporary error on attempt {attempt} - retrying... {error_str}")

                # Authentication or permanent error - don't retry
                elif any(code in error_str for code in ["401", "403", "PERMISSION_DENIED", "UNAUTHENTICATED"]):
                    error_msg = f"Authentication error: {error_str}"
                    logger.error(f"Gemini API error: {error_msg}")
                    raise GeminiError(error_msg)

                else:
                    last_error = GeminiError(f"Error on attempt {attempt}: {error_str}")
                    logger.warning(f"Gemini error on attempt {attempt} - retrying... {error_str}")

                # Exponential backoff: 1s, 2s, 4s
                if attempt < self.max_retries:
                    wait_time = 2 ** (attempt - 1)
                    logger.debug(f"Waiting {wait_time}s before retry...")
                    time.sleep(wait_time)

        # All retries exhausted
        error_msg = f"Failed after {self.max_retries} attempts. Last error: {last_error}"
        logger.error(error_msg)
        raise GeminiError(error_msg)

    def _make_request(
        self,
        prompt: str,
        temperature: float,
        max_tokens: int
    ) -> str:
        """
        Make request to Gemini API.

        Args:
            prompt: The prompt to send
            temperature: Temperature parameter for generation
            max_tokens: Maximum tokens to generate

        Returns:
            Text response from API

        Raises:
            Exception: On API errors
        """
        logger.debug(f"Making request to Gemini API with model {self.model_name}")

        generation_config = {
            "temperature": temperature,
            "max_output_tokens": max_tokens,
        }

        response = self.model.generate_content(
            prompt,
            generation_config=generation_config,
            request_options={"timeout": self.timeout}
        )

        if not response.text:
            raise GeminiError("Empty response from Gemini API")

        return response.text

    def validate_connection(self) -> bool:
        """
        Validate that the API connection works.

        Returns:
            True if connection is valid, False otherwise
        """
        try:
            logger.info("Validating Gemini connection...")
            response = self.generate(
                prompt="Say 'OK'",
                max_tokens=10
            )
            if "OK" in response or "ok" in response.lower():
                logger.info("Gemini connection validated successfully")
                return True
            else:
                logger.warning("Gemini returned unexpected validation response")
                return False
        except Exception as e:
            logger.error(f"Failed to validate Gemini connection: {str(e)}")
            return False
