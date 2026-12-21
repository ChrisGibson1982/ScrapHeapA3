# Implementation Plan: Tools Needed

**Branch**: `004-tools-needed` | **Date**: 2026-12-20 | **Spec**: [spec.md](./spec.md)

## Summary
Keep one master list of tools, PPE and materials for the A3 work, with owned items marked Acquired and the rest Needed, tagged by when they are needed. Buy in three waves: Now (wet-weather inspection and exhaust diagnosis), Dry (before the rust repair) and Later (optional).

## Technical Context
**Work type**: Planning and tracking (markdown list, no software build)
**Storage**: `specs/004-tools-needed/tools.md`
**Inputs**: the tool and material lists in features 001 to 003, plus what the owner has said he owns
**Constraints**: low budget; wet weather now; PPE not to be skimped

## Constitution Check
- Cheap, durable, honest: buy the cheapest adequate tool, and note cheaper alternatives.
- Safety: PPE is in hand before grinding, spraying or hot work.
- Right materials: the list follows the wax-based protection and no-foam rules.
- Document everything: purchases are recorded as Acquired with a date.

## Structure
```
specs/004-tools-needed/
  spec.md
  plan.md
  tasks.md
  tools.md      # the master list
```

## Phases
1. **Review**: the owner checks the list and marks anything else he already owns.
2. **Buy Now items**: inspection and exhaust diagnosis tools.
3. **Buy Dry items**: PPE, rust preparation and repair tools, and wax kit, before the dry window.
4. **Keep current**: update statuses as things are bought, add new tools from later features, and restock consumables each year.

## Risks
- Buying the wrong size or part: mitigated by buying diagnosis-dependent parts after the diagnosis and confirming sizes on the car.
- Buying a tool already owned: mitigated by reviewing the list first.
- Skimping on PPE: mitigated by the PPE gate in the tasks.
