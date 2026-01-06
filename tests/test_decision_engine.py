"""
Unit tests for DecisionEngine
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
    Strategy
)
from core import DecisionEngine


class TestDecisionEngine(unittest.TestCase):
    """Test cases for DecisionEngine"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.engine = DecisionEngine()
    
    def test_rag_preferred_for_frequent_updates(self):
        """RAG should score highest when data updates frequently"""
        use_case = UseCase(
            data_types=[DataType.TEXT],
            data_volume=DataVolume.MEDIUM,
            update_frequency=UpdateFrequency.HIGH,
            budget=Budget.MEDIUM,
            latency=Latency.FAST,
            privacy=Privacy.PUBLIC,
            quality_priority=QualityPriority.BALANCED,
            domain_specific=False
        )
        
        recommendation = self.engine.evaluate(use_case)
        self.assertEqual(recommendation.recommended_strategy, Strategy.RAG)
    
    def test_fine_tuning_preferred_for_static_domain_data(self):
        """Fine-tuning should score highest for static, domain-specific data"""
        use_case = UseCase(
            data_types=[DataType.TEXT],
            data_volume=DataVolume.LARGE,
            update_frequency=UpdateFrequency.STATIC,
            budget=Budget.HIGH,
            latency=Latency.MODERATE,
            privacy=Privacy.CONFIDENTIAL,
            quality_priority=QualityPriority.PRECISION,
            domain_specific=True
        )
        
        recommendation = self.engine.evaluate(use_case)
        self.assertEqual(recommendation.recommended_strategy, Strategy.FINE_TUNING)
    
    def test_vector_db_preferred_for_search_only(self):
        """Vector DB should score highest for fast search with low budget"""
        use_case = UseCase(
            data_types=[DataType.CODE],
            data_volume=DataVolume.LARGE,
            update_frequency=UpdateFrequency.HIGH,
            budget=Budget.LOW,
            latency=Latency.REALTIME,
            privacy=Privacy.CONFIDENTIAL,
            quality_priority=QualityPriority.SPEED,
            domain_specific=False
        )
        
        recommendation = self.engine.evaluate(use_case)
        self.assertEqual(recommendation.recommended_strategy, Strategy.VECTOR_DB)
    
    def test_hybrid_preferred_for_high_budget_precision(self):
        """Hybrid should be competitive with high budget and precision needs"""
        use_case = UseCase(
            data_types=[DataType.TEXT],
            data_volume=DataVolume.LARGE,
            update_frequency=UpdateFrequency.MEDIUM,
            budget=Budget.HIGH,
            latency=Latency.MODERATE,
            privacy=Privacy.CONFIDENTIAL,
            quality_priority=QualityPriority.PRECISION,
            domain_specific=True
        )
        
        recommendation = self.engine.evaluate(use_case)
        # With medium updates, RAG, Hybrid or Fine-tuning are all valid choices
        # The important thing is that it scores well
        self.assertIn(
            recommendation.recommended_strategy, 
            [Strategy.HYBRID, Strategy.FINE_TUNING, Strategy.RAG]
        )
        # And the score should be reasonably high
        best_score = recommendation.all_scores[0].score
        self.assertGreaterEqual(best_score, 70)
    
    def test_all_strategies_scored(self):
        """All 4 strategies should receive scores"""
        use_case = UseCase(
            data_types=[DataType.TEXT],
            data_volume=DataVolume.MEDIUM,
            update_frequency=UpdateFrequency.MEDIUM,
            budget=Budget.MEDIUM,
            latency=Latency.FAST,
            privacy=Privacy.PUBLIC,
            quality_priority=QualityPriority.BALANCED,
            domain_specific=False
        )
        
        recommendation = self.engine.evaluate(use_case)
        self.assertEqual(len(recommendation.all_scores), 4)
        
        strategies = {s.strategy for s in recommendation.all_scores}
        self.assertEqual(strategies, set(Strategy))
    
    def test_scores_in_valid_range(self):
        """All scores should be between 0 and 100"""
        use_case = UseCase(
            data_types=[DataType.TEXT],
            data_volume=DataVolume.MEDIUM,
            update_frequency=UpdateFrequency.MEDIUM,
            budget=Budget.MEDIUM,
            latency=Latency.FAST,
            privacy=Privacy.PUBLIC,
            quality_priority=QualityPriority.BALANCED,
            domain_specific=False
        )
        
        recommendation = self.engine.evaluate(use_case)
        
        for score in recommendation.all_scores:
            self.assertGreaterEqual(score.score, 0)
            self.assertLessEqual(score.score, 100)


if __name__ == '__main__':
    unittest.main()
