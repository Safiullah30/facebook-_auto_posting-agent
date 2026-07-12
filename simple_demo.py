#!/usr/bin/env python3
"""
SIMPLE DEMO: Teaching Approaches in Action
Shows how same topic gets different teaching angles
No API calls needed - works offline!
"""

import logging
from agents.educator_agent import TEACHING_APPROACHES

logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)


def show_demo():
    """Show teaching approaches with sample posts"""

    logger.info("\n" + "="*80)
    logger.info("🎓 EDUCATOR AGENT DEMO - 10 Teaching Approaches")
    logger.info("="*80)

    logger.info("\n📚 Same Topic = 10 COMPLETELY DIFFERENT Posts!\n")

    # Show each approach
    for i, approach in enumerate(TEACHING_APPROACHES, 1):
        logger.info(f"{i}. {approach['name'].upper()}")
        logger.info(f"   └─ {approach['description']}")
        logger.info(f"   └─ LLM Strategy: {approach['prompt_hint']}\n")

    logger.info("="*80)
    logger.info("✅ SYSTEM FEATURES:")
    logger.info("="*80)
    logger.info("""
✓ ROTATION: Never repeats same approach within 5 posts
✓ DIVERSITY: 10 unique teaching angles for every topic
✓ AUTOMATIC: EducatorAgent handles everything
✓ FALLBACK: Works even without API (uses cached content)
✓ LOGGING: Shows teaching approach in every post

WHEN POST PUBLISHES:
- Teaching approach is logged
- Metadata saved with post_id
- Next post gets DIFFERENT approach automatically
    """)

    logger.info("="*80)
    logger.info("📊 EXAMPLE: If 'Machine Learning' Posted 5 Times:")
    logger.info("="*80)

    # Simulate rotation
    used = []
    available = TEACHING_APPROACHES.copy()

    for day in range(1, 6):
        if not available:
            available = TEACHING_APPROACHES.copy()

        approach = available.pop(0)
        used.append(approach['name'])
        logger.info(f"\nDay {day}: {approach['name'].upper()}")
        logger.info(f"        {approach['description']}")

    logger.info("\n" + "="*80)
    logger.info("✨ KEY BENEFIT:")
    logger.info("="*80)
    logger.info("""
Followers see VARIETY, not repetition:
- Different angles each time
- Multiple learning perspectives
- Keeps audience engaged
- Like how ChatGPT/Claude/Gemini teach!
    """)


if __name__ == "__main__":
    show_demo()
