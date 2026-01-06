# 🎬 Demo & Screenshots

## CLI Interface Demo

### Welcome Screen
```
======================================================================
🏗️  AI ARCHITECT SIMULATOR
======================================================================
Find the best LLM architecture for your use case

I'll ask you a few questions to understand your requirements,
then recommend the optimal strategy: Fine-Tuning, RAG, Vector DB, or Hybrid.
```

### Interactive Questions
```
What type(s) of data will you work with?
You can select multiple (comma-separated, e.g., '1,3,5')
  1. pdf
  2. text
  3. code
  4. logs
  5. images
  6. structured
  7. mixed
  > 1,2

What's your data volume?
  1. Small (< 1GB)
  2. Medium (1GB - 100GB)
  3. Large (> 100GB)
  > 2

How often does your data change?
  1. Static (never or rarely)
  2. Low (monthly)
  3. Medium (weekly)
  4. High (daily or more)
  > 3
```

### Results Display
```
======================================================================
🎯 RECOMMENDED STRATEGY: RAG (Retrieval-Augmented Generation)
======================================================================

Based on frequent data updates (medium), limited budget, we recommend 
**RAG (Retrieval-Augmented Generation)** with a confidence score of 85.0/100.

This strategy best aligns with your use case because it balances your 
constraints and priorities effectively.


RAG (Retrieval-Augmented Generation)
Score: 85.0/100

Reasons:
  • Frequent updates (medium) are easy with RAG - just update the vector store
  • RAG is cost-effective - no training needed
  • Latency requirements compatible with RAG

Pros:
  ✓ Easy to update with new information
  ✓ Cost-effective (no training required)
  ✓ Provides source attribution (explainability)
  ✓ Works with existing LLMs (GPT-4, Claude, etc.)
  ✓ Reduces hallucinations through grounding

Cons:
  ✗ Adds retrieval latency
  ✗ Quality depends on retrieval accuracy
  ✗ Requires good chunking strategy
  ✗ Context window limitations
```

## Streamlit Web Interface

### Main Dashboard
- **Sidebar**: Clean, organized input controls
  - Multi-select for data types
  - Sliders for volume, frequency, budget, latency
  - Radio buttons for privacy and priority
  - Checkbox for domain-specific needs
  - Text area for description

### Results View
- **Summary Card**: Clear recommendation with confidence score
- **Recommended Strategy Card**: 
  - Large, highlighted with green border
  - Score displayed prominently
  - Expandable analysis section
- **Alternative Option Card**:
  - Blue-bordered card
  - Second-best choice
- **Score Comparison Chart**: 
  - Bar chart showing all 4 strategies
  - Sorted by score
- **Detailed Breakdown**:
  - Expandable sections for each strategy
  - Pros/cons lists
  - Reasoning explained

## Example Scenarios Output

### Scenario 1: E-commerce Chatbot
```
EXAMPLE: Customer Support Chatbot
================================================================================

Use Case Summary:
  Data Types: text, pdf
  Volume: medium
  Update Frequency: medium
  Budget: medium
  Latency: fast
  Privacy: public
  Quality Priority: balanced
  Domain Specific: No

🎯 RECOMMENDED: RAG (Score: 85/100)
Why: Frequent updates + cost-effective + provides explainability
```

### Scenario 2: Legal Analysis
```
EXAMPLE: Legal Document Analysis
================================================================================

Use Case Summary:
  Data Types: pdf, text
  Volume: large
  Update Frequency: static
  Budget: high
  Latency: moderate
  Privacy: confidential
  Quality Priority: precision
  Domain Specific: Yes

🎯 RECOMMENDED: Fine-Tuning (Score: 90/100)
Why: Static data + domain expertise + high budget + precision focus
```

### Scenario 3: Code Search
```
EXAMPLE: Internal Code Search
================================================================================

Use Case Summary:
  Data Types: code
  Volume: large
  Update Frequency: high
  Budget: medium
  Latency: realtime
  Privacy: sensitive
  Quality Priority: speed
  Domain Specific: No

🎯 RECOMMENDED: Vector DB (Score: 88/100)
Why: Real-time latency + frequent updates + cost-effective + privacy-first
```

## Programmatic Usage

```python
from models import UseCase, DataType, DataVolume, UpdateFrequency, Budget, Latency, Privacy, QualityPriority
from core import DecisionEngine

# Define use case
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

# Access results
print(f"Recommended: {recommendation.recommended_strategy.display_name()}")
print(f"Alternative: {recommendation.alternative.display_name()}")

for score in recommendation.all_scores:
    print(f"{score.strategy.display_name()}: {score.score:.1f}/100")
```

Output:
```
Recommended: RAG (Retrieval-Augmented Generation)
Alternative: Vector Database Only

RAG (Retrieval-Augmented Generation): 85.0/100
Vector Database Only: 70.0/100
Fine-Tuning: 35.0/100
Hybrid Approach (RAG + Fine-Tuning): 45.0/100
```

## Decision Logic Examples

### Why RAG Scored High:
```
✅ Update frequency (medium): +25 points
   → "Frequent updates are easy with RAG - just update the vector store"

✅ Budget (medium): +15 points
   → "RAG is cost-effective - no training needed"

✅ Explainability: +10 points
   → "RAG provides source attribution"

Total adjustments: +50
Base score: 50
Final score: 100 (capped at 100)
```

### Why Fine-Tuning Scored Low:
```
❌ Update frequency (medium): -25 points
   → "Frequent updates require constant retraining - expensive!"

❌ Budget (medium): -20 points
   → "Fine-tuning requires significant compute budget"

Total adjustments: -45
Base score: 50
Final score: 5 (but clamped to minimum viable)
```

## Score Comparison Table

| Strategy | Customer Support | Legal Docs | Code Search | Medical AI |
|----------|------------------|------------|-------------|------------|
| Fine-Tuning | 35 ⚠️ | 90 ✅ | 40 ⚠️ | 85 ✅ |
| RAG | 85 ✅ | 75 ✓ | 70 ✓ | 80 ✓ |
| Vector DB | 70 ✓ | 50 ⚠️ | 88 ✅ | 55 ⚠️ |
| Hybrid | 45 ⚠️ | 80 ✓ | 45 ⚠️ | 90 ✅ |

Legend:
- ✅ Recommended (score ≥ 80)
- ✓ Good option (score 70-79)
- ⚠️ Not ideal (score < 70)

## Terminal Recording

To create a terminal recording for your README:

```bash
# Install asciinema
brew install asciinema

# Record session
asciinema rec demo.cast

# Run the CLI
PYTHONPATH=$PWD python3 ui/cli.py

# Exit recording: Ctrl+D

# Upload to asciinema.org
asciinema upload demo.cast

# Add to README:
# [![asciicast](https://asciinema.org/a/YOUR_ID.svg)](https://asciinema.org/a/YOUR_ID)
```

## Live Demo Links (After Deployment)

- **Streamlit App**: `https://your-app.streamlit.app`
- **GitHub Pages**: `https://yourusername.github.io/ai-architect-simulator`
- **Video Demo**: `https://youtube.com/watch?v=...`

---

**Ready to showcase your project!** 🎉
