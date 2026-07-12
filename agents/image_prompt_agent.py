"""
Image Prompt Agent for AI Social Media Agent.

Generates high-quality, detailed prompts for AI image generators based on
the Facebook post content. Creates cinematic, engaging visuals.
"""

import logging
from typing import Dict, Any, Optional
from services.deepseek_client import DeepSeekClient, DeepSeekError

logger = logging.getLogger(__name__)


class ImagePromptAgent:
    """
    Generates detailed image prompts for AI image generators.

    Responsibilities:
    - Read the generated Facebook post
    - Create high-quality, cinematic image prompts
    - Ensure visual alignment with post content
    - Generate prompts suitable for realistic social media images
    """

    def __init__(self, deepseek_client: DeepSeekClient):
        """
        Initialize Image Prompt Agent.

        Args:
            deepseek_client: DeepSeek client for LLM calls
        """
        self.client = deepseek_client
        logger.info("ImagePromptAgent initialized")

    def run(self, post_content: str, topic: str, suggested_image_topic: str) -> Dict[str, Any]:
        """
        Generate a detailed image prompt based on the post content.

        Args:
            post_content: The generated Facebook post text
            topic: The AI topic being discussed
            suggested_image_topic: Initial image topic suggestion from WriterAgent

        Returns:
            Dictionary with:
            - image_prompt (str): Detailed prompt for image generation
            - style (str): Visual style (e.g., cinematic, photorealistic, illustration)
            - aspect_ratio (str): Recommended aspect ratio
            - prompt_length (int): Character count of the prompt
            - used_fallback (bool): Whether fallback prompt was used
            - error (Optional[str]): Error message if something failed
        """
        logger.info(f"ImagePromptAgent: Starting image prompt generation for topic: '{topic}'")

        # Try to generate detailed prompt using OpenRouter
        result = self._generate_image_prompt(post_content, topic, suggested_image_topic)

        if result:
            logger.info(f"ImagePromptAgent: Generated image prompt ({result['prompt_length']} chars, style: {result['style']})")
            return result

        # Fall back to simple prompt
        logger.warning("ImagePromptAgent: Failed to generate detailed prompt, using fallback")
        return self._create_fallback_result(topic, suggested_image_topic)

    def _generate_image_prompt(
        self,
        post_content: str,
        topic: str,
        suggested_image_topic: str
    ) -> Optional[Dict[str, Any]]:
        """
        Generate image prompt using OpenRouter.

        Args:
            post_content: The Facebook post text
            topic: AI topic
            suggested_image_topic: Initial image topic

        Returns:
            Result dictionary, or None if generation fails
        """
        try:
            prompt = (
                f"Create an EDUCATIONAL IMAGE PROMPT for social media about: '{topic}'\n\n"
                f"Based on this post:\n'{post_content}'\n\n"
                f"Requirements:\n"
                f"- Generate a prompt for an INFOGRAPHIC or EDUCATIONAL ILLUSTRATION\n"
                f"- Make it VISUALLY SIMPLE but INFORMATIVE\n"
                f"- Include key concepts, diagrams, or flowcharts\n"
                f"- Use BRIGHT, ENGAGING COLORS\n"
                f"- Include TEXT/LABELS where helpful for learning\n"
                f"- Style: Modern, clean, educational design (like Coursera or Khan Academy)\n"
                f"- Make it suitable for teaching beginners about AI\n"
                f"- Include relevant icons or symbols\n"
                f"- High quality, professional, trending on design platforms\n"
                f"- Keep it friendly and approachable, not intimidating\n\n"
                f"Format:\n"
                f"[EDUCATIONAL IMAGE PROMPT]\n\n"
                f"[STYLE]\n"
                f"Educational infographic or illustration\n\n"
                f"[ASPECT]\n"
                f"16:9 or 1:1 (square for social media)"
            )

            logger.debug("ImagePromptAgent: Calling Gemini to generate image prompt")
            response = self.client.generate(
                prompt=prompt,
                temperature=0.85,
                max_tokens=600
            )

            # Parse response
            return self._parse_image_prompt_response(response)

        except DeepSeekError as e:
            logger.warning(f"ImagePromptAgent: DeepSeek error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"ImagePromptAgent: Unexpected error: {type(e).__name__} - {str(e)}", exc_info=True)
            return None

    def _parse_image_prompt_response(self, response: str) -> Optional[Dict[str, Any]]:
        """
        Parse image prompt response into components.

        Args:
            response: Raw response from OpenRouter

        Returns:
            Parsed result dictionary, or None if parsing fails
        """
        try:
            lines = response.split('\n')

            image_prompt = ""
            style = "photorealistic"
            aspect_ratio = "1:1"
            current_section = None

            for line in lines:
                line_stripped = line.strip()

                if '[PROMPT]' in line_stripped:
                    current_section = "prompt"
                    continue
                elif '[STYLE]' in line_stripped:
                    current_section = "style"
                    continue
                elif '[ASPECT]' in line_stripped:
                    current_section = "aspect"
                    continue

                if current_section == "prompt" and line_stripped and not line_stripped.startswith('['):
                    image_prompt += line_stripped + " "
                elif current_section == "style" and line_stripped and not line_stripped.startswith('['):
                    style = line_stripped
                elif current_section == "aspect" and line_stripped and not line_stripped.startswith('['):
                    aspect_ratio = line_stripped

            image_prompt = image_prompt.strip()

            # Validate content
            if not image_prompt or len(image_prompt) < 30:
                logger.warning("ImagePromptAgent: Generated prompt is too short")
                return None

            logger.debug(f"ImagePromptAgent: Parsed prompt - {len(image_prompt)} chars, style: {style}")

            return {
                "success": True,
                "image_prompt": image_prompt,
                "style": style,
                "aspect_ratio": aspect_ratio,
                "prompt_length": len(image_prompt),
                "used_fallback": False,
                "error": None
            }

        except Exception as e:
            logger.error(f"ImagePromptAgent: Error parsing response: {type(e).__name__} - {str(e)}")
            return None

    def _create_fallback_result(self, topic: str, suggested_topic: str) -> Dict[str, Any]:
        """
        Create fallback image prompt - Educational illustration style.

        Args:
            topic: AI topic
            suggested_topic: Suggested image topic

        Returns:
            Result dictionary with fallback prompt
        """
        fallback_prompt = (
            f"Modern educational infographic about {suggested_topic}. "
            f"Clean, bright design with icons, diagrams, and labels. "
            f"Professional, friendly, and easy to understand. "
            f"Perfect for teaching AI concepts to beginners. "
            f"Trending on educational platforms. "
            f"High quality, colorful, engaging design. "
            f"Include key concepts visualized clearly."
        )

        return {
            "success": True,
            "image_prompt": fallback_prompt,
            "style": "educational infographic",
            "aspect_ratio": "16:9",
            "prompt_length": len(fallback_prompt),
            "used_fallback": True,
            "error": "Failed to generate detailed prompt via API, using fallback"
        }
