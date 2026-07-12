"""
Orchestrator for AI Social Media Agent.

Coordinates the entire workflow: research → write → image prompt → review → publish.
Handles error recovery, retries, and logging for the complete pipeline.
"""

import logging
import time
from typing import Dict, Any, Optional
from config import AppConfig
from state_manager import StateManager
from services.deepseek_client import DeepSeekClient
from services.image_generator import create_image_generator
from agents.research_agent import ResearchAgent
from agents.writer_agent import WriterAgent
from agents.image_prompt_agent import ImagePromptAgent
from agents.reviewer_agent import ReviewerAgent
from agents.educator_agent import EducatorAgent
from publisher.facebook_publisher import FacebookPublisher

logger = logging.getLogger(__name__)


class WorkflowError(Exception):
    """Base exception for workflow errors."""
    pass


class AgentOrchestrator:
    """
    Orchestrates the multi-agent workflow for daily AI social media posts.

    Pipeline:
    1. Research Agent → Generate unique AI topic
    2. Writer Agent → Create engaging Facebook post
    3. Image Prompt Agent → Generate image description
    4. Reviewer Agent → Quality assurance checks
    5. Image Generator → Create visual content
    6. Facebook Publisher → Publish to platform

    Includes error handling, retry logic, and comprehensive logging.
    """

    def __init__(self, config: AppConfig):
        """
        Initialize Orchestrator with all services and agents.

        Args:
            config: AppConfig with all service configurations

        Raises:
            ValueError: If Gemini API key is missing
        """
        logger.info("=" * 80)
        logger.info("Initializing AgentOrchestrator")
        logger.info("=" * 80)

        self.config = config

        # Initialize services
        self.deepseek_client = DeepSeekClient(
            api_key=config.deepseek.api_key,
            model=config.deepseek.model,
            temperature=config.deepseek.temperature,
            max_tokens=config.deepseek.max_tokens,
            timeout=config.deepseek.timeout,
            max_retries=config.deepseek.max_retries
        )
        self.state_manager = StateManager(config.posted_topics_file)
        self.image_generator = create_image_generator(config.image_generator)
        self.facebook_publisher = FacebookPublisher(config.facebook)

        # Initialize agents
        self.research_agent = ResearchAgent(self.deepseek_client)
        self.writer_agent = WriterAgent(self.deepseek_client)
        self.image_prompt_agent = ImagePromptAgent(self.deepseek_client)
        self.reviewer_agent = ReviewerAgent(self.deepseek_client)

        logger.info("AgentOrchestrator initialized successfully")

    def run_daily_workflow(self) -> Dict[str, Any]:
        """
        Run the complete daily workflow.

        Returns:
            Dictionary with:
            - success (bool): Overall workflow success
            - topic (str): Selected topic
            - post_id (Optional[str]): Facebook post ID if published
            - steps_completed (List[str]): List of completed steps
            - errors (List[str]): Any errors that occurred
            - metadata (Dict): Additional metadata from each step
        """
        logger.info("\n" + "=" * 80)
        logger.info("Starting Daily Workflow")
        logger.info("=" * 80 + "\n")

        result = {
            "success": False,
            "topic": None,
            "post_id": None,
            "steps_completed": [],
            "errors": [],
            "metadata": {}
        }

        try:
            # Step 1: Research - Generate topic
            logger.info("STEP 1: Research Agent - Generating AI topic")
            research_result = self._run_step(
                "research",
                self._research_step,
                result
            )
            if not research_result:
                return result

            topic = research_result.get("topic")
            result["topic"] = topic
            result["metadata"]["research"] = research_result
            result["steps_completed"].append("research")

            # Step 2: Write - Create post
            logger.info("STEP 2: Writer Agent - Generating Facebook post")
            writer_result = self._run_step(
                "writer",
                self._writer_step,
                result,
                topic=topic
            )
            if not writer_result:
                return result

            post_content = writer_result.get("post_content")
            hashtags = writer_result.get("hashtags")
            image_topic = writer_result.get("image_topic")
            teaching_approach = writer_result.get("teaching_approach", "unknown")
            result["metadata"]["writer"] = writer_result
            result["metadata"]["teaching_approach"] = teaching_approach
            result["steps_completed"].append("writer")

            # Step 3: Image Prompt - Generate image description
            logger.info("STEP 3: Image Prompt Agent - Generating image prompt")
            image_prompt_result = self._run_step(
                "image_prompt",
                self._image_prompt_step,
                result,
                post_content=post_content,
                topic=topic,
                image_topic=image_topic
            )
            if not image_prompt_result:
                return result

            image_prompt = image_prompt_result.get("image_prompt")
            result["metadata"]["image_prompt"] = image_prompt_result
            result["steps_completed"].append("image_prompt")

            # Step 4: Review - Quality assurance
            logger.info("STEP 4: Reviewer Agent - Performing quality checks")
            review_result = self._run_step(
                "reviewer",
                self._reviewer_step,
                result,
                post_content=post_content,
                hashtags=hashtags,
                image_prompt=image_prompt,
                topic=topic
            )
            if not review_result:
                return result

            if not review_result.get("approved", False):
                logger.warning(f"Review failed - content not approved. Issues: {review_result.get('issues', [])}")
                result["errors"].append(f"Review not approved: {review_result.get('issues', [])}")
                return result

            result["metadata"]["reviewer"] = review_result
            result["steps_completed"].append("reviewer")

            # Step 5: Generate Image
            logger.info("STEP 5: Image Generator - Creating visual content")
            image_result = self._run_step(
                "image_generator",
                self._image_generator_step,
                result,
                image_prompt=image_prompt
            )
            if not image_result:
                logger.warning("Image generation failed, will publish without image")
                image_url = None
            else:
                image_url = image_result.get("image_url")
                result["metadata"]["image_generator"] = image_result
                result["steps_completed"].append("image_generator")

            # Step 6: Publish - Post to Facebook
            logger.info("STEP 6: Facebook Publisher - Publishing to platform")
            publish_result = self._run_step(
                "publisher",
                self._publisher_step,
                result,
                message=post_content + "\n\n" + hashtags,
                image_url=image_url
            )
            if not publish_result:
                return result

            post_id = publish_result.get("post_id")
            result["success"] = True
            result["post_id"] = post_id
            result["metadata"]["publisher"] = publish_result
            result["steps_completed"].append("publisher")

            # Save topic to state
            logger.info("Saving topic to state...")
            self.state_manager.add_posted_topic(topic)

            logger.info("\n" + "=" * 80)
            logger.info(f"✓ Workflow completed successfully!")
            logger.info(f"  Topic: {topic}")
            logger.info(f"  Post ID: {post_id}")
            logger.info(f"  Steps: {' → '.join(result['steps_completed'])}")
            logger.info("=" * 80 + "\n")

        except Exception as e:
            logger.error(f"Fatal error in workflow: {type(e).__name__} - {str(e)}", exc_info=True)
            result["errors"].append(f"Fatal error: {str(e)}")

        return result

    def _run_step(
        self,
        step_name: str,
        step_func,
        result: Dict[str, Any],
        **kwargs
    ) -> Optional[Dict[str, Any]]:
        """
        Run a workflow step with error handling and logging.

        Args:
            step_name: Name of the step
            step_func: Function to execute
            result: Current result dictionary
            **kwargs: Arguments to pass to step function

        Returns:
            Step result, or None if step failed
        """
        try:
            step_result = step_func(**kwargs)
            if not step_result or not step_result.get("success", False):
                error_msg = step_result.get("error") if step_result else "Unknown error"
                logger.error(f"Step '{step_name}' failed: {error_msg}")
                result["errors"].append(f"{step_name}: {error_msg}")
                return None
            return step_result
        except Exception as e:
            logger.error(f"Exception in step '{step_name}': {type(e).__name__} - {str(e)}", exc_info=True)
            result["errors"].append(f"{step_name}: {type(e).__name__} - {str(e)}")
            return None

    def _research_step(self, **kwargs) -> Dict[str, Any]:
        """Execute research step."""
        previous_topics = self.state_manager.get_posted_topics()
        result = self.research_agent.run(previous_topics)
        logger.info(f"Research Step Result - Topic: {result.get('topic')}, Used Fallback: {result.get('used_fallback')}")
        return result

    def _writer_step(self, topic: str, **kwargs) -> Dict[str, Any]:
        """Execute writer step."""
        return self.writer_agent.run(topic)

    def _image_prompt_step(
        self,
        post_content: str,
        topic: str,
        image_topic: str,
        **kwargs
    ) -> Dict[str, Any]:
        """Execute image prompt step."""
        return self.image_prompt_agent.run(post_content, topic, image_topic)

    def _reviewer_step(
        self,
        post_content: str,
        hashtags: str,
        image_prompt: str,
        topic: str,
        **kwargs
    ) -> Dict[str, Any]:
        """Execute reviewer step."""
        return self.reviewer_agent.run(post_content, hashtags, image_prompt, topic)

    def _image_generator_step(self, image_prompt: str, **kwargs) -> Dict[str, Any]:
        """Execute image generator step."""
        try:
            image_url = self.image_generator.generate(image_prompt)
            logger.info(f"Image generated successfully")
            return {
                "success": True,
                "image_url": image_url,
                "error": None
            }
        except Exception as e:
            logger.error(f"Image generation failed: {type(e).__name__} - {str(e)}")
            return {
                "success": False,
                "image_url": None,
                "error": str(e)
            }

    def _publisher_step(self, message: str, image_url: Optional[str], **kwargs) -> Dict[str, Any]:
        """Execute publisher step."""
        result = self.facebook_publisher.publish(message, image_url)

        if result.get("success"):
            return {
                "success": True,
                "post_id": result.get("post_id"),
                "error": None
            }
        else:
            return {
                "success": False,
                "post_id": None,
                "error": result.get("error")
            }
