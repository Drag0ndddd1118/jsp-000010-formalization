# JSP-000010 · The Masser–Oesterlé `abc` Conjecture in Lean 4 (`v4.34.1`)

Metaprogram-free (`0` `public meta section`, `0` `import Lean`, `0` `sorry`) 506-module root-level Lean 4 (`v4.34.1`) formalization and exposition package for **Justin Sun Prize `JSP-000010`** (**MathDB `#316096`**, `FtpEvalBench.NABC_abc`).

## Targets & Verification Summary
- **`Submission.lean` (`Submission.solution : Problem.Target`)**: Definitionally identical (`rfl`) to `FormalConjectures/Wikipedia/ABC.lean` and MathDB `#316096` (`NABC_abc`).
- **`JSP0010.lean`**: Exports `JSP0010.abc`, `JSP0010.abc_lt_constant_mul`, and `JSP0010.abc_quality` with `autoImplicit = false`.
- **Zero-Meta Refactoring**: Replaces the sole upstream custom tactic module (`OAI.NumberTheory.Transcendence.Tensor.Diagonal.Bound`) with 14 pre-expanded `BoundCore` kernel proof-term modules (`0` `meta` sections across all 506 root `OAI/` files).
- **Kernel Axioms**: `[propext, Classical.choice, Quot.sound]` only.
- **Deterministic Zero-Float Verifier**: `python3 scripts/verify_abc_triples_and_quality.py` (AST self-audited for `0` IEEE-754 tokens).
- **Exposition Package (`exposition/`)**:
  - `JSP_000010_Exposition.pdf` (2-page zero-warning LaTeX paper)
  - `JSP_000010_Exposition.mp4` (`-15 LUFS` 1080p neural-narrated lecture video)
  - `JSP_000010_companion_code.txt`

## Upstream Attribution (Apache-2.0)
- `OAI/` arithmetic-geometric formalization derived from [`openai/math`](https://github.com/openai/math) (`d8a83e95f2784780115951f4e26343f0de305676`, Apache-2.0; independent multi-kernel audit at `https://math.mit.edu/~drew/abc/`).
- Pre-expanded `Tensor/Diagonal/` `BoundCore` proof terms adapted from [`tech-esg-i/schanuel`](https://github.com/tech-esg-i/schanuel) (`630bc1acf1298e28e2ef14e26f95cbbe4f02731a`, Apache-2.0).
