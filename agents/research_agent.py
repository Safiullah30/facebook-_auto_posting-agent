"""
Research Agent for AI Social Media Agent.

Discovers unique AI topics by searching for the latest trends and innovations.
Uses Gemini to generate fresh, engaging topics while avoiding duplicates.
"""

import logging
import random
from typing import Dict, Any, List, Optional
from services.gemini_client import GeminiClient, GeminiError

logger = logging.getLogger(__name__)

# Fallback topics for when API fails
FALLBACK_TOPICS = [
    "Neural Architecture Search",
    "Generative Adversarial Networks",
    "Retrieval-Augmented Generation (RAG)",
    "AI in Precision Medicine",
    "Explainable AI (XAI)",
    "AI in Autonomous Driving",
    "Graph Neural Networks",
    "Federated Learning",
    "Edge AI and IoT",
    "AI in Climate Change Mitigation",
    "AI Code Assistants",
    "Multimodal AI Models",
    "Reinforcement Learning from Human Feedback (RLHF)",
    "AI in Quantum Computing",
    "AI and Cyber Security",
    "Robotic Process Automation (RPA)",
    "AI in Music and Art Generation",
    "Self-Supervised Learning",
    "AI Agents in SaaS",
    "AI in Natural Language Processing",
    "Constitutional AI",
    "Vector Databases and Search",
    "Synthetic Data Generation",
    "AI for Drug Discovery",
    "AI in Smart Grid Management"
]


class ResearchAgent:
    """
    Discovers unique AI topics for social media posts.

    Responsibilities:
    - Generate fresh, unique AI topics
    - Avoid posting duplicate topics
    - Provide context and keywords for the topic
    - Fall back gracefully when API is unavailable
    """

    def __init__(self, gemini_client: GeminiClient):
        """
        Initialize Research Agent.

        Args:
            gemini_client: Gemini client for LLM calls
        """
        self.client = gemini_client
        logger.info("ResearchAgent initialized")

    def run(self, previous_topics: List[str]) -> Dict[str, Any]:
        """
        Generate a unique AI topic for today's post.

        Args:
            previous_topics: List of previously posted topics to avoid duplicates

        Returns:
            Dictionary with:
            - topic (str): The selected AI topic
            - context (str): Brief explanation of why this topic is interesting
            - used_fallback (bool): Whether fallback list was used
            - error (Optional[str]): Error message if something failed
        """
        logger.info(f"ResearchAgent: Starting topic generation (avoiding {len(previous_topics)} previous topics)")

        # Try to generate unique topic using OpenRouter
        topic = self._generate_dynamic_topic(previous_topics)

        if topic:
            logger.info(f"ResearchAgent: Generated unique topic: '{topic}'")
            return {
                "success": True,
                "topic": topic,
                "context": f"Latest developments in {topic}",
                "used_fallback": False,
                "error": None
            }

        # Fall back to curated topic list
        logger.warning("ResearchAgent: Failed to generate dynamic topic, using fallback list")
        topic = self._select_fallback_topic(previous_topics)

        return {
            "success": True,
            "topic": topic,
            "context": f"Exploring {topic} in AI",
            "used_fallback": True,
            "error": "Failed to generate dynamic topic, using fallback"
        }

    def _generate_dynamic_topic(self, previous_topics: List[str]) -> Optional[str]:
        """
        Generate a unique topic using Gemini.

        Args:
            previous_topics: List of previously posted topics

        Returns:
            Generated topic string, or None if generation fails

        Raises:
            No exceptions - returns None on failure
        """
        try:
            # Prepare context with recent topics (limit to 30 to avoid token waste)
            recent_topics = previous_topics[-30:] if previous_topics else []
            topics_str = ", ".join(recent_topics) if recent_topics else "None"

            prompt = (
                f"We are running a daily social media channel about Artificial Intelligence (AI) and technology.\n"
                f"Here is a list of AI topics we have already posted about: [{topics_str}].\n\n"
                f"Please suggest ONE new, unique, highly engaging, and specific AI-related topic "
                f"(e.g., 'Vector Databases', 'Constitutional AI', 'AI in Drug Discovery') "
                f"that is NOT in the list of previously posted topics above.\n"
                f"The topic must be a short phrase of 2 to 5 words.\n\n"
                f"Do not include any introductory/concluding text, quotes, or markdown. Output ONLY the topic name."
            )

            logger.debug("ResearchAgent: Calling Gemini to generate topic")
            response = self.client.generate(
                prompt=prompt,
                temperature=0.8,
                max_tokens=50
            )

            # Clean up response
            topic = response.strip().replace('"', '').replace("'", "").strip()

            # Validate: not empty and not a duplicate
            if topic and topic.lower() not in [t.lower() for t in previous_topics]:
                logger.info(f"ResearchAgent: Generated valid topic: '{topic}'")
                return topic
            else:
                logger.warning(f"ResearchAgent: Generated topic was invalid or duplicate: '{topic}'")
                return None

        except GeminiError as e:
            logger.warning(f"ResearchAgent: Gemini error while generating topic: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"ResearchAgent: Unexpected error generating topic: {type(e).__name__} - {str(e)}", exc_info=True)
            return None

    def _select_fallback_topic(self, previous_topics: List[str]) -> str:
        """
        Select a topic from the fallback list, avoiding duplicates.

        Args:
            previous_topics: List of previously posted topics

        Returns:
            Selected fallback topic
        """
        # Filter out topics that have already been posted
        available = [
            t for t in FALLBACK_TOPICS
            if t.lower() not in [p.lower() for p in previous_topics]
        ]

        # If all fallback topics exhausted, use full list
        if not available:
            logger.warning("ResearchAgent: All fallback topics exhausted, reusing from beginning")
            available = FALLBACK_TOPICS

        selected = random.choice(available)
        logger.info(f"ResearchAgent: Selected fallback topic: '{selected}'")
        return selected
