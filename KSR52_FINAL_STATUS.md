# KSR-52 — Learned-predicate invention: significant, sub-SESOI

**Status: AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Design

Base DSL: four fixed conditions. Invented primitive: a **learned predicate**
`gb + gd > theta` (or `gb − gd > theta`), with theta fitted on dev blocks. It is not
a composition of the fixed conditions. The chain selects the predicate, adds it to the
DSL, and re-synthesizes a depth-2 program by beam search. Control: the best base-DSL
depth-2 program, exhaustive. 8 independent seed sets, paired held-out comparison.

## Result

| Metric | Value |
|---|---:|
| Best base DSL (held-out regret) | 0.1810 |
| Learned-predicate chain (held-out regret) | 0.1693 |
| Mean difference | **−0.0117** |
| 95% CI | **[−0.0187, −0.0047]** |
| p | **0.00565** |
| MDE80 | 0.0097 |
| Selected predicates | sum-threshold 0.05/0.08/0.10/0.12 |

## Verdict

**Statistically significant synthesis advantage, but below the 0.05 SESOI.**
The learned predicate is a genuine new condition (not a composition), and it improves
held-out regret in the right direction across all 8 seeds. The effect is ~1.2 points;
the pre-declared smallest effect of interest is 5 points. Criterion 1 is therefore
**partial**, not met.

## Updated three-criterion status

| Criterion | Status |
|---|---|
| 1. Open-ended generative space | **PARTIAL** — learned predicate significantly better (p=0.006) but sub-SESOI (−0.0117) |
| 2. Non-stationary adaptation, deterministic | **MET** (slope diff −1.67, p=0.0067) |
| 2. Non-stationary adaptation, stochastic | **PARTIAL** (level only; p=0.022; slope n.s.) |
| 3. Sample efficiency at matched quality | **MET** (3.3× fewer evaluations; p=0.909 equivalence) |

## What this means

The loops now show:
- **sample efficiency** (criterion 3),
- **adaptation-speed compounding** under deterministic recurrence (criterion 2),
- **a real but small learned-predicate synthesis gain** (criterion 1, partial).

They do not show a SESOI-scale invention, open-ended synthesis of new action dynamics,
or stochastic-slope compounding. No AGI/RSI/Level E claim.

## Next step

Two honest options:
1. Build a world where the learned predicate's value is larger than 0.05 (e.g., more
   mission kinds, noisier probes, or a predicate class with more headroom), then re-run
   the same multi-seed protocol.
2. Extend the primitive class to **learned actions** (not just conditions) and test at
   equal depth.

## Artifacts

- `artifacts/ksr52/KSR52_LEARNED_PREDICATE.json`
- `scripts/ksr52/learned_predicate.py`
- `artifacts/ksr51/KSR51_FINAL_STATUS.md`
