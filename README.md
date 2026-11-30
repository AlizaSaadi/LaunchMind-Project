# LaunchMind - Multi-Agent Startup Builder

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logoColor=white&logo=python)](https://www.python.org/)
[![Groq](https://img.shields.io/badge/Groq-F54E00?style=flat&logoColor=white&logo=groq)](https://console.groq.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat&logoColor=white&logo=pydantic)](https://docs.pydantic.dev/)

[![GitHub API](https://img.shields.io/badge/GitHub%20API-181717?style=flat&logoColor=white&logo=github)](https://docs.github.com/en/rest)
[![Slack API](https://img.shields.io/badge/Slack%20API-4A154B?style=flat&logoColor=white&logo=slack)](https://api.slack.com/)
[![SendGrid](https://img.shields.io/badge/SendGrid-1A82E2?style=flat&logoColor=white)](https://sendgrid.com/)

## Startup Idea

**Remote Team Productivity Tool** - A tool for remote teams that automatically tracks project progress, identifies bottlenecks, and suggests task reassignments based on individual workload and expertise. The tool helps project managers identify issues before they become problems, team leads optimize task distribution, and team members gain clear visibility into responsibilities and deadlines.

---

## Agent Architecture with Feedback Loop

```
┌─────────────────────┐
│ CEO Agent           │
│ (Orchestrator)      │
└──────────┬──────────┘
           │
           │ 1. Decompose idea into tasks
           ▼
┌─────────────────────┐
│ Product Agent       │
│ Creates spec        │
└──────────┬──────────┘
           │
           │ 2. Returns product spec
           ▼
┌─────────────────────┐
│ CEO Reviews Spec    │<------------------|
└──────────┬──────────┘                   |
           │                              |
   ┌───────┴────────┐                     |
   │                │                     |
   │ 3a. Accept     │ 3b. Reject          |
   ▼                ▼                     |
┌─────────────┐  ┌─────────────────┐      |
│ Engineer    │  │ Revision Req    │      |
│ Builds MVP  │  └────────┬────────┘      |
└──────┬──────┘           │               |
       │                  ▼               |
       │           ┌─────────────┐        |
       │           │ Product Rev │--------|
       │           └──────-──────┘
       │                  
       │                  
       │           
       │           
       │           
       │
       │ 4. MVP Ready
       ▼
┌─────────────────────┐
│ Marketing Agent     │
│Slack campaigns,     |
│ emails              │
└──────────┬──────────┘
           │
           │ 5. Feedback / metrics
           ▼
┌─────────────────────┐
│ CEO Agent           │
│ Iterates strategy   │
└─────────────────────┘
```

---

### Actual Communication Flow with Feedback

| Step | Sender | Receiver | Message Type | Purpose |
|------|--------|----------|--------------|---------|
| 1 | CEO | Product | task | Decompose idea |
| 2 | Product | CEO | result | Return spec |
| 3 | CEO | Product | revision_request | Feedback loop |
| 4 | Product | CEO | result | Revised spec |
| 5 | CEO | Engineer | task | Send spec |
| 6 | Engineer | CEO | result | PR |
| 7 | CEO | Marketing | task | Send spec |
| 8 | Marketing | CEO | result | Email + Slack |

---

### Visual Feedback Loop

```
Product → CEO Review → Accept?
      ↑        ↓ No
      └── Revision Request
```

---

## Platforms Integrated

| Platform | Agent | Action |
|----------|-------|--------|
| GitHub | Engineer | Creates PR with landing page |
| Slack | Marketing | Posts launch announcement |
| SendGrid | Marketing | Sends outreach email |

---

## Demo Links

- **GitHub PR:** https://github.com/AlizaSaadi/LaunchMind-Project/pull/2  
- **Slack Workspace:** https://join.slack.com/t/asstnetwork/shared_invite/zt-3uv329rsh-UdtEezOnr2tckx5jcc69Tg  

---

## Setup Instructions

### Clone Repo
```bash
git clone https://github.com/AlizaSaadi/LaunchMind-Project.git
cd LaunchMind-Project
```

### Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Install
```bash
pip install -r requirements.txt
```

### Environment File
```bash
cp .env.example .env
```

```env
GROQ_API_KEY=your_key
GITHUB_TOKEN=your_token
SLACK_BOT_TOKEN=xoxb-token
SLACK_CHANNEL=#launches
SENDGRID_API_KEY=your_key
```

---

## Run

```bash
python main.py
```

---

## File Structure

```
LaunchMind-Project/
├── agents/
├── tools/
├── main.py
├── message_bus.py
├── requirements.txt
└── README.md
```

---

## Troubleshooting

| Issue | Fix |
|------|-----|
| Slack fails | Invite bot |
| GitHub 404 | Check repo/token |
| Email fails | Verify sender |

---

## Tech Stack

- Groq (LLM)
- Python 3.13
- GitHub API
- Slack API
- SendGrid API
