#  AI-Powered Talent Sourcing & Candidate Ranking Platform

An AI-powered recruitment platform built with Python and Streamlit that helps recruiters discover, evaluate, rank, and compare candidates based on job descriptions and GitHub profiles.

## Overview

This application automates candidate sourcing and screening by leveraging AI-driven analysis. Recruiters can paste a job description, and the system evaluates candidate profiles, generates cultural fit scores, ranks candidates, and provides detailed recommendations.

## Features

- AI-powered candidate matching
- GitHub profile analysis
- Automated candidate ranking
- Cultural fit assessment
- Interactive recruiter dashboard
- Candidate comparison tool
- Real-time filtering by score
- Streamlit-based user interface

## Tech Stack

- Python
- Streamlit
- GitHub API
- AI/LLM Integration
- Prompt Engineering
- Data Analytics

## Getting Started

### Clone the Repository

```bash
git clone https://github.com/yourusername/ai-recruiter-agent.git

cd ai-recruiter-agent
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```
### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GITHUB_TOKEN=your_github_token
OPENAI_API_KEY=your_openai_key
```

### Run Application

```bash
streamlit run app.py
```

## Application Workflow

1. Paste a Job Description
2. Select minimum candidate score
3. Click **Find Candidates**
4. AI analyzes candidate profiles
5. Candidates are ranked automatically
6. Compare candidates side-by-side

## Key Benefits

- Automates talent sourcing
- Reduces manual screening effort
- Provides AI-driven recommendations
- Improves recruiter productivity
- Enables faster hiring decisions

## Future Improvements

- FastAPI Backend
- PostgreSQL Database
- User Authentication
- Resume Parsing
- ATS Integration
- Email Notifications
- Recruiter Analytics Dashboard

## Author

Shrushty Vandre

## 📄 License

This project is intended for educational and portfolio purposes.
