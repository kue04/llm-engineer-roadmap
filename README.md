# LLM Starter App

This workspace is now set up as your first LLM application project.

## What You Will Learn

- How to run a FastAPI app locally
- How to call an LLM API from Python
- How to expose the model behind a `/chat` endpoint
- How to test the app before connecting a real API key
- How to grow this starter into tools, RAG, and agent workflows later

## Project Structure

- `main.py`: FastAPI entrypoint
- `schemas.py`: request and response models
- `llm_service.py`: model call wrapper
- `test_main.py`: local tests
- `requirements.txt`: dependencies
- `.env.example`: environment variable template

## Quick Start

1. Create or activate your virtual environment.
2. Install dependencies:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

3. Copy the environment template:

```powershell
Copy-Item .env.example .env
```

4. Add your `OPENAI_API_KEY` to `.env`.
5. Run the app:

```powershell
.\venv\Scripts\python.exe .\main.py
```

6. Open `http://127.0.0.1:8000/docs`.

## First API Call

Try this request in the Swagger UI or with PowerShell:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/chat -ContentType "application/json" -Body '{"message":"用中文给我解释一下什么是提示词工程"}'
```

## 8-Week Learning Roadmap

### Week 1: Python + API Basics

- Learn variables, functions, classes, imports, and virtual environments
- Understand JSON, HTTP, request, response, and status codes
- Run this project locally and read `main.py`
- Task: explain what each route in `main.py` does

### Week 2: FastAPI and Project Structure

- Learn request models, response models, and dependency flow
- Add one new route by yourself, such as `/about`
- Task: return your learning goal from a new endpoint

### Week 3: Calling a Real Model

- Add your API key and send your first real prompt
- Learn the difference between system prompt and user prompt
- Task: modify the tutor prompt in `llm_service.py`

### Week 4: Prompt Engineering

- Practice output constraints, role prompts, and examples
- Make the assistant answer in structured sections
- Task: add a mode like "teacher", "reviewer", or "translator"

### Week 5: Structured Output

- Ask the model to return JSON
- Validate fields with Pydantic
- Task: create an endpoint that returns study advice as structured JSON

### Week 6: Memory and Conversation

- Store chat history
- Limit context length
- Task: let `/chat` accept a short message history list

### Week 7: RAG Basics

- Learn embeddings, chunking, and retrieval
- Add a small local knowledge base
- Task: upload notes and ask questions about them

### Week 8: Shipping a Real Mini Product

- Add simple frontend or Streamlit page
- Deploy the app
- Add logging and basic evaluation cases
- Task: publish a usable study assistant

## Weekly Practice Rhythm

- Monday: learn one concept
- Tuesday: read code
- Wednesday: change one small feature
- Thursday: test and debug
- Friday: write notes about what confused you
- Weekend: build one tiny improvement

## Next Milestones After This Starter

1. Add chat history
2. Add structured JSON output
3. Add document Q&A
4. Add tool calling
5. Add evaluation cases
