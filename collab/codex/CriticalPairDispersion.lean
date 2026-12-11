import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Group.Units.Equiv
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

open Finset

namespace GoldbachCollab.CriticalPairDispersion

/-- When the first frequency vanishes, inversion and multiplication preserve the unit sum. -/
theorem inverseResidueSum {G R : Type*} [Group G] [Fintype G] [AddCommMonoid R]
    (c : G) (f : G → R) : (∑ x : G, f (c / x)) = ∑ x : G, f x :=
  (Equiv.divLeft c).sum_comp f

/-- The unit-group mean is exactly the product of the two unrestricted unit sums. -/
theorem sumOverTargets {G R : Type*} [Group G] [Fintype G] [CommSemiring R]
    (f h : G → R) :
    (∑ c : G, ∑ x : G, f x * h (c / x)) = (∑ x : G, f x) * ∑ y : G, h y := by
  rw [Finset.sum_comm, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro x _
  rw [← Finset.mul_sum]
  congr 1
  simpa only [div_eq_mul_inv, Equiv.coe_mulRight] using Equiv.sum_comp (Equiv.mulRight x⁻¹) h

/-- The complete two-slope correlation has exactly one second summation variable. -/
theorem correlationFibre {F : Type*} [Field F] {j u v x y : F}
    (hx : x ≠ 0) (hy : y ≠ 0) (hz : j*x + u ≠ 0) :
    j + u/x - v/y = 0 ↔ y = v*x/(j*x+u) := by
  rw [eq_div_iff hz]
  field_simp [hx, hy]
  simp only [mul_zero, sub_eq_zero]

/-- Substituting z = j*x+u reduces the nonzero Fourier twist to a Kloosterman phase. -/
theorem correlationPhase {F : Type*} [Field F] {j u v x : F}
    (hj : j ≠ 0) (hz : j*x+u ≠ 0) :
    x - v*x/(j*x+u) = ((j*x+u) - u - v + u*v/(j*x+u))/j := by
  generalize hdef : j*x+u = z at hz ⊢
  field_simp [hj, hz]
  linear_combination (z-v)*hdef

/-- The two terms in the sum over moduli give the stated strict exponent criteria. -/
theorem exponentCriteria (s w t η : ℝ) :
    ((1-s+η)/2+3*w/2 < 1 ∧ 1-s/2+w/2+t/4 < 1) ↔
    (3*w+η-1 < s ∧ w+t/2 < s) := by
  constructor <;> rintro ⟨hd, ho⟩ <;> constructor <;> linarith

/-- A remainder of exponent at most 1/4 gives uniform room on the first b-window. -/
theorem firstWindowMargin (t η s : ℝ) (ht : t ≤ 29/64) (he : η ≤ 1/16)
    (hs : 3/4 ≤ s) :
    3*(t+η)+η-1+1/128 ≤ s ∧ (t+η)+t/2+1/128 ≤ s := by
  constructor <;> linarith

/-- Uniform power margin on the box with two smooth variables of exponent 0.37. -/
theorem exampleNeighbourhood (t η x y : ℝ)
    (ht : t ≤ 4501/10000) (he : η ≤ 601/10000)
    (hx : 3699/10000 ≤ x) (hy : 3699/10000 ≤ y) :
    (1-(x+y)+η)/2+3*(t+η)/2 < 1-1/500 ∧
    1-(x+y)/2+(t+η)/2+t/4 < 1-1/500 := by
  constructor <;> linarith

def SplitConditions (ν q₁ q₂ q₃ ε : ℝ) : Prop :=
  q₁ < ν-ε ∧ 2*ν+q₂+2*q₃ < 1-8*ε ∧
  7/32+ν+q₁+5*q₂+2*q₃ < 2-15*ε ∧
  2*(7/32)*(ν+q₃-q₂)+ν+q₁+5*q₂+2*q₃ < 2-15*ε

/-- Lichtman's four strict inequalities, allowing the full box and epsilon = 0.0001. -/
theorem splitModulusNeighbourhood (ν e r s : ℝ)
    (hn₀ : 999/10000 ≤ ν) (hn₁ : ν ≤ 1001/10000)
    (he : e ≤ 601/10000)
    (hr₁ : r ≤ 2251/10000) (hs : s ≤ 2251/10000) :
    SplitConditions ν e r s (1/10000) := by
  unfold SplitConditions
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

/-- On both open ranges all four inequalities are strict at epsilon zero. -/
theorem unequalRightGroups (u : ℝ) :
    ((2/25 < u ∧ u < 1/10) → SplitConditions (1/10) u (3/50) (9/20-u) 0) ∧
    ((1/10 < u ∧ u ≤ 9/40) → SplitConditions (1/10) (3/50) u (9/20-u) 0) := by
  constructor <;> rintro ⟨hu₀, hu₁⟩ <;> unfold SplitConditions
  all_goals exact ⟨by linarith, by linarith, by linarith, by linarith⟩

end GoldbachCollab.CriticalPairDispersion

#print axioms GoldbachCollab.CriticalPairDispersion.inverseResidueSum
#print axioms GoldbachCollab.CriticalPairDispersion.sumOverTargets
#print axioms GoldbachCollab.CriticalPairDispersion.correlationFibre
#print axioms GoldbachCollab.CriticalPairDispersion.correlationPhase
#print axioms GoldbachCollab.CriticalPairDispersion.exponentCriteria
#print axioms GoldbachCollab.CriticalPairDispersion.firstWindowMargin
#print axioms GoldbachCollab.CriticalPairDispersion.exampleNeighbourhood
#print axioms GoldbachCollab.CriticalPairDispersion.splitModulusNeighbourhood
#print axioms GoldbachCollab.CriticalPairDispersion.unequalRightGroups
