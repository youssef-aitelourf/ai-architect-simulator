# 🏗️ AI Architect Simulator

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

> **An interactive decision-support system that recommends the optimal LLM architecture for your use case.**

Never again wonder whether you should use **Fine-Tuning**, **RAG**, **Vector DB**, or a **Hybrid approach**. This simulator asks the right questions and provides explainable, data-driven recommendations.

---

## 🎯 What Problem Does This Solve?

Choosing the right AI architecture is challenging:
- **Fine-tuning** is powerful but expensive and rigid
- **RAG** is flexible but adds latency
- **Vector DBs** are fast but limited in capabilities
- **Hybrid approaches** maximize quality but increase complexity

**This simulator guides you through the decision process** by analyzing your:
- Data characteristics (type, volume, update frequency)
- Constraints (budget, latency, privacy)
- Priorities (precision vs. speed)

---

## ✨ Features

### 🧠 Intelligent Decision Engine
- **Rule-based scoring system** with transparent logic
- Evaluates 4 strategies across 8+ dimensions
- Provides confidence scores (0-100) for each option
- Explains *why* each recommendation fits (or doesn't)

### 🎨 Dual Interface
1. **CLI**: Beautiful, interactive terminal experience
2. **Streamlit Web UI**: Visual, intuitive web interface

### 📊 Comprehensive Output
- **Recommended strategy** with detailed justification
- **Alternative option** for comparison
- **Pros & cons** for every strategy
- **Scoring breakdown** showing decision factors

### 🔬 Educational Focus
- Learn trade-offs between architectures
- Understand when to use each approach
- See scoring logic (no black box!)

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/ai-architect-simulator.git
cd ai-architect-simulator

# Install dependencies
pip install -r requirements.txt
```

### Run CLI Interface

```bash
python -m ui.cli
```

### Run Web Interface

```bash
streamlit run ui/streamlit_app.py
```

### Programmatic Usage

```python
from models import UseCase, DataType, DataVolume, UpdateFrequency, Budget, Latency, Privacy, QualityPriority
from core import DecisionEngine

# Define your use case
use_case = UseCase(
    data_types=[DataType.TEXT, DataType.PDF],
    data_volume=DataVolume.MEDIUM,
    update_frequency=UpdateFrequency.MEDIUM,
    budget=Budget.MEDIUM,
    latency=Latency.FAST,
    privacy=Privacy.PUBLIC,
    quality_priority=QualityPriority.BALANCED,
    domain_specific=False
)

# Get recommendation
engine = DecisionEngine()
recommendation = engine.evaluate(use_case)

print(recommendation)
```

---

## 📁 Project Structure

```
ai-architect-simulator/
├── core/
│   ├── __init__.py
│   └── decision_engine.py       # Core scoring logic
├── models/
│   ├── __init__.py
│   ├── use_case.py              # UseCase data model + enums
│   └── recommendation.py        # Recommendation output model
├── ui/
│   ├── __init__.py
│   ├── cli.py                   # Command-line interface
│   └── streamlit_app.py         # Web interface
├── examples/
│   ├── __init__.py
│   ├── quick_start.py           # Basic usage example
│   └── scenarios.py             # Real-world scenarios
├── tests/
│   └── __init__.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🎓 How It Works

### 1. Input Collection
The system asks about 8 key dimensions:

| Dimension | Options |
|-----------|---------|
| **Data Types** | PDF, Text, Code, Logs, Images, Structured |
| **Data Volume** | Small (<1GB), Medium (1-100GB), Large (>100GB) |
| **Update Frequency** | Static, Low, Medium, High |
| **Budget** | Low (<$500/mo), Medium ($500-$5k/mo), High (>$5k/mo) |
| **Latency** | Real-time (<100ms), Fast (<1s), Moderate (1-5s), Relaxed (>5s) |
| **Privacy** | Public, Sensitive, Confidential |
| **Quality Priority** | Precision, Speed, Balanced |
| **Domain Specific** | Yes / No |

### 2. Scoring Logic

Each strategy starts with a base score of **50/100** and receives adjustments based on fit:

#### 🎯 Fine-Tuning Scores High When:
- ✅ Data is static (no retraining needed)
- ✅ Domain-specific knowledge required
- ✅ High budget available
- ✅ Large dataset for training
- ❌ Penalized for frequent updates

#### 🔍 RAG Scores High When:
- ✅ Frequent data updates
- ✅ Cost-effective solution needed
- ✅ Explainability important
- ✅ Moderate latency acceptable
- ❌ Penalized for real-time requirements

#### ⚡ Vector DB Scores High When:
- ✅ Real-time latency critical
- ✅ Minimal budget
- ✅ Search-only use case
- ✅ Privacy-first (no API calls)
- ❌ Penalized when generation needed

#### 🔄 Hybrid Scores High When:
- ✅ Maximum quality required
- ✅ High budget available
- ✅ Domain-specific + dynamic data
- ✅ Willing to handle complexity
- ❌ Penalized for low budget or simple needs

### 3. Recommendation Output

The system provides:
- **Primary recommendation** (highest score)
- **Alternative option** (second highest)
- **All scores** with reasoning
- **Pros and cons** for transparency

---

## 📊 Example Scenarios

### Scenario 1: E-commerce Customer Support
```
Data: Product docs + FAQs (updated weekly)
Budget: Medium
Latency: Fast (<1s)
Result: ✅ RAG (Score: 85/100)
Why: Frequent updates + cost-effective + fast enough
```

### Scenario 2: Legal Document Analysis
```
Data: Historical case law (static)
Budget: High
Privacy: Confidential
Domain: Highly specialized
Result: ✅ Fine-Tuning (Score: 90/100)
Why: Static data + domain expertise + budget available
```

### Scenario 3: Code Search Engine
```
Data: Large codebase (updated daily)
Latency: Real-time
Use: Search only
Result: ✅ Vector DB (Score: 88/100)
Why: Fast retrieval + no generation needed + frequent updates
```

Run all examples:
```bash
python examples/scenarios.py
```

---

## 🛠️ Technical Details

### Technologies
- **Python 3.9+**
- **Streamlit** for web UI
- **Dataclasses** for type safety
- **Enum** for controlled vocabularies

### Design Principles
1. **SOLID Principles**: Clean separation of concerns
2. **Explainability**: Every decision is justified
3. **Extensibility**: Easy to add new strategies
4. **Type Safety**: Full type hints throughout

### Scoring Algorithm
```python
score = base_score (50)
      + feature_bonuses
      - penalty_factors
      = clamp(0, 100)
```

Each factor contributes ±5 to ±25 points based on impact.

---

## 🎯 Use Cases

This tool is perfect for:
- 🏢 **Engineering teams** architecting new AI systems
- 🎓 **Students** learning LLM system design
- 💼 **Consultants** advising clients on AI strategy
- 🚀 **Founders** making technical decisions
- 📚 **Educators** teaching AI architecture

---

## 🔮 Future Enhancements

Potential additions:
- [ ] LLM-powered explanation generation
- [ ] Cost estimation calculator
- [ ] Architecture diagram generation
- [ ] Integration complexity scoring
- [ ] Time-to-market estimation
- [ ] Expert vs. beginner modes
- [ ] Save/load scenarios
- [ ] Compare multiple scenarios side-by-side

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:
1. **New strategies**: Add emerging approaches (agents, mixture-of-experts)
2. **Scoring refinement**: Improve decision rules with real-world data
3. **Test coverage**: Add comprehensive test suite
4. **Documentation**: More examples and tutorials

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Youssef Ait Elourf**

This project demonstrates:
- ✅ System design for LLM architectures
- ✅ Clean Python code architecture
- ✅ User-centric interface design
- ✅ Decision-support systems
- ✅ Explainable AI principles

---

## 🙏 Acknowledgments

Built with insights from:
- Production LLM deployments
- Academic research on RAG and fine-tuning
- Industry best practices
- Community feedback

---

## 📬 Contact

Questions? Suggestions? Open an issue or reach out!

**GitHub**: [github.com/yourusername/ai-architect-simulator](https://github.com/yourusername/ai-architect-simulator)

---

<div align="center">

**Made with ❤️ for the AI community**

[⭐ Star this repo](https://github.com/yourusername/ai-architect-simulator) if you find it useful!

</div>
