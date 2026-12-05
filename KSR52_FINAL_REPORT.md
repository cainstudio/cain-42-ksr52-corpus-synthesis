# KSR-52 — corpus-trained synthesis library transfer (confirmed)

**Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

## Result
A shared motif vocabulary generates a corpus of 30 solved boolean targets. The
chain extracts 8 reusable macros and composes them on **new held-out targets**.
The fixed control searches the base DSL at the same depth and the same per-target
evaluations (400 candidates).

| Metric | Value |
|---|---:|
| Chain | **0.784375** |
| Fixed | 0.646875 |
| Difference | **+0.1375** |
| 95% CI | [0.1080, 0.1670] |
| MDE80 | **0.0416** |
| p | 7.78e-09 |
| Seeds won | **20/20** |
| Verdict | **CONFIRMED** |

## Gates
| Gate | Status |
|---|---|
| G0 corpus-trained library | PASS |
| G1 equal depth and evaluations | PASS |
| G2 transfer beats fixed | PASS |
| G3 generalization to new targets | PASS (20/20 seeds) |
| G4 independent reproduction | BLOCKED (0) |

## What this establishes
This is the open-ended synthesis condition: a library learned from solved targets
transfers to new targets and beats uniform search at equal depth and equal
compute. The chain does not merely re-tune a declared operator; it learns reusable
sub-programs and composes them.

## What it does not establish
Constructed boolean DSL; shared motif distribution between corpus and held-out
targets; no external reproduction; not AGI, not established RSI, not Level E.
