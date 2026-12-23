# Hi, I'm Deepak Kumar

**Data Scientist and Full Stack AI Developer** based in India.

I build churn models, and I build the AI apps around the data: RAG chat, multi-agent workflows and voice agents, from the FastAPI backend to the Next.js frontend.

[LinkedIn](https://www.linkedin.com/in/deepak-kumar008/)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/churn-dark.svg">
  <img src="images/churn-light.svg" width="100%" alt="Animation of my churn model on 2,026 test customers. It finds 313 of the 326 who left, with 97 false alarms and 13 missed.">
</picture>

*Every dot is a real test result from my churn model: one dot, one customer.*

## Data science

### Bank customer churn prediction
Predicts which credit card customers are likely to leave, and who is worth contacting.

| Model | Validation PR-AUC |
|---|---|
| Baseline | 0.160 |
| Logistic regression | 0.774 |
| **XGBoost** | **0.959** |

- On 2,026 unseen test customers it found 313 of 326 churners, with 97 false alarms.
- The contact threshold is chosen by expected campaign profit, using example costs, not by accuracy.
- I tested the score for leakage. Without transaction and balance features, PR-AUC falls to 0.498, so low activity may be a result of leaving, not an early warning.
- Includes SQL views, a recall check by gender, a FastAPI prediction endpoint, tests and CSVs for Power BI.

![Left: transaction count and amount matter most to the churn model. Right: predicted churn closely matches actual churn on the test set.](images/churn-model-report.png)

`Python` `SQL` `scikit-learn` `XGBoost` `FastAPI`

## AI applications

| Project | What it does | Built with |
|---|---|---|
| [Streaming RAG Chat](https://github.com/deepaksahani08/Streaming-Rag-Chat) | Chat with your PDFs. Combines dense and BM25 search, reranks the results and streams answers with page sources. | FastAPI, Qdrant, Gemini, MongoDB, Next.js |
| [Multi-Agent Orchestration](https://github.com/deepaksahani08/multi-agent-orchestration) ([demo](https://multi-agent-orchestration-chi.vercel.app)) | A guardrail checks each request, then planner, research, analysis and report agents write a report you can export to PDF or DOCX. | LangGraph, LangChain, Gemini, FastAPI, Next.js |
| [AI Voice Agent](https://github.com/deepaksahani08/Livekit_Ai_Voice_Agent) | A real-time voice assistant that listens and replies in Hindi. | LiveKit, Sarvam AI, Gemini, Next.js |
| [NeoRag](https://github.com/deepaksahani08/NeoRag) | An agent that answers questions from biology textbooks. | CrewAI, LlamaIndex, ChromaDB |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/agents-dark.svg">
  <img src="images/agents-light.svg" width="100%" alt="How the multi-agent app works: guardrail, planner, research, analysis, report, evaluation. Unsafe requests stop at the guardrail.">
</picture>

*How a request moves through the multi-agent app.*

## Tools I use

- **Data and ML:** Python, SQL, pandas, scikit-learn, XGBoost, Power BI
- **LLM and RAG:** LangGraph, LangChain, LlamaIndex, CrewAI, Qdrant, ChromaDB, Gemini
- **Full stack:** FastAPI, Next.js, React, TypeScript, MongoDB, Docker

## Get in touch

Hiring for data science or AI engineering, or building an AI app over your own data? Message me on [LinkedIn](https://www.linkedin.com/in/deepak-kumar008/).
