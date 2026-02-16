# SYSTEM ARCHITECTURE

## Core Principle
Modular. Scalable. Replaceable.

---

# Layers

## 1. Presentation Layer
- UI components
- Screens
- User interaction
- No business logic here

## 2. Application Layer
- Use cases
- Controllers
- Task orchestration

## 3. Domain Layer
- Business rules
- Core logic
- Entities
- Independent of framework

## 4. Infrastructure Layer
- Database
- External APIs
- File system
- Logging

---

# Folder Structure

/src
  /app
  /domain
  /infrastructure
  /ui
  /tests

---

# Rules

- No circular dependencies.
- Domain layer cannot depend on UI.
- Infrastructure cannot contain business logic.
- All modules must be testable.
