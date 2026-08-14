# Publication gate

## Final state

- Evidence release gate: **PASSED**
- Overall status: **MIXED_RESULTS**
- Strict paper-level gate: **NOT_READY**
- Scoped verified claims: `C1`, `C4`, `C5`, `C6`
- Scoped falsified claims: `C2`, `C3`
- Public-clone reproduction: **BLOCKED_MISSING_UPSTREAM**
- External score claimed: **no**

The gate certifies the recorded local evidence package and its explicit claim outcomes. It does not claim a fresh test run from the public clone because the pinned `upstream/` directory is absent.

Run the gate metadata check with:

```bash
python repro/src/gate.py
```
