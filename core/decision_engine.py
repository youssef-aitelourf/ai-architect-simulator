"""
Decision Engine - The brain of the AI Architect Simulator

This module scores different AI architecture strategies based on the user's use case.
Each strategy is evaluated across multiple dimensions with clear, explainable rules.
"""
from typing import List
from models import (
    UseCase, 
    Recommendation, 
    Strategy, 
    StrategyScore,
    DataVolume,
    UpdateFrequency,
    Budget,
    Latency,
    Privacy,
    QualityPriority
)


class DecisionEngine:
    """
    Rule-based decision engine that scores AI architecture strategies.
    
    Scoring Philosophy:
    - Start with base score of 50
    - Add/subtract points based on fit with use case
    - Maximum score: 100, Minimum score: 0
    - Transparency: every decision is explained
    """
    
    def __init__(self):
        self.base_score = 50.0
    
    def evaluate(self, use_case: UseCase) -> Recommendation:
        """
        Main entry point: evaluate a use case and return recommendation
        """
        scores = [
            self._score_fine_tuning(use_case),
            self._score_rag(use_case),
            self._score_vector_db(use_case),
            self._score_hybrid(use_case),
        ]
        
        # Sort by score
        scores.sort(key=lambda s: s.score, reverse=True)
        
        # Create recommendation
        summary = self._generate_summary(use_case, scores[0])
        
        return Recommendation(
            recommended_strategy=scores[0].strategy,
            all_scores=scores,
            summary=summary,
            alternative=scores[1].strategy
        )
    
    def _score_fine_tuning(self, uc: UseCase) -> StrategyScore:
        """Score Fine-Tuning strategy"""
        score = self.base_score
        reasons = []
        pros = []
        cons = []
        
        # Data volume considerations
        if uc.data_volume == DataVolume.SMALL:
            score -= 15
            reasons.append("Small data volume may lead to overfitting")
        elif uc.data_volume == DataVolume.LARGE:
            score += 10
            reasons.append("Large dataset perfect for fine-tuning")
        
        # Update frequency - CRITICAL for fine-tuning
        if uc.update_frequency in [UpdateFrequency.HIGH, UpdateFrequency.MEDIUM]:
            score -= 25
            reasons.append(f"Frequent updates ({uc.update_frequency.value}) require constant retraining - expensive!")
        elif uc.update_frequency == UpdateFrequency.STATIC:
            score += 20
            reasons.append("Static data is ideal for one-time fine-tuning")
        
        # Budget
        if uc.budget == Budget.LOW:
            score -= 20
            reasons.append("Fine-tuning requires significant compute budget")
        elif uc.budget == Budget.HIGH:
            score += 10
            reasons.append("High budget can cover training costs")
        
        # Domain specificity
        if uc.domain_specific:
            score += 20
            reasons.append("Domain-specific knowledge benefits greatly from fine-tuning")
        
        # Privacy
        if uc.privacy == Privacy.CONFIDENTIAL:
            score += 5
            reasons.append("Can be fully on-premise after training")
        
        # Latency
        if uc.latency == Latency.REALTIME:
            score += 5
            reasons.append("Fine-tuned models can be optimized for low latency")
        
        # Quality priority
        if uc.quality_priority == QualityPriority.PRECISION:
            score += 10
            reasons.append("Fine-tuning excels at precision for specific tasks")
        
        # General pros
        pros = [
            "Best performance on domain-specific tasks",
            "No external dependencies at inference time",
            "Can be optimized for speed and size",
            "Learns task-specific patterns deeply"
        ]
        
        # General cons
        cons = [
            "Expensive to train and maintain",
            "Difficult to update with new information",
            "Risk of overfitting with small datasets",
            "Requires ML expertise for proper training"
        ]
        
        return StrategyScore(
            strategy=Strategy.FINE_TUNING,
            score=max(0, min(100, score)),
            reasons=reasons,
            pros=pros,
            cons=cons
        )
    
    def _score_rag(self, uc: UseCase) -> StrategyScore:
        """Score RAG (Retrieval-Augmented Generation) strategy"""
        score = self.base_score
        reasons = []
        pros = []
        cons = []
        
        # Update frequency - RAG shines here
        if uc.update_frequency in [UpdateFrequency.HIGH, UpdateFrequency.MEDIUM]:
            score += 25
            reasons.append(f"Frequent updates ({uc.update_frequency.value}) are easy with RAG - just update the vector store")
        elif uc.update_frequency == UpdateFrequency.STATIC:
            score += 5
            reasons.append("RAG works well even with static data")
        
        # Data volume
        if uc.data_volume == DataVolume.LARGE:
            score += 15
            reasons.append("RAG handles large volumes efficiently through retrieval")
        
        # Budget
        if uc.budget == Budget.LOW:
            score += 15
            reasons.append("RAG is cost-effective - no training needed")
        elif uc.budget == Budget.HIGH:
            score += 5
            reasons.append("Can use premium embedding models and vector DBs")
        
        # Latency
        if uc.latency == Latency.REALTIME:
            score -= 15
            reasons.append("RAG adds retrieval latency (typically 200-500ms)")
        elif uc.latency in [Latency.MODERATE, Latency.RELAXED]:
            score += 10
            reasons.append("Latency requirements compatible with RAG")
        
        # Privacy
        if uc.privacy == Privacy.CONFIDENTIAL:
            score -= 5
            reasons.append("Requires careful setup for on-premise deployment")
        
        # Quality priority
        if uc.quality_priority == QualityPriority.PRECISION:
            score += 10
            reasons.append("RAG provides factual, grounded responses")
        
        # Domain specificity
        if uc.domain_specific:
            score += 10
            reasons.append("Can inject domain-specific context into prompts")
        
        pros = [
            "Easy to update with new information",
            "Cost-effective (no training required)",
            "Provides source attribution (explainability)",
            "Works with existing LLMs (GPT-4, Claude, etc.)",
            "Reduces hallucinations through grounding"
        ]
        
        cons = [
            "Adds retrieval latency",
            "Quality depends on retrieval accuracy",
            "Requires good chunking strategy",
            "Context window limitations"
        ]
        
        return StrategyScore(
            strategy=Strategy.RAG,
            score=max(0, min(100, score)),
            reasons=reasons,
            pros=pros,
            cons=cons
        )
    
    def _score_vector_db(self, uc: UseCase) -> StrategyScore:
        """Score Vector Database only (no generation) strategy"""
        score = self.base_score
        reasons = []
        pros = []
        cons = []
        
        # This is mainly for pure search/similarity use cases
        
        # Latency - Vector DB excels here
        if uc.latency == Latency.REALTIME:
            score += 20
            reasons.append("Vector search is extremely fast (<50ms)")
        
        # Budget
        if uc.budget == Budget.LOW:
            score += 20
            reasons.append("Cheapest option - no LLM inference costs")
        
        # Quality priority
        if uc.quality_priority == QualityPriority.SPEED:
            score += 15
            reasons.append("Optimized for speed")
        elif uc.quality_priority == QualityPriority.PRECISION:
            score -= 10
            reasons.append("No generation means less nuanced responses")
        
        # Update frequency
        if uc.update_frequency in [UpdateFrequency.HIGH, UpdateFrequency.MEDIUM]:
            score += 15
            reasons.append("Easy to update vector embeddings")
        
        # Data volume
        if uc.data_volume == DataVolume.LARGE:
            score += 10
            reasons.append("Scales well with large datasets")
        
        # Privacy
        if uc.privacy == Privacy.CONFIDENTIAL:
            score += 10
            reasons.append("Fully on-premise, no LLM API calls")
        
        # Domain specificity
        if uc.domain_specific:
            score -= 15
            reasons.append("Limited ability to understand domain context without generation")
        
        pros = [
            "Extremely fast (milliseconds)",
            "Very cost-effective",
            "Easy to implement and maintain",
            "Scales to billions of vectors",
            "Privacy-friendly (no data sent to LLM APIs)"
        ]
        
        cons = [
            "No natural language generation",
            "Returns raw documents, not answers",
            "Limited understanding of complex queries",
            "No reasoning or synthesis capabilities"
        ]
        
        return StrategyScore(
            strategy=Strategy.VECTOR_DB,
            score=max(0, min(100, score)),
            reasons=reasons,
            pros=pros,
            cons=cons
        )
    
    def _score_hybrid(self, uc: UseCase) -> StrategyScore:
        """Score Hybrid (RAG + Fine-Tuning) strategy"""
        score = self.base_score
        reasons = []
        pros = []
        cons = []
        
        # Hybrid is the "best of both worlds" but also most complex
        
        # Budget - Hybrid is expensive
        if uc.budget == Budget.HIGH:
            score += 20
            reasons.append("High budget can support both fine-tuning and RAG infrastructure")
        elif uc.budget == Budget.LOW:
            score -= 30
            reasons.append("Hybrid approach too expensive for low budget")
        else:
            score -= 10
            reasons.append("Medium budget may struggle with hybrid complexity")
        
        # Domain specificity
        if uc.domain_specific:
            score += 20
            reasons.append("Combines domain fine-tuning with dynamic retrieval - powerful!")
        
        # Quality priority
        if uc.quality_priority == QualityPriority.PRECISION:
            score += 15
            reasons.append("Hybrid maximizes accuracy")
        
        # Data volume
        if uc.data_volume == DataVolume.LARGE:
            score += 10
            reasons.append("Large dataset benefits from both approaches")
        
        # Update frequency
        if uc.update_frequency == UpdateFrequency.MEDIUM:
            score += 10
            reasons.append("Balance between static (FT) and dynamic (RAG) content")
        elif uc.update_frequency == UpdateFrequency.HIGH:
            score -= 5
            reasons.append("Fine-tuning part becomes hard to maintain")
        
        # Latency
        if uc.latency == Latency.REALTIME:
            score -= 10
            reasons.append("Hybrid adds complexity and latency")
        
        # Always note complexity
        score -= 5
        reasons.append("Most complex architecture to implement and maintain")
        
        pros = [
            "Best possible accuracy and performance",
            "Domain model + fresh context",
            "Highly customizable",
            "Can handle complex, specialized use cases"
        ]
        
        cons = [
            "Most expensive option",
            "Highest complexity to implement",
            "Requires significant ML expertise",
            "Longer development time",
            "Two systems to maintain and monitor"
        ]
        
        return StrategyScore(
            strategy=Strategy.HYBRID,
            score=max(0, min(100, score)),
            reasons=reasons,
            pros=pros,
            cons=cons
        )
    
    def _generate_summary(self, uc: UseCase, best: StrategyScore) -> str:
        """Generate human-readable summary"""
        strategy_name = best.strategy.display_name()
        
        # Key factors that drove the decision
        key_factors = []
        
        if uc.update_frequency in [UpdateFrequency.HIGH, UpdateFrequency.MEDIUM]:
            key_factors.append(f"frequent data updates ({uc.update_frequency.value})")
        
        if uc.budget == Budget.LOW:
            key_factors.append("limited budget")
        elif uc.budget == Budget.HIGH:
            key_factors.append("generous budget")
        
        if uc.domain_specific:
            key_factors.append("domain-specific requirements")
        
        if uc.privacy == Privacy.CONFIDENTIAL:
            key_factors.append("strict privacy requirements")
        
        if uc.latency == Latency.REALTIME:
            key_factors.append("real-time latency needs")
        
        factors_str = ", ".join(key_factors) if key_factors else "your specific requirements"
        
        return f"""Based on {factors_str}, we recommend **{strategy_name}** with a confidence score of {best.score:.1f}/100.

This strategy best aligns with your use case because it balances your constraints and priorities effectively."""
