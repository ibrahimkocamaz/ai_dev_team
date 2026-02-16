"""
LangGraph Workflow State Machine
Defines the workflow graph with conditional routing and retry logic.
"""

import json
from typing import Literal
from langgraph.graph import StateGraph, END
from langchain_community.chat_models import ChatOllama

from .state import (
    DevelopmentState,
    check_retry_limit,
    increment_retry,
    reset_implementation_fields
)
from .agents import run_agent


def team_leader_node(state: DevelopmentState) -> DevelopmentState:
    """
    Team Leader node: Break down feature into tasks.
    """
    llm = ChatOllama(model="deepseek-coder:6.7b", temperature=0)
    
    # Determine if this is initial breakdown or final validation
    if state["test_status"] == "passed":
        task = "Perform final validation of completed feature."
        action = "final_validation"
    else:
        task = "Break down the feature into actionable tasks."
        action = "task_breakdown"
    
    result = run_agent("team_leader", state, task, llm)
    
    # DEBUG: Print what Team Leader returned
    print(f"\n🔍 DEBUG - Team Leader returned:")
    print(f"   Action: {action}")
    print(f"   Result: {result}")
    print()
    
    # Return only updated fields
    updates = {}
    
    if action == "task_breakdown":
        updates["tasks"] = result.get("tasks", [])
        print(f"✅ Tasks extracted: {updates['tasks']}")
    elif action == "final_validation":
        if result.get("validation_result") == "approved":
            updates["workflow_complete"] = True
            print(f"✅ Workflow approved!")
    
    return updates


def developer_node(state: DevelopmentState) -> DevelopmentState:
    """
    Developer node: Implement tasks.
    """
    llm = ChatOllama(model="deepseek-coder:6.7b", temperature=0)
    
    # Build task description
    if state["review_status"] == "rejected":
        task = f"Fix the following issues: {', '.join(state['review_issues'])}"
    elif state["test_status"] == "failed":
        task = f"Fix the following test failures: {', '.join(state['test_failures'])}"
    else:
        task = f"Implement the following tasks: {', '.join(state['tasks'])}"
    
    result = run_agent("developer", state, task, llm)
    
    # DEBUG: Print what Developer returned
    print(f"\n🔍 DEBUG - Developer returned:")
    print(f"   Result: {result}")
    print()
    
    # Write files to output folder if file_contents is present
    import os
    if "file_contents" in result and isinstance(result["file_contents"], dict):
        output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output")
        os.makedirs(output_dir, exist_ok=True)
        
        for filename, content in result["file_contents"].items():
            filepath = os.path.join(output_dir, filename)
            try:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"✅ Created file: {filepath}")
            except Exception as e:
                print(f"❌ Failed to create {filename}: {e}")
    
    # Return only updated fields
    return {
        "implementation_summary": result.get("implementation_summary", ""),
        "files_modified": result.get("files_modified", []),
        "tests_written": result.get("tests_written", False)
    }


def reviewer_node(state: DevelopmentState) -> DevelopmentState:
    """
    Reviewer node: Check code quality.
    """
    llm = ChatOllama(model="deepseek-coder:6.7b", temperature=0)
    
    task = "Review the implementation for quality and compliance."
    result = run_agent("reviewer", state, task, llm)
    
    # Return only updated fields
    return {
        "review_status": result.get("review_status", ""),
        "review_issues": result.get("issues_found", []),
        "review_reason": result.get("reason", "")
    }


def tester_node(state: DevelopmentState) -> DevelopmentState:
    """
    Tester node: Execute tests and validate.
    """
    llm = ChatOllama(model="deepseek-coder:6.7b", temperature=0)
    
    task = "Execute tests and validate the implementation."
    result = run_agent("tester", state, task, llm)
    
    # Return only updated fields
    return {
        "test_status": result.get("test_status", ""),
        "test_cases_run": result.get("test_cases_run", 0),
        "test_failures": result.get("failures", []),
        "test_reason": result.get("reason", "")
    }


def should_retry_development(state: DevelopmentState) -> Literal["developer", "tester", "escalate"]:
    """
    Conditional routing after reviewer.
    """
    if state["review_status"] == "rejected":
        # Check retry limit
        if check_retry_limit(state):
            return "escalate"
        return "developer"
    return "tester"


def should_retry_after_test(state: DevelopmentState) -> Literal["developer", "team_leader", "escalate"]:
    """
    Conditional routing after tester.
    """
    if state["test_status"] == "failed":
        # Check retry limit
        if check_retry_limit(state):
            return "escalate"
        return "developer"
    return "team_leader"


def should_end_workflow(state: DevelopmentState) -> Literal["developer", "end", "escalate"]:
    """
    Conditional routing after team leader.
    - First time: go to developer
    - After test passed: check if workflow complete
    """
    print(f"\n🔍 DEBUG - should_end_workflow:")
    print(f"   workflow_complete: {state.get('workflow_complete', False)}")
    print(f"   implementation_summary: '{state.get('implementation_summary', '')}'")
    print(f"   tasks: {state.get('tasks', [])}")
    
    if state.get("workflow_complete", False):
        print("   Decision: END")
        return "end"
    
    # If we have tasks but no implementation yet, go to developer (first pass)
    if state.get("tasks") and not state.get("implementation_summary"):
        print("   Decision: DEVELOPER (first pass)")
        return "developer"
    
    # Otherwise escalate
    print("   Decision: ESCALATE")
    return "escalate"


def escalation_node(state: DevelopmentState) -> DevelopmentState:
    """
    Escalation node: Mark for human intervention.
    """
    print("\n" + "="*60)
    print("⚠️  ESCALATION TO HUMAN REQUIRED")
    print("="*60)
    print(f"Reason: Retry limit exceeded ({state['retries']} retries)")
    print(f"Last status: {state['current_agent']}")
    print(f"Review: {state.get('review_status', '')} - {state.get('review_reason', '')}")
    print(f"Test: {state.get('test_status', '')} - {state.get('test_reason', '')}")
    print("="*60 + "\n")
    
    return {
        "escalate_to_human": True
    }


def increment_retry_node(state: DevelopmentState) -> DevelopmentState:
    """
    Increment retry counter when looping back to developer.
    """
    return increment_retry(state)


def build_workflow_graph() -> StateGraph:
    """
    Build the LangGraph state machine.
    
    Returns:
        Compiled StateGraph ready for execution
    """
    # Create graph
    workflow = StateGraph(DevelopmentState)
    
    # Add nodes
    workflow.add_node("team_leader", team_leader_node)
    workflow.add_node("developer", developer_node)
    workflow.add_node("reviewer", reviewer_node)
    workflow.add_node("tester", tester_node)
    workflow.add_node("increment_retry", increment_retry_node)
    workflow.add_node("escalation", escalation_node)
    
    # Set entry point
    workflow.set_entry_point("team_leader")
    
    # Add edges
    workflow.add_edge("developer", "reviewer")
    
    # Conditional routing after reviewer
    workflow.add_conditional_edges(
        "reviewer",
        should_retry_development,
        {
            "developer": "increment_retry",
            "tester": "tester",
            "escalate": "escalation"
        }
    )
    
    # Retry loop
    workflow.add_edge("increment_retry", "developer")
    
    # Conditional routing after tester
    workflow.add_conditional_edges(
        "tester",
        should_retry_after_test,
        {
            "developer": "increment_retry",
            "team_leader": "team_leader",
            "escalate": "escalation"
        }
    )
    
    # Conditional routing after team leader (handles both initial and final validation)
    workflow.add_conditional_edges(
        "team_leader",
        should_end_workflow,
        {
            "developer": "developer",
            "end": END,
            "escalate": "escalation"
        }
    )
    
    # Escalation always ends
    workflow.add_edge("escalation", END)
    
    return workflow.compile()


def run_workflow(feature: str) -> DevelopmentState:
    """
    Execute the complete workflow for a feature.
    
    Args:
        feature: Feature description from human
        
    Returns:
        Final state after workflow completion
    """
    from .state import create_initial_state
    
    # Create initial state
    initial_state = create_initial_state(feature)
    
    # Build and run workflow
    graph = build_workflow_graph()
    final_state = graph.invoke(initial_state)
    
    return final_state
