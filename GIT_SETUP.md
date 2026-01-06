# 🚀 Git Setup Instructions

## Initialize Git Repository

```bash
cd /Users/youssefaitelourf/Desktop/Projets\ Perso/ai-architect-simulator

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: AI Architect Simulator v1.0

✨ Features:
- Decision engine with 4 LLM architecture strategies
- CLI and Streamlit interfaces
- 8 evaluation dimensions
- 6 real-world example scenarios
- Complete documentation
- Unit tests

🏗️ Architecture:
- Clean separation: core/models/ui/examples/tests
- Type-safe dataclasses
- Explainable scoring system
- SOLID principles

📦 Deliverables:
- Production-ready code
- Professional README
- Quick start guide
- MIT license
- Example scenarios"
```

## Create GitHub Repository

### Option 1: Via GitHub CLI
```bash
# Install GitHub CLI if not already installed
# brew install gh

# Login to GitHub
gh auth login

# Create repository
gh repo create ai-architect-simulator --public --source=. --remote=origin --push

# Or for private repository
gh repo create ai-architect-simulator --private --source=. --remote=origin --push
```

### Option 2: Via Web Interface
1. Go to https://github.com/new
2. Repository name: `ai-architect-simulator`
3. Description: `Interactive decision-support system that recommends the optimal LLM architecture for your use case`
4. Choose Public or Private
5. DON'T initialize with README (we already have one)
6. Click "Create repository"

Then run:
```bash
git remote add origin https://github.com/YOUR_USERNAME/ai-architect-simulator.git
git branch -M main
git push -u origin main
```

## Repository Settings (Optional)

### Topics to Add
Go to your repository on GitHub and add these topics:
- `llm`
- `ai-architecture`
- `rag`
- `fine-tuning`
- `decision-support`
- `machine-learning`
- `python`
- `streamlit`
- `cli`

### About Section
```
🏗️ Interactive simulator that recommends the optimal LLM architecture (Fine-Tuning, RAG, Vector DB, or Hybrid) based on your use case requirements
```

### Repository URL
```
https://github.com/YOUR_USERNAME/ai-architect-simulator
```

## Update README with Correct URLs

After creating the repository, update these URLs in README.md:
- Replace `yourusername` with your actual GitHub username
- Update the repository URL in badges
- Update clone URL in Quick Start section

## Deploy Streamlit App (Optional)

### Streamlit Cloud
1. Go to https://streamlit.io/cloud
2. Sign in with GitHub
3. Click "New app"
4. Select your repository
5. Main file path: `ui/streamlit_app.py`
6. Python version: 3.9+
7. Click "Deploy"

Your app will be live at: `https://your-app-name.streamlit.app`

## Future Git Workflow

```bash
# Create a new branch for feature
git checkout -b feature/new-strategy

# Make changes, then:
git add .
git commit -m "Add new strategy: ..."

# Push branch
git push origin feature/new-strategy

# Create PR on GitHub
# Merge when ready

# Update main branch locally
git checkout main
git pull origin main
```

## Pre-commit Hooks (Optional)

```bash
# Install pre-commit
pip install pre-commit

# Create .pre-commit-config.yaml
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: https://github.com/psf/black
    rev: 23.12.1
    hooks:
      - id: black
        language_version: python3.9

  - repo: https://github.com/pycqa/isort
    rev: 5.13.2
    hooks:
      - id: isort

  - repo: https://github.com/pycqa/flake8
    rev: 7.0.0
    hooks:
      - id: flake8
        args: [--max-line-length=100]
EOF

# Install hooks
pre-commit install

# Run on all files
pre-commit run --all-files
```

## CI/CD with GitHub Actions (Optional)

Create `.github/workflows/tests.yml`:
```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.9', '3.10', '3.11', '3.12']

    steps:
    - uses: actions/checkout@v3
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install pytest
    - name: Run tests
      run: |
        export PYTHONPATH=$PWD
        python -m pytest tests/ -v
```

## Git Ignore Already Set Up ✅

The `.gitignore` file is already configured to ignore:
- Python cache files
- Virtual environments
- IDE files
- Streamlit cache
- Environment variables

## Ready to Push! 🚀

Your project is now ready to be shared with the world!

```bash
# Final check before pushing
git status

# All good? Push!
git push -u origin main
```

## Share Your Project

Add to your:
- 💼 LinkedIn: "Built an AI architecture decision-support system"
- 🐦 Twitter/X: Share with #LLM #MachineLearning #Python
- 📧 Portfolio: Include link in your resume/CV
- 💬 Discord/Slack: Share in AI/ML communities

## Star This Repo ⭐

Don't forget to star your own repo so others discover it! 😄
