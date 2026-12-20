# Implementation Plan: Monthly Underside Check

**Branch**: `003-monthly-underside-check` | **Date**: 2026-12-20 | **Spec**: [spec.md](./spec.md)

## Summary
A monthly routine and log template that records the condition of every underside area, with photos, comparison against last month, and clear rules for when to repair or escalate. Starts with a baseline in December 2026.

## Technical Context
**Work type**: Inspection and record keeping (markdown logs and photos)
**Tools**: axle stands, jack, torch, phone camera, screwdriver for the soft-metal test, gloves and eye protection
**Storage**: `logs/underside-checks/YYYY-MM.md` and `photos/`
**Constraints**: wet weather in winter; safe support under the car

## Constitution Check
- Document everything: photos and dated logs every month.
- Cut back to sound metal: checks decide when an area needs it.
- Safety: axle stands on level ground, never just a jack.
- Weather-aware: checks happen in all weather, repairs wait for dry.
- Cheap, durable, honest: early detection avoids paid welding.

## Project Structure
```
specs/003-monthly-underside-check/
  spec.md
  plan.md
  tasks.md
logs/underside-checks/
  TEMPLATE.md
  YYYY-MM.md
photos/
```

## Phases
1. **Setup**: create the template and photo naming convention.
2. **Baseline**: first full check, December 2026.
3. **Routine**: monthly check, comparison and task raising.
4. **Review**: yearly summary of trends and MOT readiness.

## Risks
- Checks get skipped: mitigated by a recurring reminder.
- Photos are poor or inconsistent: mitigated by a fixed area list and angle names.
- Rust spreads between checks: mitigated by escalation rules and quick task raising.
