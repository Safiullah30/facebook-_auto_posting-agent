"""
Image generation service for AI Social Media Agent.

Provides an abstract interface for image generation with support for multiple
providers (placeholder, OpenAI, Together AI, etc.). Easy to swap providers.
"""

import logging
from abc import ABC, abstractmethod
from typing import Optional
from config import ImageGeneratorConfig

logger = logging.getLogger(__name__)


class ImageGenerator(ABC):
    """Abstract base class for image generation providers."""

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """
        Generate an image from a text prompt.

        Args:
            prompt: Detailed text description of the desired image

        Returns:
            URL or path to the generated image

        Raises:
            Exception: If image generation fails
        """
        pass


class PlaceholderImageGenerator(ImageGenerator):
    """
    Placeholder image generator for development/testing.

    Returns placeholder images without requiring API keys or making external calls.
    Useful for testing the workflow before integrating real image generation.
    """

    def generate(self, prompt: str) -> str:
        """
        Generate a placeholder image URL.

        Args:
            prompt: Image description (used in placeholder text)

        Returns:
            Placeholder image URL via placeholder.com service
        """
        # Create a clean prompt for the placeholder URL
        safe_prompt = prompt[:50].replace(" ", "+")

        # Use placeholder.com service to generate dynamic placeholder images
        placeholder_url = f"https://via.placeholder.com/1080x1080?text=AI+{safe_prompt}"

        logger.info(f"Generated placeholder image URL for prompt: {prompt[:40]}...")
        return placeholder_url


class OpenAIImageGenerator(ImageGenerator):
    """Image generation using OpenAI's DALL-E API."""

    def __init__(self, api_key: str, model: str = "dall-e-3"):
        """
        Initialize OpenAI image generator.

        Args:
            api_key: OpenAI API key
            model: Model to use (dall-e-3 or dall-e-2)
        """
        self.api_key = api_key
        self.model = model

    def generate(self, prompt: str) -> str:
        """
        Generate an image using OpenAI DALL-E.

        Args:
            prompt: Image description

        Returns:
            URL to the generated image

        Raises:
            Exception: If API call fails
        """
        try:
            import openai
            client = openai.OpenAI(api_key=self.api_key)

            response = client.images.generate(
                model=self.model,
                prompt=prompt,
                n=1,
                size="1024x1024",
                quality="standard"
            )

            image_url = response.data[0].url
            logger.info(f"Generated image with {self.model}")
            return image_url

        except ImportError:
            logger.error("openai package not installed. Install with: pip install openai")
            raise
        except Exception as e:
            logger.error(f"Failed to generate image with {self.model}: {str(e)}")
            raise


class TogetherAIImageGenerator(ImageGenerator):
    """Image generation using Together AI."""

    def __init__(self, api_key: str, model: str = "black-forest-labs/FLUX.1-dev"):
        """
        Initialize Together AI image generator.

        Args:
            api_key: Together AI API key
            model: Model to use (e.g., black-forest-labs/FLUX.1-dev)
        """
        self.api_key = api_key
        self.model = model

    def generate(self, prompt: str) -> str:
        """
        Generate an image using Together AI.

        Args:
            prompt: Image description

        Returns:
            URL to the generated image

        Raises:
            Exception: If API call fails
        """
        try:
            import together
            client = together.Together(api_key=self.api_key)

            response = client.images.generate(
                model=self.model,
                prompt=prompt,
                width=1080,
                height=1080,
                steps=20,
                seed=0
            )

            image_url = response.data[0].url
            logger.info(f"Generated image with {self.model}")
            return image_url

        except ImportError:
            logger.error("together package not installed. Install with: pip install together")
            raise
        except Exception as e:
            logger.error(f"Failed to generate image with {self.model}: {str(e)}")
            raise


def create_image_generator(config: ImageGeneratorConfig) -> ImageGenerator:
    """
    Factory function to create an image generator based on configuration.

    Args:
        config: ImageGeneratorConfig with provider and API credentials

    Returns:
        ImageGenerator instance for the configured provider

    Raises:
        ValueError: If provider is not supported
    """
    provider = config.provider.lower()

    if provider == "placeholder":
        logger.info("Using PlaceholderImageGenerator (development/testing mode)")
        return PlaceholderImageGenerator()

    elif provider == "openai":
        if not config.api_key:
            logger.error("OpenAI provider selected but IMAGE_API_KEY not set")
            raise ValueError("IMAGE_API_KEY required for OpenAI image generation")
        logger.info("Using OpenAIImageGenerator")
        return OpenAIImageGenerator(api_key=config.api_key, model=config.model)

    elif provider == "together_ai":
        if not config.api_key:
            logger.error("Together AI provider selected but IMAGE_API_KEY not set")
            raise ValueError("IMAGE_API_KEY required for Together AI image generation")
        logger.info("Using TogetherAIImageGenerator")
        return TogetherAIImageGenerator(api_key=config.api_key, model=config.model)

    else:
        raise ValueError(f"Unsupported image generator provider: {provider}")
