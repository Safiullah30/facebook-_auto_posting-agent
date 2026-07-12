"""
Writer Agent for AI Social Media Agent.

Creates engaging, original Facebook posts about AI topics with relevant emojis
and hashtags. Uses Gemini to generate compelling content.
"""

import logging
from typing import Dict, Any, Optional
from services.deepseek_client import DeepSeekClient, DeepSeekError
from agents.educator_agent import EducatorAgent

logger = logging.getLogger(__name__)

# Fallback post content for when API fails - Educational AI Posts
FALLBACK_POST = """🤖 Did You Know? Understanding Artificial Intelligence

Artificial Intelligence is transforming how we live and work. But what exactly IS AI? 🧠

AI is the ability of computers to learn from data, recognize patterns, and make decisions WITHOUT being explicitly programmed for every scenario.

💡 Think of it like this: Traditional programs follow step-by-step rules we write. AI learns rules from examples instead!

Real-world examples:
• Netflix recommending your next show
• Your phone recognizing your face
• Google translating languages
• ChatGPT answering questions

✨ The Future: AI will help solve climate change, cure diseases, and create innovations we haven't even imagined yet!

Want to learn more about AI? Follow us! 🚀

#AI #ArtificialIntelligence #MachineLearning #Education #Technology #Innovation #FutureOfAI #LearnAI #DataScience #TechTrends"""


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

    def __init__(self, deepseek_client: DeepSeekClient):
        """
        Initialize Writer Agent.

        Args:
            deepseek_client: DeepSeek client for LLM calls
        """
        self.client = deepseek_client
        self.educator = EducatorAgent(deepseek_client)
        logger.info("WriterAgent initialized")

    def run(self, topic: str) -> Dict[str, Any]:
        """
        Generate a Facebook post about the given AI topic using a unique teaching approach.

        Args:
            topic: AI topic to write about

        Returns:
            Dictionary with:
            - post_content (str): Main post text with emojis and hashtags
            - hashtags (str): Hashtag string (space-separated)
            - image_topic (str): Suggested topic for image generation
            - word_count (int): Word count of post content
            - emoji_count (int): Number of emojis used
            - teaching_approach (str): The teaching approach used
            - used_fallback (bool): Whether fallback content was used
            - error (Optional[str]): Error message if something failed
        """
        logger.info(f"WriterAgent: Starting post generation for topic: '{topic}'")

        # Select a unique teaching approach
        approach_result = self.educator.select_approach(topic)
        if not approach_result.get("success"):
            logger.warning("WriterAgent: Failed to select teaching approach")
            return self._create_fallback_result(topic)

        teaching_approach = approach_result.get("approach_name")
        approach_hint = approach_result.get("prompt_hint")

        logger.info(f"WriterAgent: Using teaching approach: {teaching_approach}")

        # Try to generate post using the selected approach
        result = self._generate_post(topic, teaching_approach, approach_hint)

        if result:
            logger.info(f"WriterAgent: Generated post successfully ({result['word_count']} words, {result['emoji_count']} emojis)")
            result["teaching_approach"] = teaching_approach
            return result

        # Fall back to generic post
        logger.warning("WriterAgent: Failed to generate post, using fallback content")
        fallback = self._create_fallback_result(topic)
        fallback["teaching_approach"] = teaching_approach
        return fallback

    def _generate_post(self, topic: str, teaching_approach: str, approach_hint: str) -> Optional[Dict[str, Any]]:
        """
        Generate post content using Gemini with a specific teaching approach.

        Args:
            topic: AI topic to write about
            teaching_approach: The teaching approach/angle to use
            approach_hint: Hint for structuring content

        Returns:
            Result dictionary, or None if generation fails
        """
        try:
            prompt = (
                f"Create an EDUCATIONAL social media post about: '{topic}'\n"
                f"TEACHING APPROACH: {teaching_approach}\n\n"
                f"This post should TEACH people about AI - write for someone who knows NOTHING about the topic.\n"
                f"Use this specific teaching angle: {approach_hint}\n\n"
                f"Requirements:\n"
                f"- Start with a simple, clear definition (What is it?)\n"
                f"- Explain HOW it works in everyday language\n"
                f"- Give REAL WORLD EXAMPLES where it's used\n"
                f"- Explain WHY it matters and its impact\n"
                f"- End with an interesting fact or future possibility\n"
                f"- Use 3-4 relevant emojis (🤖, 🧠, 💡, 📚, 🚀, ✨, 🔬)\n"
                f"- Include 8-12 relevant hashtags\n"
                f"- Write in 120-180 words\n"
                f"- Use simple, clear language - NO jargon without explanation\n"
                f"- Be engaging and inspiring\n"
                f"- Never copy - write ORIGINAL educational content\n"
                f"- Make this approach UNIQUE from how you'd teach this topic normally\n\n"
                f"Format:\n"
                f"[EDUCATIONAL POST WITH EMOJIS]\n\n"
                f"[HASHTAGS on separate lines starting with #]\n\n"
                f"[IMAGE_TOPIC: Educational illustration topic in 5-10 words]"
            )

            logger.debug("WriterAgent: Calling Gemini to generate post")
            response = self.client.generate(
                prompt=prompt,
                temperature=0.9,
                max_tokens=800
            )

            # Parse response
            return self._parse_post_response(response, topic)

        except DeepSeekError as e:
            logger.warning(f"WriterAgent: DeepSeek error while generating post: {str(e)}")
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
