import Mathlib
import OAI.NumberTheory.ABC.Main

/-!
# JSP-000010 · The `abc` Conjecture (MathDB `#316096` / `NABC_abc`)

Complete, zero-`sorry`, metaprogram-free (`0` `public meta section`, `0` `import Lean`)
Lean 4 (`v4.34.1`) formalization of the Masser–Oesterlé `abc` conjecture and its two
equivalent standard formulations (`lt_constant_mul` and `quality`), matching
`FormalConjectures/Wikipedia/ABC.lean` and MathDB `#316096` token-for-token.
-/

namespace JSP0010

/-- The radical of `n`: product of distinct prime factors of `n`. -/
noncomputable def radical (n : ℕ) : ℕ := n.primeFactors.prod id

/-- Quality `q(a, b, c) = log c / log rad(abc)`. -/
noncomputable def quality (a b c : ℕ) : ℝ :=
  (c : ℝ).log / (radical <| a * b * c : ℝ).log

theorem radical_eq_oai (n : ℕ) : radical n = OAI.NumberTheory.ABC.radical n := rfl

theorem quality_eq_oai (a b c : ℕ) :
    quality a b c = OAI.NumberTheory.ABC.quality a b c := rfl

/-- Masser–Oesterlé `abc` Conjecture (Finiteness Form, MathDB `#316096` Target). -/
theorem abc (ε : ℝ) (hε : 0 < ε) :
    {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
      a + b = c ∧ (radical <| a * b * c : ℝ) ^ (1 + ε) < c}.Finite :=
  OAI.NumberTheory.ABC.abc ε hε

/-- Uniform Multiplicative Constant Form `c < K * rad(abc)^(1 + ε)`. -/
theorem abc_lt_constant_mul (ε : ℝ) (hε : 0 < ε) :
    ∃ K : ℝ, ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (radical <| a * b * c : ℝ) ^ (1 + ε) :=
  OAI.NumberTheory.ABC.abc.variants.lt_constant_mul ε hε

/-- Logarithmic Quality Form `quality a b c > 1 + ε`. -/
theorem abc_quality (ε : ℝ) (hε : 0 < ε) :
    {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
      a + b = c ∧ quality a b c > (1 + ε)}.Finite :=
  OAI.NumberTheory.ABC.abc.variants.quality ε hε

end JSP0010
