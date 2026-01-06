"""
Quick usage examples for the AI Architect Simulator
"""
from models import (
    UseCase,
    DataType,
    DataVolume,
    UpdateFrequency,
    Budget,
    Latency,
    Privacy,
    QualityPriority
)
from core import DecisionEngine


def quick_example():
    """
    Quick example showing basic usage
    """
    # Create a use case programmatically
    use_case = UseCase(
        data_types=[DataType.TEXT, DataType.PDF],
        data_volume=DataVolume.MEDIUM,
        update_frequency=UpdateFrequency.MEDIUM,
        budget=Budget.MEDIUM,
        latency=Latency.FAST,
        privacy=Privacy.PUBLIC,
        quality_priority=QualityPriority.BALANCED,
        domain_specific=False,
        description="Customer support chatbot"
    )
    
    # Get recommendation
    engine = DecisionEngine()
    recommendation = engine.evaluate(use_case)
    
    # Display results
    print(recommendation)
    
    # Access individual scores
    for score in recommendation.all_scores:
        print(f"{score.strategy.display_name()}: {score.score:.1f}/100")


if __name__ == "__main__":
    quick_example()
