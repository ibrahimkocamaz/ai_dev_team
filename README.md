# AI Development Team Orchestration System
Automated development workflow using LangChain agents and LangGraph state machine.

## Quick Start

1. **Install Ollama:**
   - Download from [ollama.com](https://ollama.com)
   - Or use: `curl -fsSL https://ollama.com/install.sh | sh` (Linux/Mac)

2. **Pull a coding model:**
   ```bash
   ollama pull deepseek-coder:33b
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start Ollama server:**
   ```bash
   ollama serve
   ```

5. **Test the system:**
   ```bash
   python main.py test
   ```

4. **Run feature development:**
   ```bash
   python main.py "Your feature description"
   ```

## System Architecture

```
/docs              - Project documentation
  roadmap.md       - Development phases and scope
  architecture.md  - System architecture rules
  coding-rules.md  - Code quality standards
  execution-spec.md - Agent workflow specification

/ai                - AI orchestration layer
  state.py         - LangGraph state model
  agents.py        - LangChain agent definitions
  tools.py         - Agent tool system
  graph.py         - Workflow state machine

main.py            - Entry point
```

## Recommended Models

**Default (32GB+ RAM):**
- **`deepseek-coder:33b`** ⭐ - Best coding model (Recommended)

**Alternatives based on hardware:**
- **`codellama:13b`** - Good for coding (12GB+ RAM)
- **`llama3.1:8b`** - Balanced performance (8GB+ RAM)  
- **`codellama:7b`** - Lightweight option (6GB+ RAM)

Pull the default model:
```bash
ollama pull deepseek-coder:33b
```

## Agents

- **Team Leader**: Feature breakdown and validation
- **Developer**: Implementation and coding
- **Reviewer**: Quality assurance and compliance
- **Tester**: Test execution and validation

## Workflow

```
Team Leader → Developer → Reviewer → Tester → Team Leader (final) → Complete
                ↑            |           |
                |___(retry)__|___(retry)_|
                     (max 3 retries)
```

## Rules

- Maximum 3 retries before human escalation
- Strict JSON output from all agents
- No modification of core docs without approval
- All code must pass review and tests

## Output Format

```json
{
  "status": "ai_dev_team_initialized",
  "agents": ["Team Leader", "Developer", "Reviewer", "Tester"],
  "workflow_ready": true,
  "retry_limit": 3
}
```
