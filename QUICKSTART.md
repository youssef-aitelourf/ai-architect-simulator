# 🎯 Quick Reference Guide

## Running the Application

### CLI Interface
```bash
python -m ui.cli
```

### Web Interface (Streamlit)
```bash
streamlit run ui/streamlit_app.py
```

### Run Examples
```bash
python examples/scenarios.py
python examples/quick_start.py
```

### Run Tests
```bash
python -m pytest tests/
```

## Project Architecture

```
ai-architect-simulator/
│
├── 📂 core/                      # Business logic
│   ├── __init__.py
│   └── decision_engine.py        # Main scoring engine (400+ lines)
│
├── 📂 models/                    # Data models
│   ├── __init__.py
│   ├── use_case.py              # UseCase + enums (100+ lines)
│   └── recommendation.py        # Recommendation output (80+ lines)
│
├── 📂 ui/                        # User interfaces
│   ├── __init__.py
│   ├── cli.py                   # Interactive CLI (250+ lines)
│   └── streamlit_app.py         # Web interface (300+ lines)
│
├── 📂 examples/                  # Usage examples
│   ├── __init__.py
│   ├── quick_start.py           # Basic usage
│   └── scenarios.py             # 6 real-world scenarios
│
├── 📂 tests/                     # Unit tests
│   ├── __init__.py
│   ├── test_decision_engine.py  # Engine tests
│   └── test_models.py           # Model tests
│
├── 📄 README.md                  # Full documentation
├── 📄 requirements.txt           # Python dependencies
├── 📄 pyproject.toml            # Project configuration
├── 📄 LICENSE                   # MIT License
└── 📄 .gitignore                # Git ignore rules
```

## Decision Logic Summary

| Strategy | Best For | Avoid When |
|----------|----------|------------|
| **Fine-Tuning** | Static data, domain expertise, high budget | Frequent updates, low budget |
| **RAG** | Dynamic data, cost-effective, explainable | Real-time latency critical |
| **Vector DB** | Fast search, low cost, privacy-first | Need generation/reasoning |
| **Hybrid** | Maximum quality, high budget, complex needs | Limited resources/time |

## Scoring Factors

Each strategy is evaluated on:
1. ✅ Data volume compatibility
2. ✅ Update frequency fit
3. ✅ Budget alignment
4. ✅ Latency requirements
5. ✅ Privacy constraints
6. ✅ Quality priority match
7. ✅ Domain specificity needs
8. ✅ Implementation complexity

## Example Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run CLI
python -m ui.cli

# Run web app
streamlit run ui/streamlit_app.py

# Run example scenarios
python examples/scenarios.py

# Run tests
python -m pytest tests/ -v

# Format code (if black installed)
black .

# Type checking (if mypy installed)
mypy core/ models/
```

## Next Steps

1. ✅ Test the CLI interface
2. ✅ Explore the Streamlit web app
3. ✅ Run the example scenarios
4. ✅ Read through the decision engine logic
5. ✅ Customize for your specific needs

## Extending the Project

### Add a New Strategy
1. Add enum to `Strategy` in [models/recommendation.py](models/recommendation.py)
2. Create `_score_new_strategy()` method in [core/decision_engine.py](core/decision_engine.py)
3. Add to `evaluate()` method

### Add New Criteria
1. Add enum to [models/use_case.py](models/use_case.py)
2. Update `UseCase` dataclass
3. Modify scoring logic in decision engine
4. Update UI to collect new input

### Customize Scoring
Edit weights in [core/decision_engine.py](core/decision_engine.py):
```python
score += 20  # Increase bonus
score -= 15  # Increase penalty
```

---

**Ready to use!** 🚀
