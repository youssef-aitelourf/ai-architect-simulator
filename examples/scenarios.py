"""
Example Use Cases for AI Architect Simulator

These scenarios demonstrate different recommendations based on various requirements.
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


def example_1_customer_support():
    """
    Example 1: Customer Support Chatbot
    
    Scenario:
    - E-commerce company with product documentation and FAQs
    - Documentation updated weekly with new products
    - Need fast responses (< 1s)
    - Medium budget
    - Public data (product info)
    
    Expected: RAG (high score due to frequent updates and cost-effectiveness)
    """
    use_case = UseCase(
        data_types=[DataType.TEXT, DataType.PDF],
        data_volume=DataVolume.MEDIUM,
        update_frequency=UpdateFrequency.MEDIUM,
        budget=Budget.MEDIUM,
        latency=Latency.FAST,
        privacy=Privacy.PUBLIC,
        quality_priority=QualityPriority.BALANCED,
        domain_specific=False,
        description="Customer support chatbot for e-commerce with product docs"
    )
    return use_case


def example_2_legal_document_analysis():
    """
    Example 2: Legal Document Analysis
    
    Scenario:
    - Law firm analyzing contracts and case law
    - Large archive of historical documents (static)
    - Requires extreme precision
    - High budget available
    - Confidential data
    
    Expected: Fine-Tuning or Hybrid (domain-specific, high precision, confidential)
    """
    use_case = UseCase(
        data_types=[DataType.PDF, DataType.TEXT],
        data_volume=DataVolume.LARGE,
        update_frequency=UpdateFrequency.STATIC,
        budget=Budget.HIGH,
        latency=Latency.MODERATE,
        privacy=Privacy.CONFIDENTIAL,
        quality_priority=QualityPriority.PRECISION,
        domain_specific=True,
        description="Legal document analysis with contract review and case law research"
    )
    return use_case


def example_3_code_search():
    """
    Example 3: Internal Code Search
    
    Scenario:
    - Tech company with large codebase
    - Code updated daily
    - Developers need fast semantic search
    - Low latency critical
    - Sensitive (internal code)
    
    Expected: Vector DB (fast search, no generation needed, cost-effective)
    """
    use_case = UseCase(
        data_types=[DataType.CODE],
        data_volume=DataVolume.LARGE,
        update_frequency=UpdateFrequency.HIGH,
        budget=Budget.MEDIUM,
        latency=Latency.REALTIME,
        privacy=Privacy.SENSITIVE,
        quality_priority=QualityPriority.SPEED,
        domain_specific=False,
        description="Semantic code search for internal engineering team"
    )
    return use_case


def example_4_medical_diagnosis_assistant():
    """
    Example 4: Medical Diagnosis Assistant
    
    Scenario:
    - Hospital system for diagnosis support
    - Medical literature + patient records
    - Extremely high precision required
    - Updated monthly with new research
    - Confidential patient data
    - High budget (healthcare)
    
    Expected: Hybrid (combines fine-tuned medical model with latest research via RAG)
    """
    use_case = UseCase(
        data_types=[DataType.TEXT, DataType.STRUCTURED],
        data_volume=DataVolume.LARGE,
        update_frequency=UpdateFrequency.MEDIUM,
        budget=Budget.HIGH,
        latency=Latency.MODERATE,
        privacy=Privacy.CONFIDENTIAL,
        quality_priority=QualityPriority.PRECISION,
        domain_specific=True,
        description="Medical diagnosis assistant for healthcare professionals"
    )
    return use_case


def example_5_startup_mvp():
    """
    Example 5: Startup MVP - Document Q&A
    
    Scenario:
    - Small startup building document Q&A
    - Limited budget and resources
    - Small dataset to start
    - Need quick time to market
    - Public documentation
    
    Expected: RAG (cost-effective, quick to implement, flexible)
    """
    use_case = UseCase(
        data_types=[DataType.PDF, DataType.TEXT],
        data_volume=DataVolume.SMALL,
        update_frequency=UpdateFrequency.LOW,
        budget=Budget.LOW,
        latency=Latency.FAST,
        privacy=Privacy.PUBLIC,
        quality_priority=QualityPriority.BALANCED,
        domain_specific=False,
        description="MVP for document Q&A with limited budget"
    )
    return use_case


def example_6_financial_analysis():
    """
    Example 6: Financial Market Analysis
    
    Scenario:
    - Hedge fund analyzing market data
    - Real-time news and price feeds
    - Speed is critical (milliseconds matter)
    - High budget
    - Needs latest information constantly
    
    Expected: RAG or Vector DB (real-time updates, fast retrieval)
    """
    use_case = UseCase(
        data_types=[DataType.TEXT, DataType.STRUCTURED, DataType.LOGS],
        data_volume=DataVolume.LARGE,
        update_frequency=UpdateFrequency.HIGH,
        budget=Budget.HIGH,
        latency=Latency.REALTIME,
        privacy=Privacy.CONFIDENTIAL,
        quality_priority=QualityPriority.SPEED,
        domain_specific=True,
        description="Real-time financial market analysis and trading signals"
    )
    return use_case


def run_example(name: str, use_case: UseCase):
    """Run an example and display results"""
    print(f"\n{'='*80}")
    print(f"EXAMPLE: {name}")
    print('='*80)
    print(use_case)
    
    engine = DecisionEngine()
    recommendation = engine.evaluate(use_case)
    
    print(recommendation)
    print()


def main():
    """Run all examples"""
    examples = [
        ("Customer Support Chatbot", example_1_customer_support()),
        ("Legal Document Analysis", example_2_legal_document_analysis()),
        ("Internal Code Search", example_3_code_search()),
        ("Medical Diagnosis Assistant", example_4_medical_diagnosis_assistant()),
        ("Startup MVP - Document Q&A", example_5_startup_mvp()),
        ("Financial Market Analysis", example_6_financial_analysis()),
    ]
    
    print("\n")
    print("█" * 80)
    print(" " * 20 + "AI ARCHITECT SIMULATOR - EXAMPLES")
    print("█" * 80)
    
    for name, use_case in examples:
        run_example(name, use_case)
        input("Press Enter for next example...")


if __name__ == "__main__":
    main()
