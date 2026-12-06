# AI_RESUME_ANALYZER_TELEGRAM_CHATBOT

AI Resume Analyzer Telegram Chatbot

An AI-powered Telegram chatbot that analyzes a candidate's resume against a Job Description (JD) and provides suggestions to improve the resume for a specific job role.

Project Overview

The AI Resume Analyzer helps job seekers understand how well their resume matches a job description.

Users can upload their resume in PDF format and provide a job description as text. The chatbot extracts the resume content and uses Google Gemini to generate an analysis report with a resume match score, weaknesses, missing skills, and improvement suggestions.

Key Features

- PDF Resume Upload: Accepts resumes in PDF format through Telegram.
- Text Extraction: Extracts resume content using PyPDF.
- Job Description Analysis: Compares resume content with the provided job description.
- AI-Powered Analysis: Uses Google Gemini 2.5 Flash to generate the analysis.
- Resume Match Score: Provides an estimated match score out of 100.
- Weakness Identification: Highlights areas that need improvement.
- Missing Skills Detection: Identifies essential and preferred skills missing from the resume.
- Improvement Suggestions: Recommends changes to the profile summary, technical skills, and project descriptions.
- Telegram Integration: Provides an interactive chatbot interface.
- Deployment Support: Supports local execution and Render webhook configuration.

Technology Stack

Technology| Purpose
Python| Backend development
Telegram Bot API| Chatbot interface
python-telegram-bot| Telegram bot handling
Google Gemini 2.5 Flash| AI-based resume analysis
LangChain| Gemini model integration
LangGraph| AI analysis workflow
PyPDF| PDF text extraction
python-dotenv| Environment variable management
Render| Deployment

Project Architecture

AI_RESUME_ANALYZER_TELEGRAM_CHATBOT/

│
├── agent/

│   ├── graph.py

│   ├── nodes.py

│   └── states.py

│
├── bot/
│   ├── handlers.py
│   └── states.py
│

├── database/
│   └── db.py

│
├── prompts/
│   └── RESUME_ANALYSIS_PROMPT.py

│
├── services/
│   ├── keyword_analyzer.py
│   ├── pdf_service.py
│   ├── recommendation.py
│   ├── resume_analyzer.py
│   └── scoring_engine.py

│
├── app.py
├── config.py
├── requirements.txt
└── README.md

How It Works

1. The user starts the chatbot using "/start".
2. The user uploads a resume in PDF format.
3. The bot extracts text from the uploaded PDF.
4. The user sends the Job Description as text.
5. The resume and Job Description are passed to the LangGraph analysis workflow.
6. Google Gemini analyzes the resume against the job requirements.
7. The chatbot returns an analysis report.

Analysis Report

The generated report includes:

- Resume Match Score: Estimated resume and job-description relevance out of 100.
- Weaknesses: Important areas that need improvement.
- Missing Skills: Essential and preferred skills identified from the job description.
- Suggested Resume Changes:
  - Profile summary improvements.
  - Technical skills improvements.
  - Project description improvements.

Note: The match score is an AI-generated estimate, not an official ATS score.

Installation and Setup

1. Clone the repository

git clone https://github.com/gow504/AI_RESUME_ANALYZER_TELEGRAM_CHATBOT.git
cd AI_RESUME_ANALYZER_TELEGRAM_CHATBOT

2. Create a virtual environment

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Configure environment variables

Create a ".env" file in the project root directory.

TELEGRAM_BOT_TOKEN=your_telegram_bot_token
GOOGLE_API_KEY=your_google_api_key

- Create a Telegram bot using "BotFather" (https://t.me/BotFather).
- Get your Google API key from "Google AI Studio" (https://aistudio.google.com/).

Important: Never upload your ".env" file or expose your API keys on GitHub.

5. Run the application

python app.py

Open your Telegram bot and send "/start" to begin.

Deployment

The application supports webhook-based execution for Render.

Configure the following environment variables in your Render service:

TELEGRAM_BOT_TOKEN=your_telegram_bot_token
GOOGLE_API_KEY=your_google_api_key
WEBHOOK_SECRET=your_webhook_secret

Use the following start command:

python app.py

The application uses Render's external URL and port environment variables to configure the Telegram webhook.

Current Limitations

- Job descriptions are currently accepted as text messages.
- Scanned PDFs or image-only PDFs may not produce extractable text.
- The match score is an estimated AI result.
- Follow-up question handling is not connected to the analysis workflow yet.
- Analysis history is not currently stored in a persistent database.

Future Improvements

- Add Job Description URL extraction.
- Implement interactive follow-up questions.
- Improve keyword matching and scoring accuracy.
- Add persistent storage for analysis history.
- Support additional resume formats.

Author

Gowtham Sanapa

- GitHub: "gow504" (https://github.com/gow504)
- Project Repository: "AI Resume Analyzer Telegram Chatbot" (https://github.com/gow504/AI_RESUME_ANALYZER_TELEGRAM_CHATBOT)

---

If you find this project useful, consider giving the repository a star.
