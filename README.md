# KSR-52 — corpus-trained synthesis library transfer

**Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

## Question
Does a synthesis library learned from a corpus of solved targets transfer to new held-out targets and beat equal-depth/equal-evaluation uniform search?

## Result
Chain 0.7844 vs fixed 0.6469: +0.1375, CI [0.1080, 0.1670], MDE 0.0416, p 7.8e-9, 20/20 seeds, CONFIRMED.

## Gates
G0-G3 PASS; G4 (independent reproduction) BLOCKED

## Files
- Core data: `KSR52_CORPUS_SYNTHESIS.json`
- Mission report, gates, final report, manifest, Merkle root, seal
- `verify_offline.py` — standalone verifier (imports no CAIN code)

## Reproduce
```bash
python3 verify_offline.py
```
Expected: **14/14 checks passed**.

## Caveats
Constructed boolean DSL; corpus and held-out share a motif distribution; no external reproduction.

## Related
- Umbrella index: https://github.com/cainstudio/cain-42-rsi-compounding
- Engine and reproduction: https://github.com/cainstudio/cain-42-compounding-engine
