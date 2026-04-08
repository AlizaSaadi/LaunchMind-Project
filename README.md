# LaunchMind - Multi-Agent Startup Builder

## Startup Idea

**Remote Team Productivity Tool** - A tool for remote teams that automatically tracks project progress, identifies bottlenecks, and suggests task reassignments based on individual workload and expertise. The tool helps project managers identify issues before they become problems, team leads optimize task distribution, and team members gain clear visibility into responsibilities and deadlines.

---

## Agent Architecture

```
┌─────────────────────┐
│      CEO Agent      │
│   (Orchestrator)    │
└──────────┬──────────┘
           │
     Task Assignment
           │
┌──────────┼──────────┐
│          │          │
▼          ▼          ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   Product   │ │  Engineer   │ │ Marketing   │
│    Agent    │ │    Agent    │ │    Agent    │
└──────┬──────┘ └──────┬──────┘ └──────┬──────┘
       │               │               │
 Product Spec      GitHub PR      Email/Slack
       │               │               │
       ▼               ▼               ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   Output    │ │   Output    │ │   Output    │
└─────────────┘ └─────────────┘ └─────────────┘
```

---

## Agent Communication Flow

| Sender | Receiver | Message Type | Purpose |
|--------|----------|--------------|---------|
| CEO | Product | task | Decompose idea into product spec |
| Product | CEO | result | Return product specification |
| CEO | Product | revision_request | Request improvements |
| CEO | Engineer | task | Send product spec |
| Engineer | CEO | result | Return GitHub PR |
| CEO | Marketing | task | Send spec + PR |
| Marketing | CEO | result | Confirm email + Slack |

---

## Feedback Loop

The CEO agent reviews outputs and may request revisions (up to 3 attempts), enabling dynamic decision-making rather than a fixed pipeline.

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
