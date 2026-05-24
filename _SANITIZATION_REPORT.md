# Sanitization Report

**Source:** `C:\Users\anand\Downloads\SDLC`
**Destination:** `C:\Users\anand\Downloads\_clean_uploads\SDLC`

## Summary

- 202 files copied
- 20 files deleted
- 15 files had patterns scrubbed
- 0 files kept with suspicious names (manual review recommended)

## Deleted files

- `.claude` — dir name in DELETE_DIR_NAMES (.claude)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\.env` — exact-name match in DELETE_EXACT_NAMES (.env)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\.git` — dir name in DELETE_DIR_NAMES (.git)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\agents\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\app_logging\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\config\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\llm\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\mcp_client\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\metrics\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\persistence\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\prompts\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\scheduler\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\schemas\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\tests\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\tests\integration\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\tests\unit\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\utils\__pycache__` — dir name in DELETE_DIR_NAMES (__pycache__)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\venv` — dir name in DELETE_DIR_NAMES (venv)
- `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\venv1` — contains venv marker (pyvenv.cfg)

## Scrubbed inline


### `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\.env.example`

- [ENV_STYLE_SECRET] `JIRA_API_TOKEN=FILL_THIS_IN`
- [ENV_STYLE_SECRET] `GITHUB_PERSONAL_ACCESS_TOKEN=FILL_THIS_IN`
- [ENV_STYLE_SECRET] `METRICS_API_KEY=local-test-key-changeme`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\demo_guide_text.txt`

- [PERSONAL_PATH_WIN] `C:\Users\anand`
- [PERSONAL_PATH_WIN] `C:\Users\anand`
- [PERSONAL_PATH_WIN] `C:\Users\anand`
- [PERSONAL_PATH_WIN] `C:\Users\anand`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\extract_docx.py`

- [PERSONAL_PATH_WIN] `C:\Users\anand`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\github_project_and_confluence_setup_guide.md`

- [EMAIL] `your@email.com`
- [ENV_STYLE_SECRET] `JIRA_API_TOKEN=your-jira-api-token`
- [ENV_STYLE_SECRET] `GITHUB_PERSONAL_ACCESS_TOKEN=ghp_your_token_here`
- [ENV_STYLE_SECRET] `METRICS_API_KEY=mysecretkey123`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\README.md`

- [EMAIL] `you@company.com`
- [ENV_STYLE_SECRET] `OPENAI_API_KEY=sk-...`
- [ENV_STYLE_SECRET] `JIRA_API_TOKEN=your_jira_api_token`
- [ENV_STYLE_SECRET] `GITHUB_PERSONAL_ACCESS_TOKEN=ghp_...`
- [ENV_STYLE_SECRET] `METRICS_API_KEY=your-secret-key`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\setup_guide.md`

- [EMAIL] `your@email.com`
- [ENV_STYLE_SECRET] `JIRA_API_TOKEN=your-jira-api-token`
- [ENV_STYLE_SECRET] `GITHUB_PERSONAL_ACCESS_TOKEN=ghp_your_token_here`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\logs\llm_calls.jsonl`

- [POSTGRES_URL_CRED] `postgresql://user:pass@`
- [POSTGRES_URL_CRED] `postgresql://user:pass@`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@app.websocket`
- [EMAIL] `n@app.websocket`
- [EMAIL] `n@pytest.fixture`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.fixture`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `n@pytest.mark.asyncio`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [EMAIL] `no-reply@infinity-platform.com`
- [SECRET_ASSIGN] `nSECRET_KEY = 'your-secret-key'`
- [SECRET_ASSIGN] `nSECRET_KEY = 'your-secret-key'`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\tests\unit\test_sanitizer.py`

- [EMAIL] `a@x.com`
- [EMAIL] `b@y.org`
- [EMAIL] `admin@corp.io`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant-master\utils\sanitizer.py`

- [EMAIL] `user@domain.tld`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant_shareable\.env.example`

- [ENV_STYLE_SECRET] `JIRA_API_TOKEN=FILL_THIS_IN`
- [ENV_STYLE_SECRET] `GITHUB_PERSONAL_ACCESS_TOKEN=FILL_THIS_IN`
- [ENV_STYLE_SECRET] `METRICS_API_KEY=local-test-key-changeme`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant_shareable\github_project_and_confluence_setup_guide.md`

- [EMAIL] `your@email.com`
- [ENV_STYLE_SECRET] `JIRA_API_TOKEN=your-jira-api-token`
- [ENV_STYLE_SECRET] `GITHUB_PERSONAL_ACCESS_TOKEN=ghp_your_token_here`
- [ENV_STYLE_SECRET] `METRICS_API_KEY=mysecretkey123`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant_shareable\README.md`

- [EMAIL] `you@company.com`
- [ENV_STYLE_SECRET] `OPENAI_API_KEY=sk-...`
- [ENV_STYLE_SECRET] `JIRA_API_TOKEN=your_jira_api_token`
- [ENV_STYLE_SECRET] `GITHUB_PERSONAL_ACCESS_TOKEN=ghp_...`
- [ENV_STYLE_SECRET] `METRICS_API_KEY=your-secret-key`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant_shareable\setup_guide.md`

- [EMAIL] `your@email.com`
- [ENV_STYLE_SECRET] `JIRA_API_TOKEN=your-jira-api-token`
- [ENV_STYLE_SECRET] `GITHUB_PERSONAL_ACCESS_TOKEN=ghp_your_token_here`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant_shareable\tests\unit\test_sanitizer.py`

- [EMAIL] `a@x.com`
- [EMAIL] `b@y.org`
- [EMAIL] `admin@corp.io`

### `agentic_sdlc_assistant-master\agentic_sdlc_assistant_shareable\utils\sanitizer.py`

- [EMAIL] `user@domain.tld`

## Next step

```bash
python _github_sanitizer.py scan "C:\Users\anand\Downloads\_clean_uploads\SDLC" --strict
```

Must return `OK — 0 findings` before any push.
