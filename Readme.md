# 🧠 Daily Global News Digest Agent

This project is an AI-powered news summarizer that fetches global news (Geopolitics, Finance, Stock Markets, AI, etc.), analyzes relations between articles, summarizes them, and sends a structured HTML email digest.

---

## 🚀 Features

- 🔍 Web scraping + AI summarization
- 🧩 Relation analyzer between news stories
- 📰 Categorized news digest (Geopolitics, Finance, AI, etc.)
- 📧 Sends a beautiful HTML email every morning
- 💡 Powered by OpenAI, Tavily, and custom agents

---

## 📦 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

# Create venv
python -m venv venv

# Activate it
# On Linux/macOS:
source venv/bin/activate

# On Windows:
venv\Scripts\activate

# install the dependencies
pip install -r requirements.txt

# set up environment variables
cp .env.example .env

# then open .env and fill in the values:

# run the main script
python main.py

