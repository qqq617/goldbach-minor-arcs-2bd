import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.SmoothRightModulus

theorem sharedFactor (l δ u w : ℕ) (h : Nat.Coprime u w) :
    Nat.gcd (l*δ*u) (l*δ*w) = l*δ := by
  rw [Nat.gcd_mul_left, h.gcd_eq_one, mul_one]

/-- The two congruences in (6) determine the numerator of the inverse phase. -/
theorem crtNumerator {A m a b j u v t s f : ℤ} (hj : j ≠ 0)
    (ha : m*a = A+j*u*t) (hb : m*b = A+j*v*s) (hf : a-b = j*f) :
    b*u*t-A*f = a*v*s := by
  apply mul_left_cancel₀ hj
  calc
    j*(b*u*t-A*f) = b*(m*a-A)-A*(a-b) := by rw [ha, hf]; ring
    _ = a*(m*b-A) := by ring
    _ = j*(a*v*s) := by rw [hb]; ring

theorem frequencyLength {α β γ σ : ℚ} (ha : 199/1000 ≤ α)
    (hb : 479/1000 ≤ β) (he : 59/1000 ≤ γ) (hs : σ ≤ 115/1000) :
    1/10 < (γ+σ)+2*(β-σ)-(1-α) := by linarith

theorem periodGap {α γ σ : ℚ} (ha : 199/1000 ≤ α)
    (he : γ ≤ 61/1000) (hs : σ ≤ 115/1000) :
    γ+σ+23/1000 ≤ α := by linarith

/-- The three factors in (8), after taking base-A logarithms. -/
theorem ratioIdentity (α ρ κ θ : ℚ) :
    2*((1-α)-ρ-2*κ) + (θ+2*κ+4*α) + (2*α+ρ+2*κ-(1-α))
      - 2*((1-α)+2*α-ρ) = θ-1+3*α+ρ := by ring

theorem spectralMargin {α γ σ : ℚ} (ha : α ≤ 201/1000)
    (he : γ ≤ 61/1000) (hs : σ ≤ 115/1000) :
    7/32-1+3*α+(γ+σ) ≤ -(9/4000) := by linarith

theorem rightLargest {β t : ℚ} (hb : β ≤ 481/1000) (hd : 115/1000 < β-t) :
    t < 366/1000 := by linarith

theorem firstGrouping {β γ k : ℚ} (hb : β ≤ 481/1000) (he : γ ≤ 61/1000)
    (hl : 84/1000 ≤ k) (hu : k ≤ 135/1000) :
    β-k ≤ 397/1000 ∧ k+γ ≤ 196/1000 := by constructor <;> linarith

theorem secondGrouping {β γ k : ℚ} (hb : β ≤ 481/1000) (he : γ ≤ 61/1000)
    (hl : 144/1000 ≤ k) (hu : k ≤ 197/1000) :
    β-k+γ ≤ 398/1000 ∧ k ≤ 197/1000 := by constructor <;> linarith

theorem threeGroupConditions {ν u v : ℚ} (hn : 399/1000 ≤ ν) (hn' : ν ≤ 401/1000)
    (hu : u ≤ 398/1000) (hv : v ≤ 197/1000) (hv' : 0 ≤ v) (ht : u+v ≤ 542/1000) :
    u < ν ∧ 2*ν+v ≤ 999/1000 ∧ 7/32+ν+u+5*v ≤ 7799/4000 ∧
    2*(7/32)*(ν-v) ≤ 7/32 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem residualPair {ν t : ℚ} (hn : 399/1000 ≤ ν) (ht : 229/1000 ≤ t) :
    1027/1000 ≤ 2*ν+t := by linarith

end GoldbachCollab.SmoothRightModulus

#print axioms GoldbachCollab.SmoothRightModulus.sharedFactor
#print axioms GoldbachCollab.SmoothRightModulus.crtNumerator
#print axioms GoldbachCollab.SmoothRightModulus.frequencyLength
#print axioms GoldbachCollab.SmoothRightModulus.periodGap
#print axioms GoldbachCollab.SmoothRightModulus.ratioIdentity
#print axioms GoldbachCollab.SmoothRightModulus.spectralMargin
#print axioms GoldbachCollab.SmoothRightModulus.rightLargest
#print axioms GoldbachCollab.SmoothRightModulus.firstGrouping
#print axioms GoldbachCollab.SmoothRightModulus.secondGrouping
#print axioms GoldbachCollab.SmoothRightModulus.threeGroupConditions
#print axioms GoldbachCollab.SmoothRightModulus.residualPair
