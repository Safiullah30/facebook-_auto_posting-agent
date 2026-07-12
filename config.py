"""
Configuration management for AI Social Media Agent.

Centralizes environment variable loading, validation, and type-safe configuration
using Pydantic dataclasses. Fails fast if required variables are missing.
"""

import os
import logging
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

logger = logging.getLogger(__name__)


@dataclass
class GeminiConfig:
    """Configuration for Google Gemini LLM API (deprecated - use DeepSeekConfig)."""
    api_key: str
    model: str = "gemini-2.0-flash"
    temperature: float = 0.7
    max_tokens: int = 1500
    timeout: int = 30
    max_retries: int = 3


@dataclass
class DeepSeekConfig:
    """Configuration for DeepSeek LLM API."""
    api_key: str
    model: str = "deepseek-chat"
    temperature: float = 0.7
    max_tokens: int = 1500
    timeout: int = 30
    max_retries: int = 3


@dataclass
class OpenRouterConfig:
    """Configuration for OpenRouter LLM API (deprecated - use GeminiConfig)."""
    api_key: str
    base_url: str = "https://openrouter.io/api/v1"
    model: str = "openai/gpt-4-turbo"
    temperature: float = 0.7
    max_tokens: int = 1500
    timeout: int = 30
    max_retries: int = 3


@dataclass
class FacebookConfig:
    """Configuration for Facebook Graph API."""
    api_version: str = "v19.0"
    page_id: str = ""
    access_token: str = ""
    timeout: int = 10


@dataclass
class ImageGeneratorConfig:
    """Configuration for image generation service."""
    provider: str = "placeholder"  # "placeholder", "openai", "together_ai"
    api_key: Optional[str] = None
    model: str = "dall-e-3"


@dataclass
class AppConfig:
    """Main application configuration."""
    deepseek: DeepSeekConfig
    facebook: FacebookConfig
    image_generator: ImageGeneratorConfig
    log_level: str = "INFO"
    posted_topics_file: str = "posted_topics.json"


def load_config() -> AppConfig:
    """
    Load and validate application configuration from environment variables.

    Returns:
        AppConfig: Validated configuration object

    Raises:
        ValueError: If required environment variables are missing
    """
    # Load required DeepSeek config
    deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
    if not deepseek_api_key:
        logger.error("DEEPSEEK_API_KEY is not set in .env file")
        raise ValueError("DEEPSEEK_API_KEY environment variable is required")

    # Load required Facebook config
    facebook_token = os.getenv("FACEBOOK_ACCESS_TOKEN")
    facebook_page_id = os.getenv("FACEBOOK_PAGE_ID")

    if not facebook_token:
        logger.warning("FACEBOOK_ACCESS_TOKEN is not set - Facebook publishing will be disabled")
    if not facebook_page_id:
        logger.warning("FACEBOOK_PAGE_ID is not set - Facebook publishing will be disabled")

    # Load optional image generator config
    image_provider = os.getenv("IMAGE_GENERATOR_PROVIDER", "placeholder")
    image_api_key = os.getenv("IMAGE_API_KEY")

    # Create config objects
    deepseek_config = DeepSeekConfig(api_key=deepseek_api_key)
    facebook_config = FacebookConfig(
        page_id=facebook_page_id or "",
        access_token=facebook_token or ""
    )
    image_config = ImageGeneratorConfig(
        provider=image_provider,
        api_key=image_api_key
    )

    log_level = os.getenv("LOG_LEVEL", "INFO").upper()

    config = AppConfig(
        deepseek=deepseek_config,
        facebook=facebook_config,
        image_generator=image_config,
        log_level=log_level
    )

    logger.info("Configuration loaded successfully")
    logger.debug(f"Using DeepSeek model: {config.deepseek.model}")
    logger.debug(f"Using image generator provider: {config.image_generator.provider}")

    return config


def setup_logging(log_level: str = "INFO") -> None:
    """
    Configure logging for the application.

    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    """
    log_format = '%(asctime)s - %(levelname)s - [%(name)s] - %(message)s'
    logging.basicConfig(
        level=getattr(logging, log_level.upper(), logging.INFO),
        format=log_format
    )
