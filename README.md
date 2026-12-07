
# Multi-State Festival Market Sentiment Analysis

## 1. Project Overview

This project focuses on analyzing market and consumer sentiment during three major Indian festivals: Sankranthi, Pongal, and Makaravilakku.

The analysis covers five Indian states:

- Andhra Pradesh
- Telangana
- Tamil Nadu
- Kerala
- Karnataka

The project uses **LangChain, Pydantic, and Google's Gemini AI model (gemini-3.5-flash-lite)** to automate the market sentiment analysis pipeline.

It identifies positive and negative market sentiments, consumer preferences, shopping trends, and festival-related business opportunities across different states.

The analyzed results are presented through an interactive HTML dashboard for easy visualization and understanding.

## 2. Project Objectives

- Analyze festival-based market sentiment across five Indian states.
- Understand consumer shopping behavior and preferences.
- Identify positive and negative market trends.
- Generate AI-powered sentiment insights.
- Compare festival-related business opportunities across states.
- Present analytical results through an interactive dashboard.

## 3. Project Features

- Multi-state market sentiment analysis.
- Sankranthi, Pongal, and Makaravilakku festival analysis.
- AI-powered sentiment analysis using Gemini.
- Automated analysis pipeline using LangChain.
- Structured output validation using Pydantic.
- Positive and negative sentiment identification.
- Interactive HTML dashboard generation.
- State-wise and festival-wise market insights.

## 4. Project Structure

```text
sankranthi_sentiment/
│
├── main.py
├── pipeline.py
├── prompts.py
├── schemas.py
├── dsashboard.py
├── .gitignore
├── requirements.txt
├── .env
└── dashboard.html
```

### File Descriptions

| File Name | Description |
|---|---|
| main.py | Main application entry point |
| pipeline.py | Executes the sentiment analysis pipeline |
| prompts.py | Contains prompts for Gemini AI |
| schemas.py | Defines Pydantic data validation schemas |
| dsashboard.py | Generates the interactive HTML dashboard |
| .gitignore | Excludes unnecessary and sensitive files |
| requirements.txt | Contains required Python libraries |
| .env | Stores the Google API key |
| dashboard.html | Generated interactive dashboard |

## 5. Technologies Used

- **Programming Language:** Python
- **AI Model:** Google Gemini (gemini-3.5-flash-lite)
- **LLM Framework:** LangChain
- **Data Validation:** Pydantic
- **Frontend:** HTML, CSS, JavaScript
- **Environment Management:** python-dotenv
- **Dashboard:** Interactive HTML Dashboard

## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/nishatsultanaa/sankranti_sentiment_analysis.git
```

### Step 2: Navigate to the Project Directory

```bash
cd sankranti_sentiment_analysis
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

If Google API Core is required separately, install it using:

```bash
pip install google-api-core
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Google API key:

```env
GOOGLE_API_KEY=your_api_key
```

Replace `your_api_key` with your actual Google API key.

**Security Note:** Never upload your `.env` file or expose your API key on GitHub.

## 7. How to Run the Project

Run the following command from the project directory:

```bash
python main.py
```

### Execution Workflow

When `main.py` is executed:

1. The sentiment analysis pipeline starts.
2. Festival-related market information is processed across five states.
3. Gemini AI analyzes positive and negative market sentiments.
4. Pydantic validates the structured output.
5. The application generates `dashboard.html`.
6. A local web server starts automatically.
7. The terminal displays the dashboard URL.

### Access the Dashboard

The terminal prints a URL similar to:

```text
http://127.0.0.1:<port>/dashboard.html
```

Open the displayed URL in your web browser to access the interactive dashboard.

To stop the local server, press:

```text
Ctrl + C
```

## 8. Dashboard Insights

The interactive dashboard provides:

- Festival-wise market sentiment.
- State-wise sentiment comparison.
- Positive and negative consumer sentiment.
- Consumer shopping trends.
- Festival-related business opportunities.
- Market insights and analytical results.

## 9. Security and Best Practices

- Store API credentials in `.env`.
- Never commit sensitive API keys.
- Add `.env` to `.gitignore`.
- Use a virtual environment for dependency management.
- Keep project dependencies updated.

Example `.gitignore`:

```gitignore
.env
__pycache__/
*.pyc
.venv/
venv/
```

## 10. GitHub Repository

**Project Repository:**

https://github.com/nishatsultanaa/sankranti_sentiment_analysis

## 11. Conclusion

This project demonstrates how Artificial Intelligence and Natural Language Processing can be used to understand festival-based market sentiment.

By integrating LangChain, Pydantic, and Gemini AI, the system automates sentiment analysis across five Indian states and three major festivals.

The interactive HTML dashboard transforms the analyzed information into meaningful insights that help understand consumer behavior, market trends, and business opportunities.
