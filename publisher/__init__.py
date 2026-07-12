"""Publisher package for AI Social Media Agent."""

from publisher.facebook_publisher import FacebookPublisher, FacebookPublisherError

__all__ = [
    "FacebookPublisher",
    "FacebookPublisherError",
]
