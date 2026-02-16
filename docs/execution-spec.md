# EXECUTION SPECIFICATION

## Agent Hierarchy

### 1. Team Leader
**Role**: Orchestrator and validator
**Responsibilities**:
- Break features into actionable tasks
- Validate alignment with roadmap.md
- Make final approval/rejection decisions
- Escalate to human when retry limit exceeded

**Input**: Feature request (string)
**Output**: JSON with task breakdown

### 2. Developer
**Role**: Implementation executor
**Responsibilities**:
- Implement tasks following architecture.md
- Follow coding-rules.md strictly
- Write clean, tested code
- No deviation from documented rules

**Input**: Task specification (JSON)
**Output**: JSON with implementation summary

### 3. Reviewer
**Role**: Quality gatekeeper
**Responsibilities**:
- Verify code quality
- Enforce coding-rules.md
- Check architecture compliance
- Approve or reject with specific reasons

**Input**: Implementation summary (JSON)
**Output**: JSON with review_status ("approved" | "rejected")

### 4. Tester
**Role**: Validation specialist
**Responsibilities**:
- Generate test scenarios
- Simulate edge cases
- Execute tests
- Report pass/fail status

**Input**: Approved implementation (JSON)
**Output**: JSON with test_status ("passed" | "failed")

---

## Workflow Order

```
START
  ↓
Team Leader (break down feature)
  ↓
Developer (implement)
  ↓
Reviewer (check quality)
  ↓
├─ IF rejected → Developer (retry)
│
├─ IF approved → Tester (validate)
   ↓
   ├─ IF failed → Developer (fix)
   │
   └─ IF passed → Team Leader (final validation)
      ↓
      END
```

---

## Retry Limits

**Maximum retries per feature**: 3

**Retry triggers**:
- Reviewer rejects implementation
- Tester reports failures

**Retry counter**: Increments on every Developer → Reviewer cycle

**Escalation rule**:
```
IF retries > 3:
  THEN escalate_to_human()
  AND halt_workflow()
```

---

## Human Approval Points

**Required human approval for**:
1. Modifying roadmap.md
2. Modifying architecture.md
3. Modifying coding-rules.md
4. Changing tech stack
5. Adding new dependencies
6. Retry limit exceeded (automatic escalation)

**No human approval needed for**:
1. Implementing features within documented scope
2. Writing tests
3. Refactoring compliant with rules
4. Bug fixes within coding rules

---

## Definition of Done

A feature is **COMPLETE** only when ALL conditions are met:

✅ `review_status == "approved"`
✅ `test_status == "passed"`
✅ `retries <= 3`
✅ All architecture.md rules respected
✅ All coding-rules.md rules respected
✅ Team Leader final validation passed

**If ANY condition fails**:
- Feature is NOT complete
- Workflow continues or escalates

---

## JSON Output Format

All agents MUST output in this strict format:

### Team Leader Output
```json
{
  "agent": "team_leader",
  "action": "task_breakdown" | "final_validation",
  "tasks": ["task1", "task2", "task3"],
  "validation_result": "approved" | "rejected" | "",
  "reason": "string"
}
```

### Developer Output
```json
{
  "agent": "developer",
  "implementation_summary": "string",
  "files_modified": ["file1", "file2"],
  "tests_written": true | false
}
```

### Reviewer Output
```json
{
  "agent": "reviewer",
  "review_status": "approved" | "rejected",
  "issues_found": ["issue1", "issue2"],
  "reason": "string"
}
```

### Tester Output
```json
{
  "agent": "tester",
  "test_status": "passed" | "failed",
  "test_cases_run": 5,
  "failures": ["failure1", "failure2"],
  "reason": "string"
}
```

---

## State Management Rules

**State is immutable within nodes**
- Each node receives current state
- Each node returns updated state
- No side effects outside state

**State transitions are atomic**
- State updates happen between nodes
- No partial state updates
- Rollback on error

**State is the single source of truth**
- No hidden variables
- No agent-local memory
- Everything tracked in state object
