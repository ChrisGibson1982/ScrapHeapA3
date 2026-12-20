# Implementation Plan: Underside Rust

**Branch**: `001-underside-rust` | **Date**: 2026-12-20 | **Spec**: [spec.md](./spec.md)

## Summary
Inspect, clean back, treat, patch, seal and wax-protect the driver's side arch/sill rust on the 2006 Audi A3, then protect the rest of the underside and keep a yearly maintenance routine. Welding is a contingency, not part of the base plan.

## Technical Context
**Work type**: Manual vehicle repair, DIY (no software build)
**Tools**: axle stands, jack, angle grinder or drill with wire cup brush and flap discs, rivet gun or self-tapping screws, caulking gun, cavity wax spray kit with flexible lance, paint brushes, PPE (eye protection, respirator, gloves)
**Materials**: rust converter (e.g. Bilt Hamber Hydrate 80 or Vactan), zinc-rich or epoxy primer, sheet steel or repair panel, panel adhesive (e.g. Sikaflex 252 or 3M panel bond), seam sealer, topcoat, cavity wax (e.g. Dinitrol ML, Bilt Hamber Dynax S50, Waxoyl), wax underbody coating (e.g. Dinitrol 4941 or Dynax UB)
**Constraints**: dry weather for repair; MOT corrosion rules; UK road salt and mud
**Scale**: one known hole, plus an unknown amount of surrounding and underside corrosion

## Constitution Check
- MOT-first: patch is mechanically fixed and sealed; inspection flags structural areas.
- Right materials: wax-based protection, no foam, no filler as structure.
- Cut back to sound metal: first repair step.
- Documentation: photo and maintenance logs.
- Weather-aware: repair tasks gated on a dry window.

## Project Structure
```
.specify/memory/constitution.md
specs/001-underside-rust/
  spec.md
  plan.md
  tasks.md
logs/                 # inspection and maintenance logs, created as work happens
photos/               # before/during/after photos
```

## Phases
1. **Preparation**: gather tools and materials, pick a dry window, set up on axle stands.
2. **Inspection**: assess whole underside, record findings, decide whether welding is needed sooner.
3. **Repair (US1)**: clean back, treat, patch, seal, paint.
4. **Protection (US3)**: cavity wax and underbody coating.
5. **Maintenance (US4)**: annual routine and log.

## Risks
- Rust is more extensive than the visible hole: mitigated by early full inspection.
- Tester rejects the patch: mitigated by keeping records and having a welding quote ready.
- Wet winter delays repair: mitigated by doing inspection and prep first.
