# ResumeIQ — AI Resume Screener

A Flask web app that uses Claude AI to analyze how well a resume matches a job description.

## What It Does

- Scores your resume against a job description (0–100)
- Returns a verdict: Strong Match / Good Match / Partial Match / Weak Match
- Shows matched and missing keywords
- Lists strengths, gaps, and specific improvement suggestions

## Setup

```bash
git clone <your-repo-url>
cd resume-screener
pip install -r requirements.txt
```

Add your Anthropic API key to `app.py`:
```python
client = anthropic.Anthropic(api_key="YOUR_API_KEY_HERE")
```

Run the app:
```bash
python app.py
```

Open `http://localhost:5000`

## Project Structure

```
resume-screener/
├── app.py              # Flask backend + Anthropic API call
├── requirements.txt
├── README.md
└── templates/
    └── index.html      # Frontend
```

## Tech Stack

Python · Flask · Anthropic Claude API · Vanilla HTML/CSS/JS
