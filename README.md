# 📚 Literature Review Agent

> AI-powered multi-agent system for automated literature reviews

## Overview

An intelligent literature review assistant built with a **multi-agent collaboration architecture**. The system automates the entire workflow from paper discovery to final review generation, reducing 1-2 weeks of manual research to 2-3 hours.

## Architecture

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────────┐
│ Fetch Agent  │───>│ Parse Agent │───>│Compare Agent│───>│ Synthesize Agent│
│              │    │             │    │             │    │                 │
│ Semantic     │    │ Structure   │    │ Cross-paper │    │ LLM-powered     │
│ Scholar API  │    │ & Extract   │    │ Analysis    │    │ Review Writing  │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────────┘
```

### Agents

| Agent | Responsibility |
|-------|---------------|
| **Fetch Agent** | Searches Semantic Scholar API for relevant papers |
| **Parse Agent** | Extracts methodology, findings, and key points from abstracts |
| **Compare Agent** | Performs cross-paper thematic analysis and identifies research gaps |
| **Synthesize Agent** | Generates the final structured literature review using LLM |

## Setup

```bash
# Clone and install
pip install -r requirements.txt

# Configure API keys (optional - works without them using fallback data)
cp .env.example .env
# Edit .env with your keys
```

## Usage

### Web UI (Streamlit)
```bash
streamlit run app.py
```

### Programmatic
```python
from src.orchestrator import LiteratureReviewOrchestrator

orchestrator = LiteratureReviewOrchestrator()
review = orchestrator.run("Large Language Models in Education")
print(review)
```

## Configuration

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for LLM-powered review generation | No (uses template fallback) |
| `SEMANTIC_SCHOLAR_API_KEY` | Semantic Scholar API key for paper search | No (uses fallback data) |
| `MODEL_NAME` | OpenAI model to use (default: `gpt-4o`) | No |
| `MAX_PAPERS` | Default number of papers to fetch (default: `10`) | No |

## Project Structure

```
├── app.py                      # Streamlit web interface
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variable template
└── src/
    ├── orchestrator.py         # Pipeline coordinator
    ├── config/
    │   └── settings.py         # Configuration management
    └── agents/
        ├── base_agent.py       # Abstract base class
        ├── fetch_agent.py      # Paper discovery agent
        ├── parse_agent.py      # Content parsing agent
        ├── compare_agent.py    # Cross-paper analysis agent
        └── synthesize_agent.py # Review generation agent
```

## Performance

- **Time**: 1-2 weeks → 2-3 hours (90% reduction)
- **Token usage**: ~2M tokens/day with full LLM integration
- **Coverage**: Reduces information遗漏 risk through systematic analysis
