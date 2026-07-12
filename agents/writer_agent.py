"""
Writer Agent for AI Social Media Agent.

Creates engaging, original Facebook posts about AI topics with relevant emojis
and hashtags. Uses Gemini to generate compelling content.
"""

import logging
from typing import Dict, Any, Optional
from services.gemini_client import GeminiClient, GeminiError

logger = logging.getLogger(__name__)

# Fallback post content for when API fails
FALLBACK_POST = """Exploring the frontiers of Artificial Intelligence! 🚀

AI continues to revolutionize how we work, learn, and innovate. From machine learning to deep neural networks, the possibilities are endless.

Join us on this incredible AI journey! The future is powered by intelligence. ✨

#AI #ArtificialIntelligence #MachineLearning #DeepLearning #FutureOfAI #Innovation #Technology #NeuralNetworks"""


class WriterAgent:
    """
    Generates engaging Facebook posts about AI topics.

    Responsibilities:
    - Create original, compelling post content
    - Add relevant emojis for visual interest
    - Include appropriate hashtags (5-10)
    - Generate suggested image topics
    - Never copy articles verbatim
    """

    def __init__(self, gemini_client: GeminiClient):
        """
        Initialize Writer Agent.

        Args:
            gemini_client: Gemini client for LLM calls
        """
        self.client = gemini_client
        logger.info("WriterAgent initialized")

    def run(self, topic: str) -> Dict[str, Any]:
        """
        Generate a Facebook post about the given AI topic.

        Args:
            topic: AI topic to write about

        Returns:
            Dictionary with:
            - post_content (str): Main post text with emojis and hashtags
            - hashtags (str): Hashtag string (space-separated)
            - image_topic (str): Suggested topic for image generation
            - word_count (int): Word count of post content
            - emoji_count (int): Number of emojis used
            - used_fallback (bool): Whether fallback content was used
            - error (Optional[str]): Error message if something failed
        """
        logger.info(f"WriterAgent: Starting post generation for topic: '{topic}'")

        # Try to generate post using OpenRouter
        result = self._generate_post(topic)

        if result:
            logger.info(f"WriterAgent: Generated post successfully ({result['word_count']} words, {result['emoji_count']} emojis)")
            return result

        # Fall back to generic post
        logger.warning("WriterAgent: Failed to generate post, using fallback content")
        return self._create_fallback_result(topic)

    def _generate_post(self, topic: str) -> Optional[Dict[str, Any]]:
        """
        Generate post content using Gemini.

        Args:
            topic: AI topic to write about

        Returns:
            Result dictionary, or None if generation fails
        """
        try:
            prompt = (
                f"Generate an engaging, professional, and informative social media post about: '{topic}' "
                f"in the field of Artificial Intelligence.\n\n"
                f"Requirements:\n"
                f"- Explain what '{topic}' is in simple English\n"
                f"- Explain why it is important\n"
                f"- Mention its future impact\n"
                f"- Use a clear and inspiring tone\n"
                f"- Add 2-3 relevant emojis throughout the text (e.g., 🚀, ✨, 🔬, 💡)\n"
                f"- Include 5-10 highly relevant hashtags at the end\n"
                f"- Write in 100-150 words\n"
                f"- Never copy existing articles verbatim - write original content\n"
                f"\nFormat the response as:\n"
                f"[POST CONTENT WITH EMOJIS]\n\n"
                f"[HASHTAGS on separate lines starting with #]\n\n"
                f"[IMAGE_TOPIC: Suggest a cinematic image topic in 5-10 words]"
            )

            logger.debug("WriterAgent: Calling Gemini to generate post")
            response = self.client.generate(
                prompt=prompt,
                temperature=0.9,
                max_tokens=800
            )

            # Parse response
            return self._parse_post_response(response, topic)

        except GeminiError as e:
            logger.warning(f"WriterAgent: Gemini error while generating post: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"WriterAgent: Unexpected error generating post: {type(e).__name__} - {str(e)}", exc_info=True)
            return None

    def _parse_post_response(self, response: str, topic: str) -> Optional[Dict[str, Any]]:
        """
        Parse the generated post response into components.

        Args:
            response: Raw response from OpenRouter
            topic: Original topic (for fallback)

        Returns:
            Parsed result dictionary, or None if parsing fails
        """
        try:
            lines = response.split('\n')

            # Extract post content (before IMAGE_TOPIC line)
            post_lines = []
            hashtag_lines = []
            image_topic = f"Cinematic illustration of {topic}"
            in_hashtags = False

            for line in lines:
                line_stripped = line.strip()

                if line_stripped.startswith('[IMAGE_TOPIC:'):
                    # Extract image topic
                    image_topic = line_stripped.replace('[IMAGE_TOPIC:', '').replace(']', '').strip()
                    break
                elif line_stripped.startswith('#'):
                    in_hashtags = True

                if in_hashtags:
                    if line_stripped.startswith('#'):
                        hashtag_lines.append(line_stripped)
                else:
                    if line_stripped:
                        post_lines.append(line_stripped)

            post_content = '\n'.join(post_lines).strip()
            hashtags = ' '.join(hashtag_lines).strip()

            # Validate that we got meaningful content
            if not post_content or len(post_content) < 50:
                logger.warning("WriterAgent: Generated post is too short")
                return None

            if not hashtags or hashtags.count('#') < 3:
                logger.warning("WriterAgent: Generated post has insufficient hashtags")
                return None

            # Count emojis and words
            emoji_count = sum(1 for char in post_content if ord(char) > 127)
            word_count = len(post_content.split())

            logger.debug(f"WriterAgent: Parsed post - {word_count} words, {emoji_count} emojis, {hashtags.count('#')} hashtags")

            return {
                "success": True,
                "post_content": post_content,
                "hashtags": hashtags,
                "image_topic": image_topic if image_topic else f"Cinematic illustration of {topic}",
                "word_count": word_count,
                "emoji_count": emoji_count,
                "used_fallback": False,
                "error": None
            }

        except Exception as e:
            logger.error(f"WriterAgent: Error parsing post response: {type(e).__name__} - {str(e)}")
            return None

    def _create_fallback_result(self, topic: str) -> Dict[str, Any]:
        """
        Create a fallback result using generic content.

        Args:
            topic: Original topic

        Returns:
            Result dictionary with fallback content
        """
        emoji_count = sum(1 for char in FALLBACK_POST if ord(char) > 127)
        word_count = len(FALLBACK_POST.split())
        hashtag_count = FALLBACK_POST.count('#')

        return {
            "success": True,
            "post_content": FALLBACK_POST,
            "hashtags": " ".join([line.strip() for line in FALLBACK_POST.split('\n') if line.strip().startswith('#')]),
            "image_topic": f"Cinematic illustration of {topic}",
            "word_count": word_count,
            "emoji_count": emoji_count,
            "used_fallback": True,
            "error": "Failed to generate post via API, using fallback content"
        }
