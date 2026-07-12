"""
Demo script - Generate one AI social media post with mock responses.

This demonstrates the full workflow without needing real API keys.
"""

import sys
import logging
from unittest.mock import Mock, patch

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - [%(name)s] - %(message)s'
)
logger = logging.getLogger(__name__)

def demo_generate_post():
    """Generate a sample post using the new agent system."""

    logger.info("\n" + "="*80)
    logger.info("🎯 AI SOCIAL MEDIA AGENT - DEMO POST GENERATION")
    logger.info("="*80 + "\n")

    try:
        from config import AppConfig, OpenRouterConfig, FacebookConfig, ImageGeneratorConfig
        from orchestrator import AgentOrchestrator

        # Create minimal config for demo
        config = AppConfig(
            openrouter=OpenRouterConfig(api_key="demo_key"),
            facebook=FacebookConfig(page_id="123", access_token="demo_token"),
            image_generator=ImageGeneratorConfig(provider="placeholder")
        )

        logger.info("✅ Configuration loaded successfully")

        # Initialize orchestrator
        orchestrator = AgentOrchestrator(config)
        logger.info("✅ Orchestrator initialized\n")

        # Mock OpenRouter API responses for demo
        with patch('services.openrouter.requests.post') as mock_post, \
             patch('publisher.facebook_publisher.requests.post') as mock_fb:

            # Setup mock responses for each agent
            responses = [
                {"choices": [{"message": {"content": "Constitutional AI"}}]},  # Research
                {"choices": [{"message": {"content": "🤖 Constitutional AI is revolutionizing how we build safer, more aligned AI systems!\n\nInstead of relying solely on human feedback, Constitutional AI uses a set of principles to guide model behavior. This approach enables AI systems to learn values and adhere to constitutional guidelines automatically.\n\nKey benefits:\n✨ More transparent AI decision-making\n✨ Consistent value alignment\n✨ Scalable safety mechanisms\n\nThe future of AI is constitutional!\n\n#AI #ConstitutionalAI #SafeAI #MachineLearning #AIEthics #FutureOfAI #Innovation"}}]},  # Writer
                {"choices": [{"message": {"content": "[PROMPT]\nA sleek, futuristic illustration of AI algorithms flowing through interconnected nodes, forming a constitution-like structure. Neon blues and purples, high-tech aesthetic, professional rendering, trending on artstation\n[STYLE]\nFuturistic digital illustration\n[ASPECT]\n1:1"}}]},  # Image Prompt
                {"choices": [{"message": {"content": "[GRAMMAR_SCORE: 9]\n[CONSISTENCY_SCORE: 9]\n[HASHTAG_SCORE: 9]\n[ALIGNMENT_SCORE: 8]\n[ISSUES]\nNone\n[SUGGESTIONS]\nNone\n[APPROVED]\nYes"}}]},  # Reviewer
            ]

            call_count = [0]

            def mock_response(*args, **kwargs):
                mock_resp = Mock()
                mock_resp.json.return_value = responses[call_count[0] % len(responses)]
                mock_resp.raise_for_status = Mock()
                call_count[0] += 1
                return mock_resp

            mock_post.side_effect = mock_response

            # Mock Facebook response
            mock_fb_resp = Mock()
            mock_fb_resp.json.return_value = {"id": "post_12345_demo"}
            mock_fb_resp.raise_for_status = Mock()
            mock_fb.return_value = mock_fb_resp

            # Run workflow
            logger.info("="*80)
            logger.info("STARTING WORKFLOW")
            logger.info("="*80 + "\n")

            result = orchestrator.run_daily_workflow()

            # Display results
            logger.info("\n" + "="*80)
            logger.info("📊 WORKFLOW RESULTS")
            logger.info("="*80)

            if result["success"]:
                logger.info(f"\n✅ SUCCESS!\n")
                logger.info(f"Topic: {result['topic']}")
                logger.info(f"Post ID: {result['post_id']}")
                logger.info(f"Steps Completed: {len(result['steps_completed'])}")
                logger.info(f"Steps: {' → '.join(result['steps_completed'])}")

                if "writer" in result["metadata"]:
                    writer_data = result["metadata"]["writer"]
                    logger.info(f"\n📝 POST CONTENT:")
                    logger.info(f"─" * 80)
                    logger.info(writer_data.get("post_content", "N/A"))
                    logger.info(f"─" * 80)
                    logger.info(f"Hashtags: {writer_data.get('hashtags', 'N/A')}")
                    logger.info(f"Word Count: {writer_data.get('word_count')} words")
                    logger.info(f"Emoji Count: {writer_data.get('emoji_count')} emojis")

                if "image_prompt" in result["metadata"]:
                    image_data = result["metadata"]["image_prompt"]
                    logger.info(f"\n🎨 IMAGE PROMPT:")
                    logger.info(f"─" * 80)
                    logger.info(image_data.get("image_prompt", "N/A"))
                    logger.info(f"─" * 80)
                    logger.info(f"Style: {image_data.get('style')}")
                    logger.info(f"Aspect Ratio: {image_data.get('aspect_ratio')}")

                if "reviewer" in result["metadata"]:
                    review_data = result["metadata"]["reviewer"]
                    logger.info(f"\n✔️  QUALITY REVIEW:")
                    logger.info(f"Grammar Score: {review_data.get('grammar_score')}/10")
                    logger.info(f"Consistency Score: {review_data.get('consistency_score')}/10")
                    logger.info(f"Hashtag Score: {review_data.get('hashtag_score')}/10")
                    logger.info(f"Alignment Score: {review_data.get('alignment_score')}/10")
                    logger.info(f"Average Score: {review_data.get('average_score')}/10")
                    logger.info(f"Approved: {'✅ YES' if review_data.get('approved') else '❌ NO'}")

                logger.info(f"\n📤 FACEBOOK POST:")
                logger.info(f"Post ID: {result['post_id']}")
                logger.info(f"Status: Published ✅")

            else:
                logger.error(f"❌ WORKFLOW FAILED\n")
                logger.error(f"Errors: {result['errors']}")

            logger.info("\n" + "="*80)
            logger.info("END OF DEMO")
            logger.info("="*80 + "\n")

        return 0

    except Exception as e:
        logger.error(f"Demo error: {type(e).__name__} - {str(e)}", exc_info=True)
        return 1

if __name__ == "__main__":
    exit_code = demo_generate_post()
    sys.exit(exit_code)
