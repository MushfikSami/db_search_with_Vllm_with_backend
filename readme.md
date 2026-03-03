🗃️ VLLM SQL Query Assistant
An end-to-end Natural Language to SQL (NL2SQL) application. This project uses a Local Qwen-30B LLM to translate English questions into SQL queries, executes them against a SQLite database, and displays the results via a Streamlit dashboard.

🚀 Features
NL2SQL: Convert plain English (e.g., "Who has the highest GPA?") into executable SQL.

Local LLM Integration: Powered by Qwen3-30B-A3B-Instruct via a local vLLM/OpenAI-compatible endpoint.

Production-Ready Backend: Served using BentoML for high-performance model serving.

Interactive UI: Clean data visualization and query history using Streamlit.

🛠️ Project Structure
Plaintext
.
├── backend.py          # BentoML Service & FastAPI logic
├── frontend.py         # Streamlit UI application
├── prompt.py           # SQL generation system prompts
├── students.db         # SQLite database file (100 records)
├── bentofile.yaml      # BentoML build configuration
└── README.md           # Documentation
⚙️ Setup & Installation
1. Prerequisites
Python 3.9+

A running local LLM server (vLLM, LM Studio, or Ollama) at http://localhost:5000/v1

2. Install Dependencies
Bash
pip install bentoml fastapi streamlit langchain-openai pandas requests pydantic
🏃 Running Locally (Development)
You must run the Backend and the Frontend in two separate terminal windows.

Step 1: Start the Backend (BentoML)
Bash
# Run from the project root
bentoml serve backend:SqlService --reload
The API will be live at http://localhost:3000

Step 2: Start the Frontend (Streamlit)
Bash
streamlit run frontend.py
The UI will open in your browser at http://localhost:8501

🐳 Deployment with Docker
BentoML automates the containerization process. Follow these steps to build a production image:

1. Build the Bento
This packages your code, the students.db file, and locks your dependencies.

Bash
bentoml build
2. Containerize
Convert the built Bento into a standard Docker image. Replace TAG with the version generated in the previous step (or use latest).

Bash
bentoml containerize sql_query_assistant:latest
3. Run the Container
Bash
docker run -it --rm -p 3000:3000 sql_query_assistant:latest
📊 Database Schema
The assistant queries the STUDENTS table:
| Field | Type | Description |
| :--- | :--- | :--- |
| StudentID | INTEGER | Unique Identifier |
| FirstName | TEXT | Student's First Name |
| LastName | TEXT | Student's Last Name |
| Major | TEXT | Academic Major |
| GPA | REAL | Grade Point Average (0.0 - 4.0) |

📝 Example Queries to Try
"Show me the top 5 students with the highest GPA."

"How many students are majoring in Computer Science?"

"What is the average GPA for Biology majors?"

🔧 Troubleshooting
ModuleNotFoundError (sqlite3): Ensure sqlite3 is removed from your bentofile.yaml packages list, as it is a Python built-in.

Connection Refused: Verify the backend is running on port 3000 and the LLM server on port 5000.

AttributeError: Double-check that the class name in backend.py matches the one called in bentoml serve.