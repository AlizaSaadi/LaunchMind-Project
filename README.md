# LaunchMind - Multi-Agent Startup Builder

---

## Overview

LaunchMind is a multi-agent system that autonomously runs a micro-startup from idea to execution. The system consists of four AI agents that collaborate to:

- Decompose startup ideas  
- Generate product specifications  
- Build HTML landing pages via GitHub  
- Create marketing assets  
- Send outreach emails  
- Post announcements to Slack  

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/AlizaSaadi/LaunchMind-Project.git
cd LaunchMind-Project
```

---

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Create an Environment File

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile

GITHUB_TOKEN=your_github_token_here
GITHUB_REPO=AlizaSaadi/LaunchMind-Project

SLACK_BOT_TOKEN=xoxb-your_slack_bot_token_here
SLACK_CHANNEL=#launches

SENDGRID_API_KEY=your_sendgrid_key_here
FROM_EMAIL=your_verified_email@example.com
TEST_EMAIL=your_test_email@example.com
```

---

### 5. Set Up GitHub

1. Create a public repository on GitHub  
2. Go to **Settings → Developer settings → Personal access tokens → Tokens (classic)**  
3. Generate a new token with **repo** scope  
4. Copy the token (starts with `ghp_`)  
5. Add it to `.env` as `GITHUB_TOKEN`  

---

### 6. Set Up Slack

1. Go to https://api.slack.com/apps  
2. Click **Create New App → From scratch**  
3. Name your app **"LaunchMind Bot"**  
4. Select your workspace  

**OAuth Setup:**
- Go to **OAuth & Permissions**
- Add Bot Token Scopes:
  - `chat:write`
  - `channels:read`
  - `channels:join`

**Install App:**
- Click **Install to Workspace**
- Copy the Bot Token (`xoxb-...`)
- Add it to `.env` as `SLACK_BOT_TOKEN`

**Create Channel:**
- Create a channel named `#launches` in Slack  

**Invite Bot:**
```
/invite @LaunchMind Bot
```

---

### 7. Set Up SendGrid

1. Go to https://sendgrid.com  
2. Create a free account  
3. Go to **Settings → API Keys**  
4. Create a new API key with **Mail Send** permission  
5. Copy the key (starts with `SG.`)  
6. Add it to `.env` as `SENDGRID_API_KEY`  

**Verify Sender:**
- Go to **Settings → Sender Authentication**
- Verify a sender email
- Add it as `FROM_EMAIL`

---

### 8. Set Up Groq API

1. Go to https://console.groq.com  
2. Sign up for a free account  
3. Create an API key (starts with `gsk_`)  
4. Add it to `.env` as `GROQ_API_KEY`  

---

### 9. Run the System

```bash
python main.py
```

Enter your startup idea when prompted.

---

## File Structure

```text
LaunchMind-Project/
├── agents/
│   ├── __init__.py
│   ├── ceo_agent.py
│   ├── product_agent.py
│   ├── engineer_agent.py
│   └── marketing_agent.py
├── tools/
│   ├── github_tool.py
│   ├── slack_tool.py
│   └── email_tool.py
├── main.py
├── message_bus.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Troubleshooting

| Issue | Solution |
|------|---------|
| GROQ_API_KEY not found | Check `.env` file |
| GitHub 404 error | Ensure repo is public and token has repo scope |
| Slack message fails | Verify bot is invited to `#launches` |
| Email not received | Check spam or verify sender email |
| Module not found | Run `pip install -r requirements.txt` |

---

## Technologies Used

- **LLM:** Groq (Llama 3.3 70B)  
- **Language:** Python 3.13  
- **APIs:** GitHub REST API, Slack Web API, SendGrid API  
