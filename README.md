# 🚀 fastapi-gpt-summarizer

A production-ready **Summarizer API** built with **FastAPI** and **OpenAI GPT models**.  
Supports multiple summarization styles (`brief`, `bullet-points`, `meeting-notes`) and enforces **structured JSON output** using Pydantic and OpenAI’s `response_format` with retry logic.

---

## ✨ Features
- Summarize any text into different styles
- Strict JSON schema enforcement for reliable outputs
- `/health` endpoint for service monitoring
- Auto-generated interactive docs at `/docs`
- Containerized with Docker for easy deployment

---

## 🛠 Tech Stack
- **FastAPI** (API framework)
- **OpenAI GPT models**
- **Pydantic** (input/output validation)
- **Uvicorn** (ASGI server)
- **Docker** (deployment)

---

## 📦 Installation (local)

1. Clone the repo
   ```bash
   git clone https://github.com/<your-username>/fastapi-gpt-summarizer.git
   cd fastapi-gpt-summarizer
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the server
   ```bash
   uvicorn main:app --reload --port 8080
   ```

4. Open API docs: [http://127.0.0.1:8080/docs](http://127.0.0.1:8080/docs)

---

## 🐳 Run with Docker

1. Build the Docker image:
   ```bash
   docker build -t fastapi-gpt-summarizer .
   ```

2. Run the container (pass your API key):
   ```bash
   docker run -p 8080:8080 -e OPENAI_API_KEY=$OPENAI_API_KEY fastapi-gpt-summarizer
   ```

3. Test health endpoint:
   ```bash
   curl http://127.0.0.1:8080/health
   ```

   ✅ Response:
   ```json
   {"status": "ok"}
   ```

---

## 🔎 Example API Usage

### Request
```bash
curl -X POST "http://127.0.0.1:8080/summarize"      -H "Content-Type: application/json"      -d '{
           "text": "Yesterday we discussed the new project timeline. The deadline was moved to next month and tasks were reassigned.",
           "style": "meeting-notes"
         }'
```

### Response
```json
{
  "summary": "- Discussed project timeline\n- Deadline shifted to next month\n- Tasks reassigned"
}
```

---

## 📂 Project Structure

```
fastapi-gpt-summarizer/
├── main.py            # FastAPI app
├── requirements.txt   # Python dependencies
├── Dockerfile         # Docker setup
└── README.md          # Project docs
```

---

## 📌 Resume Bullet

> Built and deployed a **Summarizer API** using OpenAI GPT models with style presets (brief, bullet-points, meeting-notes). Enforced structured JSON schema with Pydantic + retry logic. Containerized with Docker and served via FastAPI.

---

## 📜 License
MIT