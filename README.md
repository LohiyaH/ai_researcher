# 🧠 Research Assistant using CrewAI + Gemini + Serper

This is a smart AI-powered research assistant built with [CrewAI](https://github.com/joaomdmoura/crewai), using **Gemini** for text generation and **Serper** for web search. It performs automated topic research and generates a full-length blog post in markdown format.

---

## 🚀 Features

- Takes **user input** for any research topic  
- Uses **Serper** to search the web for fresh, real-time information  
- Uses **Gemini (via LiteLLM)** to:
  - Summarize the findings  
  - Write a clean, professional blog post (~800+ words)  
- Saves the article to a `.md` file automatically  
- Modular and easy to expand (add more agents, tasks, tools)

---

## 📦 Requirements

- Python 3.10+
- API keys for:
  - [Serper.dev](https://serper.dev/)
  - [Google AI Gemini](https://makersuite.google.com/app)

---

## 🛠 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/research-agent.git
cd research-agent
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate    # on macOS/Linux
venv\Scripts\activate       # on Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file:

```env
SERPER_API_KEY=your_serper_api_key
GEMINI_API_KEY=your_google_gemini_api_key
```

---

## 🧠 How It Works

Just run the main script and type your topic:

```bash
python main.py
```

The assistant will:
- Search the web
- Summarize the results
- Write a full-length markdown article
- Save it as: `research_on_<your_topic>.md`

---

## 📂 Output Example

```
research_on_ai_in_healthcare.md
```

---

## 🧩 Tech Stack

- **CrewAI** — Agent orchestration
- **LiteLLM** — Direct Gemini model support
- **Serper.dev** — Google search results
- **Python + dotenv** — Local configuration

---

## 🤝 Contributing

Pull requests are welcome! Open an issue first to discuss what you’d like to change.

---

## 📝 License

This project is licensed under the MIT License.
