"""
Unit tests for data models
"""
import unittest
from models import (
    UseCase,
    DataType,
    DataVolume,
    UpdateFrequency,
    Budget,
    Latency,
    Privacy,
    QualityPriority,
    Strategy,
    StrategyScore,
    Recommendation
)


class TestModels(unittest.TestCase):
    """Test cases for data models"""
    
    def test_use_case_creation(self):
        """Test UseCase can be created with all fields"""
        use_case = UseCase(
            data_types=[DataType.TEXT, DataType.PDF],
            data_volume=DataVolume.MEDIUM,
            update_frequency=UpdateFrequency.MEDIUM,
            budget=Budget.MEDIUM,
            latency=Latency.FAST,
            privacy=Privacy.PUBLIC,
            quality_priority=QualityPriority.BALANCED,
            domain_specific=False,
            description="Test use case"
        )
        
        self.assertEqual(len(use_case.data_types), 2)
        self.assertEqual(use_case.data_volume, DataVolume.MEDIUM)
        self.assertEqual(use_case.description, "Test use case")
    
    def test_strategy_display_names(self):
        """Test that all strategies have display names"""
        for strategy in Strategy:
            display_name = strategy.display_name()
            self.assertIsInstance(display_name, str)
            self.assertTrue(len(display_name) > 0)
    
    def test_strategy_descriptions(self):
        """Test that all strategies have descriptions"""
        for strategy in Strategy:
            description = strategy.description()
            self.assertIsInstance(description, str)
            self.assertTrue(len(description) > 0)
    
    def test_strategy_score_creation(self):
        """Test StrategyScore creation"""
        score = StrategyScore(
            strategy=Strategy.RAG,
            score=85.5,
            reasons=["Reason 1", "Reason 2"],
            pros=["Pro 1"],
            cons=["Con 1"]
        )
        
        self.assertEqual(score.strategy, Strategy.RAG)
        self.assertEqual(score.score, 85.5)
        self.assertEqual(len(score.reasons), 2)
    
    def test_recommendation_creation(self):
        """Test Recommendation creation"""
        scores = [
            StrategyScore(Strategy.RAG, 85, ["r1"], ["p1"], ["c1"]),
            StrategyScore(Strategy.FINE_TUNING, 70, ["r2"], ["p2"], ["c2"]),
            StrategyScore(Strategy.VECTOR_DB, 60, ["r3"], ["p3"], ["c3"]),
            StrategyScore(Strategy.HYBRID, 55, ["r4"], ["p4"], ["c4"]),
        ]
        
        recommendation = Recommendation(
            recommended_strategy=Strategy.RAG,
            all_scores=scores,
            summary="Test summary",
            alternative=Strategy.FINE_TUNING
        )
        
        self.assertEqual(recommendation.recommended_strategy, Strategy.RAG)
        self.assertEqual(len(recommendation.all_scores), 4)
        self.assertEqual(recommendation.alternative, Strategy.FINE_TUNING)


if __name__ == '__main__':
    unittest.main()
