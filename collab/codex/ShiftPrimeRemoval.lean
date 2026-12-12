import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace GoldbachCollab.ShiftPrimeRemoval

theorem forcedFactor {a p m A q : ℕ} (ha : p.Coprime a)
    (h : a*m ≡ p*A [MOD p*q]) : p ∣ m := by
  have h1 : p ∣ a*m := (h.dvd_iff (dvd_mul_right p q)).mpr (dvd_mul_right p A)
  exact ha.dvd_of_dvd_mul_left h1

theorem scaledPair {a b p m A q r : ℕ} (hp : p ≠ 0) (hr : r.Coprime p) :
    (a*(p*m) ≡ p*A [MOD p*q] ∧ b*(p*m) ≡ p*A [MOD r]) ↔
    (a*m ≡ A [MOD q] ∧ b*m ≡ A [MOD r]) := by
  rw [mul_left_comm a p, mul_left_comm b p, Nat.ModEq.mul_left_cancel_iff' hp]
  exact and_congr_right fun _ =>
    ⟨Nat.ModEq.cancel_left_of_coprime hr, fun h => h.mul_left p⟩

theorem reduction {a b p m A q r : ℕ} (hp : p ≠ 0) (ha : p.Coprime a)
    (hr : r.Coprime p) :
    (a*m ≡ p*A [MOD p*q] ∧ b*m ≡ p*A [MOD r]) ↔
    ∃ k, m=p*k ∧ a*k ≡ A [MOD q] ∧ b*k ≡ A [MOD r] := by
  constructor
  · intro h
    obtain ⟨k, hk⟩ := forcedFactor ha h.1
    refine ⟨k, hk, ?_⟩
    rw [hk] at h
    exact (scaledPair hp hr).mp h
  · rintro ⟨k, rfl, h⟩
    exact (scaledPair hp hr).mpr h

theorem meanScale {p M j u v : ℚ} (hp : p ≠ 0) (hj : j ≠ 0)
    (hu : u ≠ 0) (hv : v ≠ 0) :
    M/(j*(p*u)*v) = (M/p)/(j*u*v) := by field_simp

theorem branchCount (e : ℕ) : 1+2*e ≤ (e+1)^2 := by nlinarith

theorem scaledLengths (p k m δ z₁ z₂ w₁ w₂ : ℚ) :
    (p+δ)+(k-δ-z₁-w₁+w₁)+(k-δ-z₂-w₂+w₂)-(m-z₁-z₂)
      = p+2*k-m-δ := by ring

theorem spectralCost {n p : ℚ} (hn : n ≤ 201/1000) (hp : p ≤ 196/1000) :
    -1+7/64+1/4+2*n+p ≤ -(42625/1000000) := by linarith

theorem commonModulus {n p ξ : ℚ} (hn : 199/1000 ≤ n)
    (hp : p ≤ 196/1000) (hx : ξ ≤ 1/1000) :
    p+ξ-n ≤ -(2/1000) := by linarith

theorem lastPrime {b x : ℚ} (hb : b ≤ 481/1000) (hx : 135/1000 < b-x) :
    x < 346/1000 := by linarith

end GoldbachCollab.ShiftPrimeRemoval

#print axioms GoldbachCollab.ShiftPrimeRemoval.forcedFactor
#print axioms GoldbachCollab.ShiftPrimeRemoval.scaledPair
#print axioms GoldbachCollab.ShiftPrimeRemoval.reduction
#print axioms GoldbachCollab.ShiftPrimeRemoval.meanScale
#print axioms GoldbachCollab.ShiftPrimeRemoval.branchCount
#print axioms GoldbachCollab.ShiftPrimeRemoval.scaledLengths
#print axioms GoldbachCollab.ShiftPrimeRemoval.spectralCost
#print axioms GoldbachCollab.ShiftPrimeRemoval.commonModulus
#print axioms GoldbachCollab.ShiftPrimeRemoval.lastPrime
