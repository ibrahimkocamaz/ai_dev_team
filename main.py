"""
AI Development Team Orchestrator
Entry point for the automated development workflow.
"""

import json
import sys
from ai.graph import run_workflow
from ai.state import DevelopmentState


def print_banner():
    """Print startup banner."""
    print("\n" + "="*60)
    print("  AI DEVELOPMENT TEAM ORCHESTRATOR")
    print("="*60)
    print("  Agents: Team Leader | Developer | Reviewer | Tester")
    print("  Max Retries: 3")
    print("  Mode: Autonomous with Human Escalation")
    print("="*60 + "\n")


def print_final_report(state: DevelopmentState):
    """
    Print final workflow report.
    
    Args:
        state: Final workflow state
    """
    print("\n" + "="*60)
    print("  WORKFLOW COMPLETE")
    print("="*60)
    
    print(f"\nFeature: {state['feature']}")
    print(f"\nTasks Defined: {len(state['tasks'])}")
    for i, task in enumerate(state['tasks'], 1):
        print(f"  {i}. {task}")
    
    print(f"\nFiles Modified: {len(state['files_modified'])}")
    for file in state['files_modified']:
        print(f"  - {file}")
    
    print(f"\nReview Status: {state['review_status']}")
    print(f"Review Reason: {state['review_reason']}")
    
    print(f"\nTest Status: {state['test_status']}")
    print(f"Test Cases Run: {state['test_cases_run']}")
    print(f"Test Reason: {state['test_reason']}")
    
    print(f"\nRetries Used: {state['retries']}/3")
    print(f"Escalated to Human: {state['escalate_to_human']}")
    print(f"Workflow Complete: {state['workflow_complete']}")
    
    print("\n" + "="*60 + "\n")


def generate_json_output(state: DevelopmentState) -> dict:
    """
    Generate final JSON output as specified.
    
    Args:
        state: Final workflow state
        
    Returns:
        JSON-serializable dictionary
    """
    return {
        "status": "ai_dev_team_initialized",
        "agents": ["Team Leader", "Developer", "Reviewer", "Tester"],
        "workflow_ready": True,
        "retry_limit": 3,
        "feature_complete": state["workflow_complete"],
        "review_status": state["review_status"],
        "test_status": state["test_status"],
        "retries_used": state["retries"],
        "escalated": state["escalate_to_human"]
    }


def main():
    """
    Main entry point.
    """
    print_banner()
    
    # Check if feature provided via command line
    if len(sys.argv) > 1:
        feature = " ".join(sys.argv[1:])
    else:
        # Interactive mode
        print("Enter feature description (or 'test' for initialization test):")
        feature = input("> ").strip()
    
    # Handle test mode
    if feature.lower() == "test":
        print("\n✅ AI Development Team System Initialized\n")
        test_output = {
            "status": "ai_dev_team_initialized",
            "agents": ["Team Leader", "Developer", "Reviewer", "Tester"],
            "workflow_ready": True,
            "retry_limit": 3
        }
        print(json.dumps(test_output, indent=2))
        return
    
    # Run workflow
    print(f"\n🚀 Starting workflow for feature: {feature}\n")
    
    try:
        final_state = run_workflow(feature)
        
        # Print detailed report
        print_final_report(final_state)
        
        # Generate and print JSON output
        output = generate_json_output(final_state)
        print("Final JSON Output:")
        print(json.dumps(output, indent=2))
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
