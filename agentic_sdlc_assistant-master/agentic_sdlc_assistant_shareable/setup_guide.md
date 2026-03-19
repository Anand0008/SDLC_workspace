# Comprehensive Local Setup & Execution Guide

Welcome to the **AI Agentic SDLC Assistant**! If you have received this project as a zip file, follow these step-by-step instructions to set everything up from scratch, configure your integrations (GitHub, Jira, Confluence), and run the assistant effortlessly.

## 1. Prerequisites & Extraction
Before you start, ensure you have the following installed:
1. **Python 3.12+**: Required for the core application.
2. **Node.js (v20+)**: Required for running the GitHub MCP server.
3. **uv**: Required for the Jira/Confluence MCP server. Install via pip: `pip install uv`.

**Extract the Zip**: Unzip the contents to a directory of your choice.

## 2. Setting up the Local Environment
Open your terminal (PowerShell recommended on Windows) and navigate into the extracted directory.
```bash
# Create and activate a Python virtual environment
python -m venv venv
.\venv\Scripts\activate   # Mac/Linux: source venv/bin/activate

# Install all Python dependencies
pip install -r requirements.txt

# Install the Global GitHub MCP Server dependencies
npm install -g @modelcontextprotocol/server-github
```

## 3. Configuring Service Integrations
To work end-to-end, the Assistant requires GitHub, Jira, and Confluence credentials.

1. **GitHub Setup**: Generate a Personal Access Token (classic) with **`repo`** scope.
2. **Jira Setup**: Create a free Jira Cloud account/project (e.g., project `IN` or `TODO`). Generate an API token at `https://id.atlassian.com/manage-profile/security/api-tokens`.
3. **Confluence Setup**: Create a Confluence blank space (e.g., Space key `INF`). The Jira API token works here too.

### The `.env` Configuration File
Make a copy of `.env.example` rename it to `.env`, and fill in the details. **CRITICAL:** Ensure `JIRA_POLL_JQL` and `CONFLUENCE_SPACE_KEYS` are correctly targeting your active projects.
```env
LLM_PROVIDER=bedrock   # Ensure you have AWS credentials (or openai + OPENAI_API_KEY)
# ... other config ...
JIRA_URL=https://your-org.atlassian.net
JIRA_USERNAME=<email>
JIRA_API_TOKEN=<redacted>
JIRA_POLL_JQL=project in (IN) AND status = "To Do" ORDER BY created DESC

GITHUB_PERSONAL_ACCESS_TOKEN=<redacted>
GITHUB_REPO_OWNER=your-github-username
GITHUB_REPO_NAME=todo-api
GITHUB_BASE_BRANCH=main

CONFLUENCE_URL=https://your-org.atlassian.net/wiki
CONFLUENCE_SPACE_KEYS=INF

DRY_RUN=true   # Set to false to actually create GitHub PRs
```

## 4. Preparing for Execution (Terminal Layout)
For the best experience (especially for demos), open **4 separate terminal windows** inside the project directory and activate the virtual environment in all of them (`.\venv\Scripts\activate`).

- **Terminal 1 (Main Commands):** Used to trigger ticket runs or health checks.
- **Terminal 2 (Live Log Viewer):** Watch the agents fire in real-time.
  ```powershell
  Get-Content logs\activity.jsonl -Wait 2>$null | ForEach-Object { $_ | python -m json.tool 2>$null || $_ }
  ```
- **Terminal 3 (Metrics API Server):**
  ```bash
  python main.py --mode metrics-server
  # Swagger UI natively available at: http://localhost:8080/docs
  ```
- **Terminal 4 (Streamlit Dashboard):** This provides an interactive visual dashboard of all tickets and metrics!
  ```bash
  streamlit run dashboard.py
  # Automatically opens browser at: http://localhost:8501
  ```

### Resetting Tickets (If re-running a demo)
If a ticket was processed previously, the system will detect it and skip it. To forcefully reset a ticket (e.g., `IN-1`):
```bash
python -c "from persistence.repository import TicketRepository; TicketRepository().request_reprocess('IN-1')"
```

## 5. Running the Assistant (Single & Bulk Modes)
You can run the assistant against specific tickets or leave it running continuously.

### Pre-Flight Checks
In Terminal 1, verify MCP tools and connectivity:
```bash
python main.py --mode metrics
curl http://localhost:8080/health
```

### Running a Single Ticket
Provide the Jira ticket ID (e.g., `IN-1`).
```bash
python main.py --mode single --ticket IN-1
```
*(With `DRY_RUN=true`, it plans and generates code but skips PR creation. Change to `false` for a real PR).*

### Running in Bulk / Scheduler Mode
The assistant will poll Jira explicitly to fetch and process new tickets automatically without human intervention.
```bash
python main.py --mode scheduler
```

### Ready to Go!
Open your browser tabs to Jira, Confluence, GitHub PRs, the Streamlit Dashboard (`http://localhost:8501`), and the Metrics Swagger UI (`http://localhost:8080/docs`), then run `python main.py --mode single --ticket <ISSUE-ID>` in Terminal 1 to watch the magic happen!
