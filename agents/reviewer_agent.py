"""
Reviewer Agent for AI Social Media Agent.

Performs quality assurance checks on generated content before publishing.
Validates grammar, factual consistency, hashtag relevance, and image-post alignment.
"""

import logging
from typing import Dict, Any, Optional
from services.deepseek_client import DeepSeekClient, DeepSeekError

logger = logging.getLogger(__name__)


class ReviewerAgent:
    """
    Reviews generated content for quality and consistency.

    Responsibilities:
    - Check grammar and spelling
    - Verify factual consistency
    - Validate hashtag relevance
    - Ensure image prompt matches post content
    - Suggest improvements if needed
    - Make pass/fail decision for publishing
    """

    def __init__(self, deepseek_client: DeepSeekClient):
        """
        Initialize Reviewer Agent.

        Args:
            deepseek_client: DeepSeek client for LLM calls
        """
        self.client = deepseek_client
        logger.info("ReviewerAgent initialized")

    def run(self, post_content: str, hashtags: str, image_prompt: str, topic: str) -> Dict[str, Any]:
        """
        Review generated content for quality and consistency.

        Args:
            post_content: The Facebook post text
            hashtags: Hashtags string
            image_prompt: Image generation prompt
            topic: AI topic being discussed

        Returns:
            Dictionary with:
            - approved (bool): Whether content is approved for publishing
            - issues (List[str]): List of identified issues
            - suggestions (List[str]): Improvement suggestions
            - grammar_score (int): 1-10 grammar quality
            - consistency_score (int): 1-10 factual consistency
            - hashtag_score (int): 1-10 hashtag relevance
            - alignment_score (int): 1-10 image-post alignment
            - error (Optional[str]): Error message if review failed
        """
        logger.info(f"ReviewerAgent: Starting content review for topic: '{topic}'")

        # Try to review using OpenRouter
        result = self._perform_review(post_content, hashtags, image_prompt, topic)

        if result:
            status = "APPROVED" if result["approved"] else "NEEDS REVISION"
            logger.info(f"ReviewerAgent: Review complete - {status} (Grammar: {result['grammar_score']}/10, Consistency: {result['consistency_score']}/10)")
            return result

        # Fallback: Allow publishing with warnings
        logger.warning("ReviewerAgent: Failed to perform detailed review, allowing with caution")
        return self._create_fallback_result()

    def _perform_review(
        self,
        post_content: str,
        hashtags: str,
        image_prompt: str,
        topic: str
    ) -> Optional[Dict[str, Any]]:
        """
        Perform detailed content review using OpenRouter.

        Args:
            post_content: Facebook post text
            hashtags: Hashtags string
            image_prompt: Image prompt
            topic: AI topic

        Returns:
            Review result dictionary, or None if review fails
        """
        try:
            full_content = f"Post: {post_content}\n\nHashtags: {hashtags}\n\nImage Prompt: {image_prompt}"

            prompt = (
                f"Review this AI social media content for quality and consistency.\n\n"
                f"Topic: '{topic}'\n\n"
                f"Content to review:\n{full_content}\n\n"
                f"Please evaluate and provide:\n"
                f"1. Grammar and spelling issues (if any)\n"
                f"2. Factual consistency with the topic\n"
                f"3. Hashtag relevance (are they appropriate for the topic?)\n"
                f"4. Image-post alignment (does the image prompt match the post content?)\n"
                f"5. Overall quality assessment\n\n"
                f"Format your response as:\n"
                f"[GRAMMAR_SCORE: 1-10]\n"
                f"[CONSISTENCY_SCORE: 1-10]\n"
                f"[HASHTAG_SCORE: 1-10]\n"
                f"[ALIGNMENT_SCORE: 1-10]\n"
                f"[ISSUES]\n"
                f"- Issue 1\n"
                f"- Issue 2\n"
                f"(list each issue on a new line, or 'None' if no issues)\n\n"
                f"[SUGGESTIONS]\n"
                f"- Suggestion 1\n"
                f"- Suggestion 2\n"
                f"(list improvements, or 'None' if content is excellent)\n\n"
                f"[APPROVED]\n"
                f"Yes or No (Yes if all scores >= 7 and no critical issues)"
            )

            logger.debug("ReviewerAgent: Calling Gemini to perform review")
            response = self.client.generate(
                prompt=prompt,
                temperature=0.5,  # Lower temperature for consistent evaluation
                max_tokens=800
            )

            # Parse review response
            return self._parse_review_response(response)

        except DeepSeekError as e:
            logger.warning(f"ReviewerAgent: DeepSeek error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"ReviewerAgent: Unexpected error: {type(e).__name__} - {str(e)}", exc_info=True)
            return None

    def _parse_review_response(self, response: str) -> Optional[Dict[str, Any]]:
        """
        Parse review response into structured format.

        Args:
            response: Raw review response

        Returns:
            Parsed review result, or None if parsing fails
        """
        try:
            lines = response.split('\n')

            grammar_score = 7
            consistency_score = 7
            hashtag_score = 7
            alignment_score = 7
            issues = []
            suggestions = []
            approved = True

            current_section = None

            for line in lines:
                line_stripped = line.strip()

                if '[GRAMMAR_SCORE:' in line_stripped:
                    try:
                        grammar_score = int(''.join(c for c in line_stripped if c.isdigit()))
                    except:
                        pass
                elif '[CONSISTENCY_SCORE:' in line_stripped:
                    try:
                        consistency_score = int(''.join(c for c in line_stripped if c.isdigit()))
                    except:
                        pass
                elif '[HASHTAG_SCORE:' in line_stripped:
                    try:
                        hashtag_score = int(''.join(c for c in line_stripped if c.isdigit()))
                    except:
                        pass
                elif '[ALIGNMENT_SCORE:' in line_stripped:
                    try:
                        alignment_score = int(''.join(c for c in line_stripped if c.isdigit()))
                    except:
                        pass
                elif '[ISSUES]' in line_stripped:
                    current_section = "issues"
                    continue
                elif '[SUGGESTIONS]' in line_stripped:
                    current_section = "suggestions"
                    continue
                elif '[APPROVED]' in line_stripped:
                    current_section = "approved"
                    continue

                if current_section == "issues" and line_stripped.startswith('-'):
                    issue = line_stripped.lstrip('-').strip()
                    if issue.lower() != 'none':
                        issues.append(issue)
                elif current_section == "suggestions" and line_stripped.startswith('-'):
                    suggestion = line_stripped.lstrip('-').strip()
                    if suggestion.lower() != 'none':
                        suggestions.append(suggestion)
                elif current_section == "approved" and line_stripped:
                    approved = 'yes' in line_stripped.lower()

            # Determine approval based on scores
            avg_score = (grammar_score + consistency_score + hashtag_score + alignment_score) / 4
            should_approve = avg_score >= 7.0 and len(issues) < 3

            logger.debug(
                f"ReviewerAgent: Review scores - Grammar: {grammar_score}, "
                f"Consistency: {consistency_score}, Hashtags: {hashtag_score}, "
                f"Alignment: {alignment_score}, Average: {avg_score:.1f}"
            )

            return {
                "success": True,
                "approved": should_approve,
                "issues": issues,
                "suggestions": suggestions,
                "grammar_score": min(10, max(1, grammar_score)),
                "consistency_score": min(10, max(1, consistency_score)),
                "hashtag_score": min(10, max(1, hashtag_score)),
                "alignment_score": min(10, max(1, alignment_score)),
                "average_score": round(avg_score, 1),
                "error": None
            }

        except Exception as e:
            logger.error(f"ReviewerAgent: Error parsing review: {type(e).__name__} - {str(e)}")
            return None

    def _create_fallback_result(self) -> Dict[str, Any]:
        """
        Create fallback review result that allows publishing.

        Returns:
            Review result dictionary
        """
        return {
            "success": True,
            "approved": True,
            "issues": ["Review failed - proceeding with caution"],
            "suggestions": ["Manual review recommended"],
            "grammar_score": 7,
            "consistency_score": 7,
            "hashtag_score": 7,
            "alignment_score": 7,
            "average_score": 7.0,
            "error": "Failed to perform detailed review via API, using fallback approval"
        }
