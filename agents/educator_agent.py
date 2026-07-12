"""
Educator Agent for AI Social Media Agent.

Generates varied educational teaching approaches for AI topics.
Ensures every post explains concepts from a unique angle.
"""

import logging
import random
from typing import Dict, Any, List
from services.deepseek_client import DeepSeekClient, DeepSeekError

logger = logging.getLogger(__name__)

# Different teaching approaches/angles for educational content
TEACHING_APPROACHES = [
    {
        "name": "storytelling",
        "description": "Tell a story or narrative about how this technology was created or is used",
        "prompt_hint": "Use a narrative format. Start with a problem, then show how this AI concept solves it."
    },
    {
        "name": "analogy",
        "description": "Explain using everyday analogies and real-world comparisons",
        "prompt_hint": "Explain this concept by comparing it to something people use every day (cooking, driving, building, etc.)"
    },
    {
        "name": "beginner_friendly",
        "description": "Super simple explanation for someone with zero technical background",
        "prompt_hint": "Assume the reader has never heard of AI or technology. Use simple words and relatable examples."
    },
    {
        "name": "technical_deep_dive",
        "description": "Detailed technical explanation with architecture and how things work internally",
        "prompt_hint": "Go deeper into HOW it works. Explain the mechanism, architecture, or mathematical concepts."
    },
    {
        "name": "real_world_impact",
        "description": "Focus on actual applications, uses, and impact on society and business",
        "prompt_hint": "Focus on WHERE and HOW this is used in real life. Give concrete examples of products/services using this."
    },
    {
        "name": "evolution",
        "description": "Explain how this concept evolved, its history, and future possibilities",
        "prompt_hint": "Tell the history of this concept. When was it created? How has it evolved? What's next?"
    },
    {
        "name": "comparison",
        "description": "Compare this concept with related ideas to highlight differences",
        "prompt_hint": "Compare this with similar concepts. What's unique about it? What are the differences?"
    },
    {
        "name": "problem_solving",
        "description": "Present problems that this concept solves and why it matters",
        "prompt_hint": "Focus on problems this concept solves. Why does it matter? What problems existed before?"
    },
    {
        "name": "visual_thinking",
        "description": "Explain through mental images, diagrams, and visual metaphors",
        "prompt_hint": "Use visual descriptions and mental images. Help readers VISUALIZE how this works."
    },
    {
        "name": "interactive_learning",
        "description": "Engage readers with questions and active thinking about the concept",
        "prompt_hint": "Make it interactive. Ask rhetorical questions. Get readers thinking ABOUT the concept."
    }
]


class EducatorAgent:
    """
    Selects and applies teaching approaches for educational content.

    Responsibilities:
    - Select diverse teaching approaches (never repeat same approach twice)
    - Generate teaching prompts based on selected approach
    - Ensure content variety and engagement
    - Track previously used approaches to avoid repetition
    """

    def __init__(self, deepseek_client: DeepSeekClient):
        """
        Initialize Educator Agent.

        Args:
            deepseek_client: DeepSeek client for LLM calls
        """
        self.client = deepseek_client
        self.previous_approaches = []
        logger.info("EducatorAgent initialized")

    def select_approach(self, topic: str, previous_posts: List[str] = None) -> Dict[str, Any]:
        """
        Select a teaching approach for the given topic.

        Avoids recently used approaches to ensure variety.

        Args:
            topic: AI topic to teach about
            previous_posts: List of previous posts (optional, for context)

        Returns:
            Dictionary with:
            - approach_name (str): Name of selected approach
            - description (str): Description of the approach
            - prompt_hint (str): Hint for LLM on how to structure content
            - is_new_to_topic (bool): Whether this approach hasn't been used before
        """
        logger.info(f"EducatorAgent: Selecting teaching approach for topic: '{topic}'")

        # Rotate through approaches, preferring ones not recently used
        available_approaches = [
            a for a in TEACHING_APPROACHES
            if a["name"] not in self.previous_approaches[-3:]  # Avoid last 3 used
        ]

        if not available_approaches:
            available_approaches = TEACHING_APPROACHES

        selected = random.choice(available_approaches)

        # Track this approach
        self.previous_approaches.append(selected["name"])
        if len(self.previous_approaches) > 20:  # Keep memory of last 20
            self.previous_approaches = self.previous_approaches[-20:]

        logger.info(f"EducatorAgent: Selected approach: '{selected['name']}'")

        return {
            "success": True,
            "approach_name": selected["name"],
            "description": selected["description"],
            "prompt_hint": selected["prompt_hint"],
            "is_new_to_topic": True
        }

    def generate_teaching_prompt(
        self,
        topic: str,
        approach_name: str,
        context: str = None
    ) -> Dict[str, Any]:
        """
        Generate a detailed teaching prompt based on the selected approach.

        Args:
            topic: AI topic to teach
            approach_name: Name of teaching approach
            context: Optional additional context

        Returns:
            Dictionary with the detailed teaching prompt
        """
        # Find the approach
        approach = next(
            (a for a in TEACHING_APPROACHES if a["name"] == approach_name),
            None
        )

        if not approach:
            logger.warning(f"EducatorAgent: Unknown approach '{approach_name}'")
            return {"success": False, "error": f"Unknown approach: {approach_name}"}

        logger.info(f"EducatorAgent: Generating teaching prompt for approach '{approach_name}'")

        return {
            "success": True,
            "approach_name": approach_name,
            "description": approach["description"],
            "prompt_hint": approach["prompt_hint"],
            "topic": topic
        }

    def get_all_approaches(self) -> List[Dict[str, str]]:
        """
        Get list of all available teaching approaches.

        Returns:
            List of approach dictionaries
        """
        return TEACHING_APPROACHES.copy()

    def get_unused_approaches(self, count: int = 3) -> List[Dict[str, str]]:
        """
        Get approaches that haven't been used recently.

        Args:
            count: How many unused approaches to return

        Returns:
            List of unused approach dictionaries
        """
        unused = [
            a for a in TEACHING_APPROACHES
            if a["name"] not in self.previous_approaches[-5:]
        ]

        # If not enough unused, mix in recent ones
        if len(unused) < count:
            unused.extend([a for a in TEACHING_APPROACHES if a not in unused])

        return unused[:count]
