import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace GoldbachCollab.MarkedPrimeDispersion

/-- Deleting one of the distinct marked primes gives the reciprocal multiplicity. -/
theorem markSum (s : Finset ℕ) (hs : s.Nonempty) :
    (∑ p ∈ s, (1 : ℚ) / ((s.erase p).card + 1 : ℕ)) = 1 := by
  have hc : (s.card : ℚ) ≠ 0 := by exact_mod_cast (Finset.card_pos.mpr hs).ne'
  calc
    _ = ∑ _p ∈ s, (1 : ℚ) / s.card := by
      exact Finset.sum_congr rfl fun p hp => by rw [Finset.card_erase_add_one hp]
    _ = 1 := by simp [nsmul_eq_mul, hc]

/-- Divide the difference before modular inversion, with arbitrary powers in the moduli. -/
theorem quotientEquation {m A p₁ p₂ δ k₁ k₂ t s f : ℤ} (hd : δ ≠ 0)
    (h₁ : m*p₁ = A+δ*k₁*t) (h₂ : m*p₂ = A+δ*k₂*s) (hf : δ*f = p₁-p₂) :
    p₂*k₁*t-A*f = p₁*k₂*s := by
  have h : δ*(p₂*k₁*t-A*f-p₁*k₂*s) = 0 := by
    linear_combination -p₂*h₁ + p₁*h₂ - A*hf
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hd)

/-- The two congruences give the same rational point even if δ and k₂ share a prime. -/
theorem commonLift {A p₁ p₂ δ k₁ k₂ t s f : ℤ} (hf : δ*f = p₁-p₂)
    (ht : p₂*k₁*t-A*f = p₁*k₂*s) :
    p₂*(A+δ*k₁*t) = p₁*(A+δ*k₂*s) := by
  linear_combination δ*ht + A*hf

theorem phaseIdentity {A m p₁ δ k₁ k₂ t : ℚ}
    (hp : p₁ ≠ 0) (hd : δ ≠ 0) (h₁ : k₁ ≠ 0) (h₂ : k₂ ≠ 0)
    (hm : m*p₁ = A+δ*k₁*t) :
    m/(δ*k₁*k₂) = A/(δ*p₁*k₁*k₂) + t/(p₁*k₂) := by
  field_simp
  linear_combination hm

/-- Exponents after substituting H=Q²/M and dividing the variance by MN². -/
theorem varianceRatios (m n q : ℝ) :
    (3*m+59*n+33*q)/20-(m+2*n) = (33*q+36*n-17*(m+n))/20 ∧
    (23*n+15*q)/8-(m+2*n) = (15*q+15*n-8*(m+n))/8 :=
  ⟨by ring, by ring⟩

theorem parameterMargins {q n : ℝ} (hq : q ≤ 2573/5000) (hn : n ≤ 1/4000) :
    33*q+36*n < 17 ∧ 15*q+15*n < 8 :=
  ⟨by linarith, by linarith⟩

theorem originalWindow {b a : ℝ} (hb₀ : 448/1000 ≤ b) (hb₁ : b ≤ 452/1000)
    (ha : 99/1000 ≤ a) :
    (4-7*b-5*a)/8 < 1/2-b ∧ 3/100 < 1/2-b ∧ 1/2-b < 1/16 ∧
    b+1/16 < 2573/5000 ∧ b+1/16 < (9/10)*(2*(299/1000)) :=
  ⟨by linarith, by linarith, by linarith, by linarith, by linarith⟩

end GoldbachCollab.MarkedPrimeDispersion

#print axioms GoldbachCollab.MarkedPrimeDispersion.markSum
#print axioms GoldbachCollab.MarkedPrimeDispersion.quotientEquation
#print axioms GoldbachCollab.MarkedPrimeDispersion.commonLift
#print axioms GoldbachCollab.MarkedPrimeDispersion.phaseIdentity
#print axioms GoldbachCollab.MarkedPrimeDispersion.varianceRatios
#print axioms GoldbachCollab.MarkedPrimeDispersion.parameterMargins
#print axioms GoldbachCollab.MarkedPrimeDispersion.originalWindow
