"""
Facebook publisher service for AI Social Media Agent.

Handles publishing posts and images to Facebook using the Graph API with
native image upload support and text-only fallback.
"""

import logging
import requests
from io import BytesIO
from typing import Dict, Any, Optional
from config import FacebookConfig

logger = logging.getLogger(__name__)


class FacebookPublisherError(Exception):
    """Base exception for Facebook publisher errors."""
    pass


class FacebookPublisher:
    """
    Publishes content to Facebook pages using Graph API.

    Handles:
    - Native image uploads with captions
    - Text-only fallback when image upload fails
    - Detailed error handling and logging
    - Structured responses with post IDs
    """

    def __init__(self, config: FacebookConfig):
        """
        Initialize Facebook publisher.

        Args:
            config: FacebookConfig with API credentials and parameters
        """
        self.config = config
        self.api_version = config.api_version
        self.page_id = config.page_id
        self.access_token = config.access_token
        self.timeout = config.timeout

    def publish(
        self,
        message: str,
        image_url: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Publish a post to Facebook with optional image.

        Attempts native image upload first, falls back to text-only if needed.

        Args:
            message: Text content of the post
            image_url: Optional URL to download and upload as native image

        Returns:
            Dictionary with:
            - success (bool): Whether publishing succeeded
            - post_id (str): Facebook post ID if successful
            - error (str): Error message if failed
        """
        logger.info(f"Publishing to Facebook page {self.page_id}")

        # Validate inputs
        validation_result = self._validate_inputs(message)
        if not validation_result["valid"]:
            logger.error(f"Validation failed: {validation_result['error']}")
            return {
                "success": False,
                "post_id": None,
                "error": validation_result["error"]
            }

        # Try image upload path if image URL provided
        if image_url and image_url.strip():
            logger.info(f"Attempting native image upload: {image_url[:50]}...")
            result = self._publish_with_image(message, image_url)
            if result["success"]:
                return result
            # Fall through to text-only if image upload fails
            logger.info("Image upload failed, falling back to text-only post")

        # Publish text only
        logger.info("Publishing text-only post to Facebook")
        return self._publish_text_only(message)

    def _validate_inputs(self, message: str) -> Dict[str, Any]:
        """
        Validate publishing parameters.

        Args:
            message: Post message to validate

        Returns:
            Dictionary with valid (bool) and error (str) if invalid
        """
        if not self.page_id or not self.access_token:
            return {
                "valid": False,
                "error": "Missing Facebook credentials (page_id or access_token)"
            }

        if not message or not message.strip():
            return {
                "valid": False,
                "error": "Message is empty"
            }

        return {"valid": True, "error": None}

    def _publish_with_image(self, message: str, image_url: str) -> Dict[str, Any]:
        """
        Publish post with native image upload.

        Args:
            message: Caption for the image
            image_url: URL to download image from

        Returns:
            Result dictionary with success, post_id, error
        """
        try:
            # Download image
            logger.debug(f"Downloading image from {image_url}")
            img_response = requests.get(image_url, timeout=self.timeout)

            if img_response.status_code != 200:
                logger.warning(f"Failed to download image: HTTP {img_response.status_code}")
                return {
                    "success": False,
                    "post_id": None,
                    "error": f"Failed to download image: HTTP {img_response.status_code}"
                }

            # Prepare multipart upload
            url = f"https://graph.facebook.com/{self.api_version}/{self.page_id}/photos"
            files = {
                'source': ('image.png', BytesIO(img_response.content), 'image/png')
            }
            data = {
                'caption': message,
                'access_token': self.access_token
            }

            logger.debug(f"Uploading native image to {url}")
            response = requests.post(url, files=files, data=data, timeout=self.timeout)
            response.raise_for_status()

            response_data = response.json()

            # Check for API errors in response
            if "error" in response_data:
                error_msg = response_data["error"].get("message", "Unknown error")
                logger.error(f"Facebook API error: {error_msg}")
                return {
                    "success": False,
                    "post_id": None,
                    "error": f"Facebook API error: {error_msg}"
                }

            post_id = response_data.get("id")
            logger.info(f"Native image published successfully. Photo ID: {post_id}")
            return {
                "success": True,
                "post_id": post_id,
                "error": None
            }

        except requests.exceptions.Timeout:
            error = "Request timeout (image download or upload took too long)"
            logger.warning(f"Image publish timeout: {error}")
            return {
                "success": False,
                "post_id": None,
                "error": error
            }

        except requests.exceptions.HTTPError as e:
            error = f"HTTP error {e.response.status_code}: {e.response.text}"
            logger.warning(f"Image publish HTTP error: {error}")
            return {
                "success": False,
                "post_id": None,
                "error": error
            }

        except Exception as e:
            error = f"Unexpected error during image upload: {type(e).__name__} - {str(e)}"
            logger.warning(error, exc_info=True)
            return {
                "success": False,
                "post_id": None,
                "error": error
            }

    def _publish_text_only(self, message: str) -> Dict[str, Any]:
        """
        Publish text-only post to Facebook feed.

        Args:
            message: Post message

        Returns:
            Result dictionary with success, post_id, error
        """
        try:
            url = f"https://graph.facebook.com/{self.api_version}/{self.page_id}/feed"
            params = {
                "message": message,
                "access_token": self.access_token
            }

            logger.debug(f"Publishing text-only post to {url}")
            response = requests.post(url, data=params, timeout=self.timeout)
            response.raise_for_status()

            response_data = response.json()

            # Check for API errors in response
            if "error" in response_data:
                error_msg = response_data["error"].get("message", "Unknown error")
                logger.error(f"Facebook API error: {error_msg}")
                return {
                    "success": False,
                    "post_id": None,
                    "error": f"Facebook API error: {error_msg}"
                }

            post_id = response_data.get("id")
            logger.info(f"Text post published successfully. Post ID: {post_id}")
            return {
                "success": True,
                "post_id": post_id,
                "error": None
            }

        except requests.exceptions.Timeout:
            error = "Request timeout (posting took too long)"
            logger.error(f"Text publish timeout: {error}")
            return {
                "success": False,
                "post_id": None,
                "error": error
            }

        except requests.exceptions.HTTPError as e:
            error = f"HTTP error {e.response.status_code}: {e.response.text}"
            logger.error(f"Text publish HTTP error: {error}")
            return {
                "success": False,
                "post_id": None,
                "error": error
            }

        except requests.exceptions.RequestException as e:
            error = f"Request failed: {str(e)}"
            logger.error(f"Text publish request error: {error}")
            return {
                "success": False,
                "post_id": None,
                "error": error
            }

        except Exception as e:
            error = f"Unexpected error: {type(e).__name__} - {str(e)}"
            logger.error(error, exc_info=True)
            return {
                "success": False,
                "post_id": None,
                "error": error
            }
