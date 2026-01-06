"""
Recommendation model for AI architecture strategies
"""
from dataclasses import dataclass
from enum import Enum
from typing import List


class Strategy(Enum):
    """Available AI architecture strategies"""
    FINE_TUNING = "fine_tuning"
    RAG = "rag"
    VECTOR_DB = "vector_db"
    HYBRID = "hybrid"

    def display_name(self) -> str:
        """Human-readable name"""
        names = {
            Strategy.FINE_TUNING: "Fine-Tuning",
            Strategy.RAG: "RAG (Retrieval-Augmented Generation)",
            Strategy.VECTOR_DB: "Vector Database Only",
            Strategy.HYBRID: "Hybrid Approach (RAG + Fine-Tuning)"
        }
        return names[self]

    def description(self) -> str:
        """Short description"""
        descriptions = {
            Strategy.FINE_TUNING: "Train a custom model on your specific data",
            Strategy.RAG: "Retrieve relevant context and augment prompts",
            Strategy.VECTOR_DB: "Semantic search without LLM generation",
            Strategy.HYBRID: "Combine RAG retrieval with fine-tuned model"
        }
        return descriptions[self]


@dataclass
class StrategyScore:
    """Score for a specific strategy"""
    strategy: Strategy
    score: float  # 0-100
    reasons: List[str]
    pros: List[str]
    cons: List[str]

    def __str__(self) -> str:
        return f"""
{self.strategy.display_name()}
Score: {self.score:.1f}/100

Reasons:
{chr(10).join(f"  • {r}" for r in self.reasons)}

Pros:
{chr(10).join(f"  ✓ {p}" for p in self.pros)}

Cons:
{chr(10).join(f"  ✗ {c}" for c in self.cons)}
"""


@dataclass
class Recommendation:
    """
    Final recommendation with all strategy scores
    """
    recommended_strategy: Strategy
    all_scores: List[StrategyScore]
    summary: str
    alternative: Strategy

    def __str__(self) -> str:
        recommended_score = next(
            s for s in self.all_scores if s.strategy == self.recommended_strategy
        )
        alternative_score = next(
            s for s in self.all_scores if s.strategy == self.alternative
        )

        return f"""
{'='*70}
🎯 RECOMMENDED STRATEGY: {self.recommended_strategy.display_name()}
{'='*70}

{self.summary}

{recommended_score}

Alternative Option: {self.alternative.display_name()}
{alternative_score}

{'='*70}
All Scores:
{chr(10).join(f"  {s.strategy.display_name()}: {s.score:.1f}/100" for s in sorted(self.all_scores, key=lambda x: x.score, reverse=True))}
{'='*70}
"""
