"""
Tool Definitions for AI Agents
Minimal, focused tool system for code operations.
"""

import os
from typing import List, Dict, Any
from langchain.tools import tool


@tool
def read_file(file_path: str) -> str:
    """
    Read contents of a file.
    
    Args:
        file_path: Absolute path to file
        
    Returns:
        File contents as string
        
    Raises:
        FileNotFoundError: If file does not exist
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return f"ERROR: File not found: {file_path}"
    except Exception as e:
        return f"ERROR: {str(e)}"


@tool
def write_file(file_path: str, content: str) -> str:
    """
    Write content to a file.
    Creates parent directories if needed.
    
    Args:
        file_path: Absolute path to file
        content: Content to write
        
    Returns:
        Success message or error
    """
    try:
        # Create parent directories if they don't exist
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return f"SUCCESS: File written to {file_path}"
    except Exception as e:
        return f"ERROR: {str(e)}"


@tool
def search_code(directory: str, pattern: str) -> str:
    """
    Search for pattern in code files.
    Simple grep-like functionality.
    
    Args:
        directory: Directory to search in
        pattern: String pattern to search for
        
    Returns:
        List of files containing pattern
    """
    matches = []
    
    try:
        for root, dirs, files in os.walk(directory):
            # Skip hidden directories and common exclusions
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['node_modules', '__pycache__', 'venv']]
            
            for file in files:
                # Only search code files
                if file.endswith(('.py', '.js', '.ts', '.tsx', '.jsx', '.md')):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            if pattern in content:
                                matches.append(file_path)
                    except:
                        continue
        
        if matches:
            return "\n".join(matches)
        else:
            return f"No files found containing: {pattern}"
            
    except Exception as e:
        return f"ERROR: {str(e)}"


# Tool collections for each agent type
DEVELOPER_TOOLS = [read_file, write_file, search_code]
REVIEWER_TOOLS = [read_file]
TESTER_TOOLS = [read_file]
TEAM_LEADER_TOOLS = [read_file, search_code]


def get_tools_for_agent(agent_type: str) -> List:
    """
    Get appropriate tools for agent type.
    
    Args:
        agent_type: Type of agent (team_leader, developer, reviewer, tester)
        
    Returns:
        List of tools for that agent
    """
    tool_mapping = {
        "team_leader": TEAM_LEADER_TOOLS,
        "developer": DEVELOPER_TOOLS,
        "reviewer": REVIEWER_TOOLS,
        "tester": TESTER_TOOLS
    }
    
    return tool_mapping.get(agent_type, [])
