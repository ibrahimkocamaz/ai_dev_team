# AI Developer Team Setup (Antigravity Only)

## 🎯 Purpose

AI will assist. Human (You) remains the decision maker.

System goals: - Disciplined - Roadmap-driven - Controlled -
Human-in-the-loop

------------------------------------------------------------------------

# 1️⃣ System Architecture

Human (CTO) ↓ Team Leader AI ↓ Architect / Backend / Frontend / Tester ↓
Review ↓ Human Approval

AI produces.\
You approve.

------------------------------------------------------------------------

# 2️⃣ Project Structure

/project-root /docs roadmap.md architecture.md coding-rules.md /src
/supabase /tests

## roadmap.md

-   Feature list
-   Priority order
-   Out-of-scope items

## architecture.md

-   Folder structure
-   State management decision
-   API pattern
-   Naming conventions

## coding-rules.md

-   File naming format
-   Max file size
-   Component structure
-   Error handling standard

These three documents must be provided as context to every agent call.

------------------------------------------------------------------------

# 3️⃣ Agent Roles

## 🧭 Team Leader Agent

Responsibilities: - Reads roadmap - Breaks feature into atomic tasks -
Analyzes agent outputs - Decides next agent

Must NOT: - Write code - Modify files

Mandatory JSON output format:

{ "current_feature": "","task": "","next_agent": "","approved": false,
"revision_count": 0, "reason": "" }

------------------------------------------------------------------------

## 🏗 Architect Agent

Responsibilities: - DB schema - API contract - Folder structure - State
design

Restrictions: - No UI - No business logic - Structure only

------------------------------------------------------------------------

## 🔧 Backend Agent

Responsibilities: - Supabase migrations - Edge functions - Validation -
API logic

Restrictions: - Cannot modify architecture - Must follow architecture.md
strictly

------------------------------------------------------------------------

## 🎨 Frontend Agent

Responsibilities: - React Native screens - Hooks - API integration -
Component structure

Restrictions: - No backend logic - No DB changes

------------------------------------------------------------------------

## 🧪 Tester Agent

Responsibilities: - Logic error analysis - Edge case validation - Code
standard enforcement

Must NOT: - Write code - Modify files

------------------------------------------------------------------------

# 4️⃣ Feature Development Loop

1.  Human defines feature.
2.  Team Leader checks roadmap and breaks task.
3.  Relevant agent executes.
4.  Tester reviews.
5.  Team Leader decides:
    -   Fail → Send back for revision
    -   Pass → Move forward
6.  Human reviews and approves.

------------------------------------------------------------------------

# 5️⃣ Discipline Rules

## 1. JSON Only

Agents must NOT output free text.

## 2. File Restrictions

Each task must define:

{ "allowed_files": \[\] }

Agent cannot modify files outside this list.

## 3. Max Revision = 2

No infinite loops.

## 4. Roadmap Enforcement

Team Leader must read: - roadmap.md - architecture.md - coding-rules.md

on every iteration.

------------------------------------------------------------------------

# 6️⃣ Human Control Points

You: - Start sprints - Approve architecture changes - Merge final code -
Decide refactors

AI must NOT: - Change folder structure - Change state management -
Expand scope

------------------------------------------------------------------------

# 7️⃣ Weekly Workflow

Daily: - Small features - AI generates - You review

Weekly: - Run refactor analysis - Run duplication check - Run test
coverage review

------------------------------------------------------------------------

# 8️⃣ Core Principle

AI = Mid-level developer\
You = Senior / CTO

Control always remains with you.
