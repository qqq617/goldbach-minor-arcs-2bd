import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-!
Local lemmas for 001 and 002. The analytic trace formula and spectral
inequalities are used in the written argument, not postulated here.
-/

namespace GoldbachCollab.Moments

/-- 001 (4)–(6). Use a uniform bound on just one of the two Hecke factors. -/
theorem mixedMoment {ι F : Type*} [Field F] [LinearOrder F] [IsStrictOrderedRing F]
    (s : Finset ι) (w a p : ι → F) (B : F)
    (hw : ∀ i ∈ s, 0 ≤ w i) (ha : ∀ i ∈ s, a i ^ 2 ≤ B ^ 2) :
    (∑ i ∈ s, w i * a i ^ 2 * p i ^ 2) ^ 2 ≤
      (∑ i ∈ s, w i * a i ^ 2) * (B ^ 2 * ∑ i ∈ s, w i * p i ^ 4) := by
  rw [Finset.mul_sum]
  refine Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s
    (fun i hi => mul_nonneg (hw i hi) (sq_nonneg _))
    (fun i hi => mul_nonneg (sq_nonneg _) (mul_nonneg (hw i hi) (by positivity))) ?_
  intro i hi
  calc
    _ = (w i ^ 2 * a i ^ 2 * p i ^ 4) * a i ^ 2 := by ring
    _ ≤ (w i ^ 2 * a i ^ 2 * p i ^ 4) * B ^ 2 :=
      mul_le_mul_of_nonneg_left (ha i hi) (by positivity)
    _ = _ := by ring

/-- The part supported on primes of the level is absorbed by the short length. -/
theorem absorbLevelPart (V D h a b : ℚ)
    (hh : 1 ≤ h) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (V^2+h*a)*(V^2+b/h)*(D/h)^2 ≤ (V^2+a)*(V^2+b)*D^2 := by
  have hp : 0 < h := by linarith
  have hx : V^2+h*a ≤ h*(V^2+a) := by nlinarith [sq_nonneg V]
  have hy : V^2+b/h ≤ V^2+b := by linarith [div_le_self hb hh]
  calc
    _ ≤ (h*(V^2+a))*(V^2+b)*(D/h)^2 := by
      exact mul_le_mul_of_nonneg_right (mul_le_mul hx hy (by positivity) (by positivity))
        (sq_nonneg _)
    _ = (V^2+a)*(V^2+b)*D^2/h := by field_simp
    _ ≤ _ := div_le_self (by positivity) hh

/-- Counting the common divisor extracted by the Hecke product relation. -/
theorem heckeIndexBound {d u v Y : ℕ} (hu : d*u ≤ Y) (hv : d*v ≤ Y) :
    d^2*(u*v) ≤ Y^2 := by
  calc
    _ = (d*u)*(d*v) := by ring
    _ ≤ Y * Y := Nat.mul_le_mul hu hv
    _ = _ := by ring

theorem groupingRanges {n f : ℚ} (hn : 1/32 ≤ n) (hn' : n ≤ 127/1000)
    (hf : f ≤ 1/16) :
    (n ≤ 64/1000 → n+f ≤ 127/1000 ∧ -n ≤ -(3/2000)) ∧
    (64/1000 ≤ n → n ≤ 127/1000 ∧ f-n ≤ -(3/2000)) := by
  constructor <;> intro h <;> constructor <;> linarith

/-- The squared normalization in 002 (13). -/
theorem normalizedExponents (b t f θ : ℚ) :
    let e := 2*b-1
    let z := 2*t
    let h := e+t+f
    let k := e+4*t
    2*b+4*z+θ+2*(h+z)-2*(2*b+4*t) = -1+θ+6*t+2*f+e ∧
    e+2*θ*k-h = 2*θ*e+(8*θ-1)*t-f := by
  dsimp
  constructor <;> ring

theorem lowFrequencyMargin {e t f : ℚ} (he : e ≤ 0) (ht : 0 ≤ t) (hf : 0 ≤ f) :
    2*(7/64)*e + (8*(7/64)-1)*t - f ≤ 0 := by linarith

theorem fullMargin {t f : ℚ} (ht : t ≤ 127/1000) (hf : f ≤ 1/16) :
    -1+7/64+6*t+2*f+max 0 (1/4-2*t) ≤ -(29/8000) := by
  rcases le_total 0 (1/4-2*t) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem rootMargin {t f : ℚ} (ht : t ≤ 1/8) (hf : f ≤ 1/16) :
    -1+7/64+6*t+2*f+(1/4-2*t) ≤ -(1/64) := by linarith

theorem ramanujanMargin {b t f : ℚ} (hb : 111/256 ≤ b)
    (ht : t ≤ 127/1000) (hf : f ≤ 1/16) :
    2*(t+f)-b ≤ -(1/20) := by linarith

/-- Exact cutoffs with X = floor(A^(1/4)) and Y = floor(A^0.127). -/
theorem remainingPrime {a X Y : ℕ} (ha : 0 < a) (hX : a ≤ X)
    (hY : X < (Y+1)^2) (hrough : Y < a.minFac) : a.Prime := by
  by_contra h
  have h1 := Nat.minFac_sq_le_self ha h
  have h2 : (Y+1)^2 ≤ a.minFac^2 := Nat.pow_le_pow_left hrough _
  exact (not_le.mpr hY) (h2.trans (h1.trans hX))

#print axioms mixedMoment
#print axioms absorbLevelPart
#print axioms heckeIndexBound
#print axioms groupingRanges
#print axioms normalizedExponents
#print axioms lowFrequencyMargin
#print axioms fullMargin
#print axioms rootMargin
#print axioms ramanujanMargin
#print axioms remainingPrime

end GoldbachCollab.Moments
