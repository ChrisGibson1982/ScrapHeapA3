# Feature Specification: Tools Needed

**Feature Branch**: `004-tools-needed`
**Created**: 2026-12-20
**Status**: Draft
**Vehicle**: 2006 Audi A3 Sportback (5-door) 2.0 TFSI (BWA), 6-speed DSG, RHD, believed 8P (8PA), UK road car

## Summary

A master list of the tools, PPE and materials needed for the A3 work (features 001 to 003), showing what the owner already has (**Acquired**) and what is still to get (**Needed**). The list is in [tools.md](./tools.md). It is tagged by when each item is needed, so wet-weather inspection and exhaust diagnosis tools come first and dry-weather repair tools come before the repair window opens.

The owner is on a tight budget for this project, cannot weld, and wants to avoid buying tools he already owns.

## User Scenarios & Testing

### User Story 1 - See what is owned and what is missing (Priority: P1)

As the owner, I want one list showing which tools I already have, so I do not buy duplicates and can see what is left to get.

**Why this priority**: It is the whole point of the feature, and it prevents wasted money.

**Independent Test**: `tools.md` exists, every item has a status, and every Acquired item is one the owner has said he owns.

**Acceptance Scenarios**:
1. **Given** the owner has told us he owns a tool, **When** it is on the list, **Then** its status is Acquired.
2. **Given** a tool is not known to be owned, **When** it is on the list, **Then** its status is Needed.

---

### User Story 2 - Buy in the right order (Priority: P2)

As the owner, I want each item tagged by when it is needed, so I buy inspection and diagnosis tools first and repair tools before the dry weather arrives.

**Independent Test**: Every item is tagged Now, Dry or Later, and the Now items cover everything needed for features 002 and 003 in wet weather.

**Acceptance Scenarios**:
1. **Given** it is wet, **When** the owner works through the Now items, **Then** he can inspect the underside and diagnose the exhaust blow.
2. **Given** the dry weather arrives, **When** the Dry items are in hand, **Then** the rust repair in feature 001 can start without waiting for a missing tool.

---

### User Story 3 - Keep the list current (Priority: P3)

As the owner, I want to mark items Acquired as I buy them and add new ones as the project grows.

**Independent Test**: A new tool added by any feature appears in `tools.md` with a status, and an item bought shows Acquired with a date.

---

### Edge Cases
- The owner already has a tool that is marked Needed: change it to Acquired.
- A part depends on a diagnosis (exhaust gaskets, flexi, repair panel): buy it only after the diagnosis task is done, so it is the right size and fit.
- A cheaper alternative removes the need for an expensive tool (an aerosol cavity wax kit instead of an air compressor): note it on the list.
- PPE is never skipped to save money.

## Requirements

### Functional Requirements
- **FR-001**: Every tool, PPE item and material used by features 001, 002 and 003 MUST appear in `tools.md` with an ID, status, when, features and notes.
- **FR-002**: An item MUST be marked Acquired only if the owner has said he owns it.
- **FR-003**: Purchases MUST be recorded by changing the status to Acquired, with the date where known.
- **FR-004**: Parts that depend on a diagnosis MUST be bought after the diagnosis task is done.
- **FR-005**: PPE items MUST be in hand before grinding, spraying or any hot work.
- **FR-006**: The list SHOULD use proper trade names (for example "locking pliers" and "axle stands"), with informal names kept to notes.
- **FR-007**: Tools added by other features MUST be added to `tools.md`.

### Key Entities
- **Tool item**: ID, name, status (Acquired or Needed), when (Now, Dry or Later), features it supports, notes.
- **Material item**: a consumable or part, tracked the same way.

## Success Criteria
- **SC-001**: The owner can see in one place what he has and what is missing.
- **SC-002**: No job starts without its PPE and tools.
- **SC-003**: No tool is bought twice.
- **SC-004**: The dry-weather repair window is not delayed by a missing tool.

## Assumptions and Auto-Answered Questions (for owner review)

| # | Question | Assumed answer |
|---|----------|----------------|
| 1 | Which tools count as Acquired? | Only those the owner has already told us he owns. Everything else is Needed, even if he might own it. |
| 2 | Are the gloves work gloves or nitrile? | Assumed work gloves. Disposable nitrile gloves are listed separately as Needed. |
| 3 | Is the wire brush a hand brush? | Assumed yes. A drill or grinder wire cup brush is listed separately. |
| 4 | Metric or imperial? | Metric, since the A3 is a German car. The owner has both socket types. Exact socket, spanner and Torx sizes are to be confirmed on the car, not guessed. |
| 5 | Cordless or mains tools? | Cordless on the existing Makita 18V battery platform (bare tools, no new batteries) where that makes sense, such as the angle grinder. Mains is fine if cheaper. |
| 6 | Budget? | Low. Choose the cheapest adequate option, but do not skimp on PPE. |
| 7 | Is an air compressor needed? | Not essential. An aerosol cavity wax kit with a flexible probe works without one. |
| 8 | Are materials included? | Yes, in a short section so there is one shopping list. Product examples stay in the plan for feature 001. |
| 9 | Is a ratchet owned? | Yes, confirmed by the owner: a 3/4 drive ratchet, plus a 1/2 drive torque wrench. Both are Acquired. Socket drive sizes are still to be checked. |
