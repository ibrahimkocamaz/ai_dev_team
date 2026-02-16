"""
LangGraph State Model
Defines the structured state object that flows through the agent workflow.
"""

from typing import TypedDict, List, Literal
from typing_extensions import Annotated
import operator


class DevelopmentState(TypedDict):
    """
    Immutable state object for the development workflow.
    All agents read from and write to this state.
    """
    
    # Feature definition
    feature: str
    
    # Task breakdown from Team Leader
    tasks: Annotated[List[str], operator.add]
    
    # Implementation details from Developer
    implementation_summary: str
    files_modified: Annotated[List[str], operator.add]
    tests_written: bool
    
    # Review results from Reviewer
    review_status: Literal["approved", "rejected", ""]
    review_issues: Annotated[List[str], operator.add]
    review_reason: str
    
    # Test results from Tester
    test_status: Literal["passed", "failed", ""]
    test_cases_run: int
    test_failures: Annotated[List[str], operator.add]
    test_reason: str
    
    # Workflow control
    retries: int
    current_agent: str
    workflow_complete: bool
    escalate_to_human: bool


def create_initial_state(feature: str) -> DevelopmentState:
    """
    Create initial state for a new feature request.
    
    Args:
        feature: Feature description from human user
        
    Returns:
        Initial state object with defaults
    """
    return DevelopmentState(
        feature=feature,
        tasks=[],
        implementation_summary="",
        files_modified=[],
        tests_written=False,
        review_status="",
        review_issues=[],
        review_reason="",
        test_status="",
        test_cases_run=0,
        test_failures=[],
        test_reason="",
        retries=0,
        current_agent="team_leader",
        workflow_complete=False,
        escalate_to_human=False
    )


def check_retry_limit(state: DevelopmentState) -> bool:
    """
    Check if retry limit has been exceeded.
    
    Args:
        state: Current workflow state
        
    Returns:
        True if retry limit exceeded, False otherwise
    """
    MAX_RETRIES = 3
    return state["retries"] > MAX_RETRIES


def increment_retry(state: DevelopmentState) -> DevelopmentState:
    """
    Increment retry counter.
    
    Args:
        state: Current workflow state
        
    Returns:
        Updated state with incremented retry count
    """
    new_state = state.copy()
    new_state["retries"] = state["retries"] + 1
    return new_state


def reset_implementation_fields(state: DevelopmentState) -> DevelopmentState:
    """
    Reset implementation-related fields for retry.
    
    Args:
        state: Current workflow state
        
    Returns:
        State with reset implementation fields
    """
    new_state = state.copy()
    new_state["implementation_summary"] = ""
    new_state["files_modified"] = []
    new_state["tests_written"] = False
    new_state["review_status"] = ""
    new_state["review_issues"] = []
    new_state["review_reason"] = ""
    new_state["test_status"] = ""
    new_state["test_cases_run"] = 0
    new_state["test_failures"] = []
    new_state["test_reason"] = ""
    return new_state
