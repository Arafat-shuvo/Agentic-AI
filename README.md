# Agentic AI

<p align="center">
  <img src="https://img.shields.io/badge/Focus-Agentic%20AI-7C3AED?style=for-the-badge" alt="Focus: Agentic AI" />
  <img src="https://img.shields.io/badge/Status-Actively%20Learning-16A34A?style=for-the-badge" alt="Status: Actively Learning" />
  <img src="https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
</p>

A hands-on learning, research, and development repository for **Agentic AI**. It now includes a runnable Python starter package: an OpenAI-compatible model client, tool registry, bounded agent loop, planning, memory, a RAG baseline, a multi-agent pipeline, examples, and tests.

The goal of this repository is to build a strong practical and conceptual foundation, moving from core concepts to reliable, useful agent-based applications.

---

## Table of Contents

- [About](#about)
- [What Is Agentic AI?](#what-is-agentic-ai)
- [Learning Roadmap](#learning-roadmap)
- [Core Topics](#core-topics)
- [Planned Projects](#planned-projects)
- [Technology Stack](#technology-stack)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Learning Principles](#learning-principles)
- [Resources](#resources)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## About

This repository documents a hands-on journey into Agentic AI, combining foundational study, implementation experiments, technical notes, and practical projects.

Topics will include:

- Large Language Models (LLMs) and prompt engineering
- Tool calling and function execution
- Planning, reasoning, and task decomposition
- Memory and context management
- Retrieval-Augmented Generation (RAG)
- Single-agent and multi-agent architectures
- Agent evaluation, observability, and safety
- Deployment and real-world applications

## What Is Agentic AI?

Agentic AI refers to AI systems designed to pursue objectives through a sequence of actions. Depending on the task, an agent may:

1. Receive a goal or instruction.
2. Understand the task and break it into smaller steps.
3. Select tools or information sources.
4. Execute actions and observe the results.
5. Reflect on progress and adjust its plan.
6. Stop when the objective is achieved or when human input is needed.

A useful agent is not simply an LLM with a long prompt. It requires a well-designed control flow, appropriate tools, reliable state management, evaluation, and safeguards.

## Learning Roadmap

| Stage | Focus | Practical Outcome |
|---|---|---|
| 01 | Python and API foundations | Build basic AI-enabled applications |
| 02 | LLM fundamentals and prompting | Work with model APIs and structured outputs |
| 03 | Tool calling and workflows | Build agents that use external tools (implemented) |
| 04 | Planning and reasoning patterns | Decompose and execute multi-step tasks (starter implementation) |
| 05 | Memory and context engineering | Build stateful conversational agents (in-memory starter) |
| 06 | Embeddings, vector search, and RAG | Create knowledge-grounded agents (lexical RAG baseline) |
| 07 | Agent frameworks and orchestration | Develop modular agent workflows |
| 08 | Multi-agent systems | Coordinate specialized agents |
| 09 | Evaluation, security, and reliability | Test and improve agent behaviour |
| 10 | Deployment and production systems | Deliver usable agentic applications |

## Core Topics

### 1. LLM Foundations
- Transformer-based language models
- Tokens, context windows, and inference
- Prompt design and structured generation
- Model selection and API integration

### 2. Agent Architecture
- Agent loop and control flow
- Task planning and decomposition
- Tool selection and execution
- State, memory, and context management
- Human-in-the-loop interaction

### 3. Knowledge and Retrieval
- Embeddings and semantic search
- Vector databases
- Retrieval-Augmented Generation (RAG)
- Hybrid retrieval and reranking
- Grounding and source attribution

### 4. Multi-Agent Systems
- Specialized agent roles
- Collaboration and delegation
- Communication protocols
- Workflow orchestration
- Coordination and failure handling

### 5. Reliability and Responsible AI
- Evaluation and benchmarking
- Tracing and observability
- Prompt injection and tool security
- Permission boundaries
- Cost, latency, and failure recovery

## Planned Projects

Projects will be added as they are developed.

| Project | Description | Status |
|---|---|---|
| Basic Tool-Using Agent | Calls calculator/time tools through an LLM API | Implemented |
| RAG Demo | Retrieves relevant local text snippets | Implemented |
| Multi-Agent Pipeline | Sequential researcher, critic, and writer roles | Starter implementation |
| Agent Evaluation Suite | Unit tests for core building blocks | Starter tests |
| Multi-Agent Research Workflow | Multiple specialized agents collaborating on a task | Planned |
| Agent Evaluation Suite | Experiments for measuring quality and reliability | Planned |

## Technology Stack

The tools below are areas of exploration, not a claim that every framework is already implemented in this repository.

- **Language:** Python
- **LLM integration:** Model APIs and open-source models
- **Data and APIs:** REST APIs, JSON, SQL
- **Retrieval:** Embeddings and vector databases
- **Orchestration:** Agent and workflow frameworks
- **Development:** Jupyter Notebook, VS Code, Git, GitHub
- **Deployment:** FastAPI, Docker, and cloud platforms

## Repository Structure

The repository combines topic-based learning notes with a runnable Python package:

```text
Agentic-AI/
├── README.md
├── foundations/
│   ├── llm-basics/
│   ├── prompt-engineering/
│   └── python-for-agents/
├── agent-architectures/
│   ├── agent-loop/
│   ├── tool-calling/
│   └── planning/
├── memory-and-rag/
│   ├── embeddings/
│   ├── vector-search/
│   └── rag/
├── multi-agent-systems/
├── projects/
├── experiments/
├── notes/
├── resources/
├── src/agentic_ai/\n│   ├── agent.py\n│   ├── models.py\n│   ├── tools.py\n│   ├── planning.py\n│   ├── memory.py\n│   ├── rag.py\n│   └── multi_agent.py\n├── examples/\n├── tests/\n├── docs/\n├── pyproject.toml\n└── requirements.txt
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/Arafat-shuvo/Agentic-AI.git
cd Agentic-AI
```

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt\npip install -e .
```

Run the offline demos and tests (no API key needed; install the package in editable mode first):\n\n```bash\npython examples/offline_demo.py\npython examples/rag_demo.py\npytest\n```\n\nTo run the live tool-using agent, copy `.env.example` to `.env`, add your API key and model settings, then run:\n\n```bash\nset -a && source .env && set +a\npython examples/basic_agent.py\n```\n\nThe client supports OpenAI-compatible `/chat/completions` endpoints. **Never commit API keys, passwords, access tokens, or private data to GitHub.**

## Learning Principles

- Learn concepts before relying on frameworks.
- Prefer small, reproducible experiments.
- Document assumptions, results, and limitations.
- Evaluate agents on task success, reliability, latency, and cost.
- Keep humans in control of consequential actions.
- Treat security and responsible use as design requirements.

## Resources

A curated list of documentation, papers, tutorials, and datasets will be maintained as the repository develops.

- [Hugging Face](https://huggingface.co/docs) — models, datasets, and ecosystem documentation
- [PyTorch](https://pytorch.org/docs/stable/index.html) — deep learning framework
- [LangChain](https://python.langchain.com/docs/introduction/) — LLM application and agent development
- [LlamaIndex](https://docs.llamaindex.ai/) — data and retrieval-oriented LLM applications
- [FastAPI](https://fastapi.tiangolo.com/) — Python API development

## Contributing

Suggestions, corrections, learning resources, and practical examples are welcome. For substantial changes, open an issue first to discuss the proposed contribution.

## Author

**Md. Arafat Hossain**  
Research Assistant | AI, Deep Learning, and Data Science

- GitHub: [@Arafat-shuvo](https://github.com/Arafat-shuvo)

## License

This project is intended to be released under the [MIT License](https://opensource.org/license/mit/). A license file will be added to the repository.
