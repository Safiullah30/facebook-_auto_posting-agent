"""
Integration test for the refactored multi-agent system.

Tests all components with mock/placeholder services to ensure the workflow runs correctly.
Does not require real OpenRouter or Facebook credentials.
"""

import sys
import logging
from unittest.mock import Mock, patch, MagicMock
import os

# Setup path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - [%(name)s] - %(message)s'
)
logger = logging.getLogger(__name__)


def test_config_loading():
    """Test configuration loading."""
    logger.info("\n" + "=" * 80)
    logger.info("TEST 1: Configuration Loading")
    logger.info("=" * 80)

    try:
        from config import AppConfig, OpenRouterConfig, FacebookConfig, ImageGeneratorConfig

        config = AppConfig(
            openrouter=OpenRouterConfig(api_key="test_key"),
            facebook=FacebookConfig(page_id="123", access_token="token"),
            image_generator=ImageGeneratorConfig(provider="placeholder")
        )

        assert config.openrouter.api_key == "test_key"
        assert config.facebook.page_id == "123"
        assert config.image_generator.provider == "placeholder"

        logger.info("✓ Configuration loading works correctly")
        return True

    except Exception as e:
        logger.error(f"✗ Configuration loading failed: {str(e)}", exc_info=True)
        return False


def test_state_manager():
    """Test state manager."""
    logger.info("\n" + "=" * 80)
    logger.info("TEST 2: State Manager")
    logger.info("=" * 80)

    try:
        from state_manager import StateManager
        import tempfile
        import os

        # Use temporary file for testing
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_file = f.name

        try:
            manager = StateManager(temp_file)

            # Test adding topic
            manager.add_posted_topic("Test Topic 1")
            manager.add_posted_topic("Test Topic 2")

            assert len(manager.get_posted_topics()) == 2
            assert manager.is_topic_posted("Test Topic 1")
            assert not manager.is_topic_posted("Nonexistent Topic")

            # Test duplicate prevention
            manager.add_posted_topic("Test Topic 1")
            assert len(manager.get_posted_topics()) == 2

            logger.info("✓ State manager works correctly")
            return True

        finally:
            # Clean up
            if os.path.exists(temp_file):
                os.remove(temp_file)

    except Exception as e:
        logger.error(f"✗ State manager test failed: {str(e)}", exc_info=True)
        return False


def test_openrouter_client():
    """Test OpenRouter client."""
    logger.info("\n" + "=" * 80)
    logger.info("TEST 3: OpenRouter Client")
    logger.info("=" * 80)

    try:
        from config import OpenRouterConfig
        from services.openrouter import OpenRouterClient

        config = OpenRouterConfig(api_key="test_key")
        client = OpenRouterClient(config)

        # Mock the requests
        with patch('services.openrouter.requests.post') as mock_post:
            mock_response = Mock()
            mock_response.json.return_value = {
                "choices": [{"message": {"content": "Test response"}}]
            }
            mock_response.raise_for_status = Mock()
            mock_post.return_value = mock_response

            response = client.generate("Test prompt", temperature=0.7, max_tokens=100)

            assert response == "Test response"
            assert mock_post.called

            logger.info("✓ OpenRouter client works correctly")
            return True

    except Exception as e:
        logger.error(f"✗ OpenRouter client test failed: {str(e)}", exc_info=True)
        return False


def test_agents():
    """Test all agents."""
    logger.info("\n" + "=" * 80)
    logger.info("TEST 4: All Agents")
    logger.info("=" * 80)

    try:
        from config import OpenRouterConfig
        from services.openrouter import OpenRouterClient
        from agents.research_agent import ResearchAgent
        from agents.writer_agent import WriterAgent
        from agents.image_prompt_agent import ImagePromptAgent
        from agents.reviewer_agent import ReviewerAgent

        # Mock OpenRouter client
        mock_client = Mock(spec=OpenRouterClient)

        # Test Research Agent
        mock_client.generate = Mock(return_value="Quantum Computing in AI")
        research = ResearchAgent(mock_client)
        result = research.run(["Previous Topic 1"])
        assert result["success"]
        assert "topic" in result
        logger.info("  ✓ Research Agent works")

        # Test Writer Agent
        mock_client.generate = Mock(return_value="Amazing post about AI 🚀\n\n#AI #ML #Tech")
        writer = WriterAgent(mock_client)
        result = writer.run("Test Topic")
        assert result["success"]
        assert "post_content" in result
        logger.info("  ✓ Writer Agent works")

        # Test Image Prompt Agent
        mock_client.generate = Mock(return_value="[PROMPT]\nDetailed image description\n[STYLE]\nphotorealistic\n[ASPECT]\n1:1")
        image_prompt = ImagePromptAgent(mock_client)
        result = image_prompt.run("Test post", "Test topic", "Test image topic")
        assert result["success"]
        assert "image_prompt" in result
        logger.info("  ✓ Image Prompt Agent works")

        # Test Reviewer Agent
        mock_client.generate = Mock(return_value="[GRAMMAR_SCORE: 9]\n[CONSISTENCY_SCORE: 8]\n[HASHTAG_SCORE: 9]\n[ALIGNMENT_SCORE: 8]\n[ISSUES]\nNone\n[SUGGESTIONS]\nNone\n[APPROVED]\nYes")
        reviewer = ReviewerAgent(mock_client)
        result = reviewer.run("Test post", "#AI #ML", "Image prompt", "Test topic")
        assert result["approved"]
        logger.info("  ✓ Reviewer Agent works")

        logger.info("✓ All agents work correctly")
        return True

    except Exception as e:
        logger.error(f"✗ Agents test failed: {str(e)}", exc_info=True)
        return False


def test_facebook_publisher():
    """Test Facebook publisher."""
    logger.info("\n" + "=" * 80)
    logger.info("TEST 5: Facebook Publisher")
    logger.info("=" * 80)

    try:
        from config import FacebookConfig
        from publisher.facebook_publisher import FacebookPublisher

        config = FacebookConfig(page_id="123", access_token="token")
        publisher = FacebookPublisher(config)

        # Test text-only publishing with mock
        with patch('publisher.facebook_publisher.requests.post') as mock_post:
            mock_response = Mock()
            mock_response.json.return_value = {"id": "post_123"}
            mock_response.raise_for_status = Mock()
            mock_post.return_value = mock_response

            result = publisher.publish("Test message")

            assert result["success"]
            assert result["post_id"] == "post_123"
            logger.info("  ✓ Text-only publishing works")

        # Test message validation
        result = publisher.publish("")
        assert not result["success"]
        logger.info("  ✓ Message validation works")

        logger.info("✓ Facebook publisher works correctly")
        return True

    except Exception as e:
        logger.error(f"✗ Facebook publisher test failed: {str(e)}", exc_info=True)
        return False


def test_image_generator():
    """Test image generator."""
    logger.info("\n" + "=" * 80)
    logger.info("TEST 6: Image Generator")
    logger.info("=" * 80)

    try:
        from config import ImageGeneratorConfig
        from services.image_generator import create_image_generator

        # Test placeholder generator
        config = ImageGeneratorConfig(provider="placeholder")
        generator = create_image_generator(config)

        url = generator.generate("Test image prompt")
        assert url
        assert "placeholder.com" in url
        logger.info("  ✓ Placeholder image generator works")

        logger.info("✓ Image generator works correctly")
        return True

    except Exception as e:
        logger.error(f"✗ Image generator test failed: {str(e)}", exc_info=True)
        return False


def test_orchestrator():
    """Test orchestrator workflow."""
    logger.info("\n" + "=" * 80)
    logger.info("TEST 7: Orchestrator (Full Workflow)")
    logger.info("=" * 80)

    try:
        from config import AppConfig, OpenRouterConfig, FacebookConfig, ImageGeneratorConfig
        from orchestrator import AgentOrchestrator
        from unittest.mock import patch, Mock

        config = AppConfig(
            openrouter=OpenRouterConfig(api_key="test_key"),
            facebook=FacebookConfig(page_id="123", access_token="token"),
            image_generator=ImageGeneratorConfig(provider="placeholder")
        )

        # Mock all external API calls
        with patch('services.openrouter.requests.post') as mock_post, \
             patch('publisher.facebook_publisher.requests.post') as mock_fb_post:

            # Mock OpenRouter responses for each agent
            def mock_openrouter_response(*args, **kwargs):
                mock_response = Mock()
                # Return different responses based on call order
                responses = [
                    {"choices": [{"message": {"content": "Quantum Computing"}}]},  # Research
                    {"choices": [{"message": {"content": "Amazing AI post 🚀\n\n#AI #ML"}}]},  # Writer
                    {"choices": [{"message": {"content": "[PROMPT]\nImage description\n[STYLE]\nphotorealistic\n[ASPECT]\n1:1"}}]},  # Image Prompt
                    {"choices": [{"message": {"content": "[GRAMMAR_SCORE: 9]\n[CONSISTENCY_SCORE: 8]\n[HASHTAG_SCORE: 9]\n[ALIGNMENT_SCORE: 8]\n[ISSUES]\nNone\n[SUGGESTIONS]\nNone\n[APPROVED]\nYes"}}]},  # Reviewer
                ]
                response_data = responses[mock_post.call_count % len(responses)]
                mock_response.json.return_value = response_data
                mock_response.raise_for_status = Mock()
                return mock_response

            mock_post.side_effect = mock_openrouter_response

            # Mock Facebook response
            mock_fb_response = Mock()
            mock_fb_response.json.return_value = {"id": "post_12345"}
            mock_fb_response.raise_for_status = Mock()
            mock_fb_post.return_value = mock_fb_response

            orchestrator = AgentOrchestrator(config)
            result = orchestrator.run_daily_workflow()

            assert result["success"]
            assert result["topic"] == "Quantum Computing"
            assert result["post_id"] == "post_12345"
            assert len(result["steps_completed"]) > 0

            logger.info(f"  ✓ Workflow completed successfully")
            logger.info(f"  ✓ Topic: {result['topic']}")
            logger.info(f"  ✓ Post ID: {result['post_id']}")
            logger.info(f"  ✓ Steps: {' → '.join(result['steps_completed'])}")

            logger.info("✓ Orchestrator works correctly")
            return True

    except Exception as e:
        logger.error(f"✗ Orchestrator test failed: {str(e)}", exc_info=True)
        return False


def run_all_tests():
    """Run all tests."""
    logger.info("\n")
    logger.info("#" * 80)
    logger.info("# INTEGRATION TESTS - AI Social Media Agent (Refactored)")
    logger.info("#" * 80)

    tests = [
        ("Config Loading", test_config_loading),
        ("State Manager", test_state_manager),
        ("OpenRouter Client", test_openrouter_client),
        ("Agents", test_agents),
        ("Facebook Publisher", test_facebook_publisher),
        ("Image Generator", test_image_generator),
        ("Orchestrator", test_orchestrator),
    ]

    results = {}
    for name, test_func in tests:
        results[name] = test_func()

    # Summary
    logger.info("\n" + "=" * 80)
    logger.info("TEST SUMMARY")
    logger.info("=" * 80)

    passed = sum(1 for v in results.values() if v)
    total = len(results)

    for name, passed_flag in results.items():
        status = "✓ PASS" if passed_flag else "✗ FAIL"
        logger.info(f"{status}: {name}")

    logger.info("=" * 80)
    logger.info(f"Result: {passed}/{total} tests passed")
    logger.info("=" * 80 + "\n")

    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
