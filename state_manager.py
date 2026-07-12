"""
State Manager for AI Social Media Agent.

Manages application state including tracking of posted topics to prevent duplicates.
Provides persistent storage and retrieval of state across runs.
"""

import logging
import json
import os
from typing import List, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)


class StateManager:
    """
    Manages application state and persistence.

    Responsibilities:
    - Load previously posted topics from JSON file
    - Save new topics after publishing
    - Prevent duplicate topics
    - Track publishing history
    """

    def __init__(self, state_file: str = "posted_topics.json"):
        """
        Initialize State Manager.

        Args:
            state_file: Path to JSON file for storing posted topics
        """
        self.state_file = state_file
        self.posted_topics = self._load_posted_topics()
        logger.info(f"StateManager initialized with {len(self.posted_topics)} previously posted topics")

    def get_posted_topics(self) -> List[str]:
        """
        Get list of all previously posted topics.

        Returns:
            List of topic strings
        """
        return self.posted_topics.copy()

    def add_posted_topic(self, topic: str) -> None:
        """
        Add a topic to the posted topics list and save to file.

        Args:
            topic: Topic string to add
        """
        if not topic:
            logger.warning("StateManager: Attempt to add empty topic")
            return

        # Check if topic already exists (case-insensitive)
        if any(t.lower() == topic.lower() for t in self.posted_topics):
            logger.warning(f"StateManager: Topic already posted: '{topic}'")
            return

        self.posted_topics.append(topic)
        self._save_posted_topics()
        logger.info(f"StateManager: Added topic '{topic}' to posted topics (total: {len(self.posted_topics)})")

    def is_topic_posted(self, topic: str) -> bool:
        """
        Check if a topic has been posted before.

        Args:
            topic: Topic string to check

        Returns:
            True if topic was posted before, False otherwise
        """
        return any(t.lower() == topic.lower() for t in self.posted_topics)

    def _load_posted_topics(self) -> List[str]:
        """
        Load posted topics from JSON file.

        Returns:
            List of previously posted topics, or empty list if file doesn't exist
        """
        if not os.path.exists(self.state_file):
            logger.info(f"StateManager: State file not found at {self.state_file}, starting fresh")
            return []

        try:
            with open(self.state_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

                # Handle both list and dict formats
                if isinstance(data, list):
                    topics = [str(item) for item in data if item]
                    logger.info(f"StateManager: Loaded {len(topics)} posted topics from {self.state_file}")
                    return topics
                else:
                    logger.warning(f"StateManager: Unexpected format in {self.state_file}, starting fresh")
                    return []

        except json.JSONDecodeError as e:
            logger.error(f"StateManager: JSON decode error in {self.state_file}: {str(e)}")
            return []
        except Exception as e:
            logger.error(f"StateManager: Error loading posted topics: {type(e).__name__} - {str(e)}")
            return []

    def _save_posted_topics(self) -> None:
        """
        Save posted topics to JSON file.
        """
        try:
            with open(self.state_file, 'w', encoding='utf-8') as f:
                json.dump(self.posted_topics, f, indent=4, ensure_ascii=False)
            logger.debug(f"StateManager: Saved {len(self.posted_topics)} topics to {self.state_file}")

        except Exception as e:
            logger.error(f"StateManager: Error saving posted topics: {type(e).__name__} - {str(e)}")

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about posted topics.

        Returns:
            Dictionary with statistics
        """
        return {
            "total_posted": len(self.posted_topics),
            "state_file": self.state_file,
            "timestamp": datetime.now().isoformat()
        }
