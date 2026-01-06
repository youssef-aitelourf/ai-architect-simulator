"""
UseCase model representing user's requirements
"""
from dataclasses import dataclass
from enum import Enum
from typing import List, Optional


class DataType(Enum):
    """Type of data to process"""
    PDF = "pdf"
    TEXT = "text"
    CODE = "code"
    LOGS = "logs"
    IMAGES = "images"
    STRUCTURED = "structured"
    MIXED = "mixed"


class DataVolume(Enum):
    """Volume of data"""
    SMALL = "small"  # < 1GB
    MEDIUM = "medium"  # 1GB - 100GB
    LARGE = "large"  # > 100GB


class UpdateFrequency(Enum):
    """How often data changes"""
    STATIC = "static"  # Never or rarely
    LOW = "low"  # Monthly
    MEDIUM = "medium"  # Weekly
    HIGH = "high"  # Daily or more


class Budget(Enum):
    """Budget level"""
    LOW = "low"  # < $500/month
    MEDIUM = "medium"  # $500 - $5k/month
    HIGH = "high"  # > $5k/month


class Latency(Enum):
    """Required response time"""
    REALTIME = "realtime"  # < 100ms
    FAST = "fast"  # < 1s
    MODERATE = "moderate"  # 1-5s
    RELAXED = "relaxed"  # > 5s


class Privacy(Enum):
    """Privacy requirements"""
    PUBLIC = "public"  # Can use cloud APIs
    SENSITIVE = "sensitive"  # Prefer private but can use cloud
    CONFIDENTIAL = "confidential"  # Must be on-premise


class QualityPriority(Enum):
    """What matters most"""
    PRECISION = "precision"  # Accuracy over speed
    SPEED = "speed"  # Speed over accuracy
    BALANCED = "balanced"  # Balance both


@dataclass
class UseCase:
    """
    Complete description of a user's use case
    """
    data_types: List[DataType]
    data_volume: DataVolume
    update_frequency: UpdateFrequency
    budget: Budget
    latency: Latency
    privacy: Privacy
    quality_priority: QualityPriority
    domain_specific: bool  # Requires domain-specific knowledge
    description: Optional[str] = None

    def __str__(self) -> str:
        return f"""
Use Case Summary:
  Data Types: {', '.join(dt.value for dt in self.data_types)}
  Volume: {self.data_volume.value}
  Update Frequency: {self.update_frequency.value}
  Budget: {self.budget.value}
  Latency: {self.latency.value}
  Privacy: {self.privacy.value}
  Quality Priority: {self.quality_priority.value}
  Domain Specific: {'Yes' if self.domain_specific else 'No'}
"""
