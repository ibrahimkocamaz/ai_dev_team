# CODING RULES

## General

- Clean code only.
- No commented-out dead code.
- Functions must be small and focused.
- Single responsibility principle.

---

## Naming

- Variables: camelCase
- Components: PascalCase
- Constants: UPPER_SNAKE_CASE
- Files: kebab-case

---

## Functions

- Max 40 lines.
- Max 3 nested levels.
- Clear input/output.

---

## Error Handling

- Never ignore errors.
- Always return meaningful messages.
- Log critical failures.

---

## Testing

- Every core logic must have test.
- No production code without test.
- Test before refactor.

---

## Forbidden

- Hardcoded secrets
- Global state abuse
- Massive files (>500 lines)
