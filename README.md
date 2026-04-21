# AI Finance Agent

> **Work in progress.** This README is a placeholder and will be reorganised once the project is complete.

## Project Structure

```
ai-finance-agent/
│
├── app/
│   ├── api/                # FastAPI routes
│   ├── agents/             # Agent definitions (LangChain)
│   ├── tools/              # Custom LangChain tools
│   ├── chains/             # RAG pipelines
│   ├── models/             # Schemas (Pydantic)
│   └── services/           # Business logic
│
├── data/                   # Local data files
├── notebooks/              # Experiments and prototypes
├── tests/                  # Unit and integration tests
├── main.py                 # Entry point
├── pyproject.toml          # Project dependencies (uv)
├── uv.lock                 # Locked dependency versions
├── .python-version         # Python version pin
└── .gitignore
```

## Stack

- **LLM**: Local model via [LMStudio](https://lmstudio.ai) (OpenAI-compatible API)
- **Agent framework**: [LangChain](https://python.langchain.com)
- **API**: FastAPI *(planned)*
- **Python**: 3.14+


Structured output (very important)

Use Pydantic:
{
  "summary": "...",
  "recommendation": "Buy/Hold/Sell",
  "risks": [...],
  "confidence": 0.82
}