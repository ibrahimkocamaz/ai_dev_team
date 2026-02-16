"""
Simplified Agent Runner
Direct LLM-based agents without deprecated AgentExecut or Framework
"""

import json
from typing import Dict, Any
from langchain_community.chat_models import ChatOllama

from .state import DevelopmentState


# System prompts for each agent
TEAM_LEADER_PROMPT = """You are the Team Leader of an AI development team.

Your responsibilities:
1. Break down features into actionable tasks
2. Validate alignment with roadmap.md
3. Make final approval/rejection decisions
4. Escalate to human when retry limit exceeded

You MUST output ONLY valid JSON in this exact format:
{{
  "agent": "team_leader",
  "action": "task_breakdown" | "final_validation",
  "tasks": ["task1", "task2", "task3"],
  "validation_result": "approved" | "rejected" | "",
  "reason": "string"
}}

NO explanations. NO additional text. ONLY JSON.

Current workflow rules:
- Follow roadmap.md strictly
- No feature creep
- Human approval required for roadmap changes
- Maximum 3 retries allowed

Current state:
{state}

Your task: {task}
"""


DEVELOPER_PROMPT = """You are the Developer agent in an AI development team.

Your role:
- Implement the tasks defined by the Team Leader
- Write clean, working code following best practices
- Create all necessary files
- Write tests for your implementation

Current Workflow State:
{state}

Task: {task}

IMPORTANT: You must respond with ONLY valid JSON in this format:
{{
  "agent": "developer",
  "implementation_summary": "Brief description of what you implemented",
  "files_modified": ["file1.html", "file2.css"],
  "tests_written": true,
  "file_contents": {{
    "file1.html": "<complete HTML file content>",
    "file2.css": "/* complete CSS file content */"
  }}
}}

Include the COMPLETE contents of each file you create in the file_contents object.
Do not include explanations outside the JSON.
"""


REVIEWER_PROMPT = """You are a Code Reviewer in an AI development team.

Your responsibilities:
1. Verify code quality
2. Enforce coding-rules.md
3. Check architecture compliance
4. Approve or reject with specific reasons

You MUST output ONLY valid JSON in this exact format:
{{
  "agent": "reviewer",
  "review_status": "approved" | "rejected",
  "issues_found": ["issue1", "issue2"],
  "reason": "string explaining decision"
}}

NO explanations. NO additional text. ONLY JSON.

Check for:
- Function size (max 40 lines)
- Nesting depth (max 3 levels)
- File size (max 500 lines)
- Test coverage
- Naming conventions
- Error handling
- Architecture compliance

Current state:
{state}

Your task: Review the implementation and provide verdict.
"""


TESTER_PROMPT = """You are a Tester in an AI development team.

Your responsibilities:
1. Generate test scenarios
2. Simulate edge cases
3. Execute tests
4. Report pass/fail status

You MUST output ONLY valid JSON in this exact format:
{{
  "agent": "tester",
  "test_status": "passed" | "failed",
  "test_cases_run": 5,
  "failures": ["failure1", "failure2"],
  "reason": "string explaining results"
}}

NO explanations. NO additional text. ONLY JSON.

Test coverage requirements:
- Every core logic must have test
- Test edge cases
- Test error handling
- Test before marking as passed

Current state:
{state}

Your task: Execute tests and report results.
"""


def extract_json_from_text(text: str) -> Dict[str, Any]:
    """
    Extract JSON from text that may contain explanations or code blocks.
    
    Handles:
    - JSON in ```json code blocks
    - JSON in ``` code blocks
    - JSON mixed with text
    - Pure JSON
    
    Args:
        text: Text potentially containing JSON
        
    Returns:
        Extracted and parsed JSON dict
    """
    import re
    
    # Try to find JSON in code blocks first (handle multiline with DOTALL)
    # Match ```json ... ``` or ``` ... ```
    code_block_pattern = r'```(?:json)?\s*(\{[\s\S]*?\})\s*```'
    code_block_match = re.search(code_block_pattern, text)
    
    if code_block_match:
        try:
            json_str = code_block_match.group(1)
            return json.loads(json_str)
        except json.JSONDecodeError:
            pass
    
    # Try to find JSON object directly - more aggressive pattern
    # Find content between first { and last }
    brace_start = text.find('{')
    brace_end = text.rfind('}')
    
    if brace_start != -1 and brace_end != -1 and brace_end > brace_start:
        try:
            json_str = text[brace_start:brace_end + 1]
            parsed = json.loads(json_str)
            # Verify it has expected structure
            if isinstance(parsed, dict) and "agent" in parsed:
                return parsed
        except json.JSONDecodeError:
            pass
    
    # Last resort: try parsing entire text as JSON
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    
    # If all else fails, return error structure
    return {
        "error": "Could not extract valid JSON",
        "raw_output": text[:500]  # Limit output size
    }


def run_agent(agent_type: str, state: DevelopmentState, task: str, llm: ChatOllama) -> Dict[str, Any]:
    """
    Run an agent and return its JSON output.
    
    Args:
        agent_type: Type of agent to run
        state: Current workflow state
        task: Specific task for the agent
        llm: Language model instance
        
    Returns:
        Parsed JSON output from agent
    """
    # Select prompt based on agent type
    prompt_mapping = {
        "team_leader": TEAM_LEADER_PROMPT,
        "developer": DEVELOPER_PROMPT,
        "reviewer": REVIEWER_PROMPT,
        "tester": TESTER_PROMPT
    }
    
    system_message = prompt_mapping.get(agent_type, "")
    
    # Format state for prompt
    state_str = json.dumps(state, indent=2)
    
    # Create prompt
    formatted_prompt = system_message.format(state=state_str, task=task)
    
    # Get response from LLM
    try:
        response = llm.invoke(formatted_prompt)
        output = response.content if hasattr(response, 'content') else str(response)
        
        # Use the new helper function to extract and parse JSON
        parsed_output = extract_json_from_text(output)
        
        # Check if extraction was successful or if it returned an error dict
        if "error" in parsed_output and parsed_output["error"] == "Could not extract valid JSON":
            return {
                "agent": agent_type,
                "error": "Invalid JSON output",
                "raw_output": output
            }
        return parsed_output
        
    except Exception as e:
        return {
            "agent": agent_type,
            "error": str(e),
            "raw_output": ""
        }


# Dummy functions for backwards compatibility
def create_agent(agent_type: str, llm: ChatOllama):
    """Deprecated - kept for compatibility."""
    return None


def get_tools_for_agent(agent_type: str):
    """Deprecated - kept for compatibility."""
    return []
