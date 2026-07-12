"""
AI Social Media Agent - Main Entry Point.

Refactored multi-agent system for autonomous daily AI social media posts.
Uses Gemini for LLM, modular agent architecture, and production-grade logging.

Usage:
    python main.py

The orchestrator will:
1. Generate unique AI topics
2. Create engaging Facebook posts
3. Generate image prompts
4. Review content for quality
5. Generate images
6. Publish to Facebook

All scheduled via scheduler.py for daily execution.
"""

import logging
import sys
from config import load_config, setup_logging
from orchestrator import AgentOrchestrator

# Global logger
logger = logging.getLogger(__name__)


def main():
    """
    Main entry point for the AI Social Media Agent.

    Loads configuration, initializes the orchestrator, and runs the daily workflow.
    """
    try:
        # Load configuration from environment
        config = load_config()

        # Set up logging
        setup_logging(config.log_level)
        logger = logging.getLogger(__name__)

        logger.info("=" * 80)
        logger.info("AI SOCIAL MEDIA AGENT - Starting")
        logger.info("=" * 80)

        # Initialize orchestrator with all services and agents
        orchestrator = AgentOrchestrator(config)

        # Run the daily workflow
        result = orchestrator.run_daily_workflow()

        # Log results
        if result["success"]:
            logger.info("\n" + "=" * 80)
            logger.info("✓ WORKFLOW SUCCESSFUL")
            logger.info(f"  Topic: {result['topic']}")
            logger.info(f"  Teaching Approach: {result['metadata'].get('teaching_approach', 'N/A')}")
            logger.info(f"  Post ID: {result['post_id']}")
            logger.info(f"  Steps Completed: {len(result['steps_completed'])}")
            logger.info("=" * 80)
            return 0

        else:
            logger.error("\n" + "=" * 80)
            logger.error("✗ WORKFLOW FAILED")
            logger.error(f"  Topic: {result['topic']}")
            logger.error(f"  Steps Completed: {len(result['steps_completed'])}")
            logger.error(f"  Errors: {len(result['errors'])}")
            for error in result['errors']:
                logger.error(f"    - {error}")
            logger.error("=" * 80)
            return 1

    except ValueError as e:
        # Configuration error
        logger.error(f"Configuration Error: {str(e)}", exc_info=True)
        logger.error("Please check your .env file and ensure all required variables are set.")
        return 1

    except Exception as e:
        # Unexpected error
        logger.error(f"Fatal Error: {type(e).__name__} - {str(e)}", exc_info=True)
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
