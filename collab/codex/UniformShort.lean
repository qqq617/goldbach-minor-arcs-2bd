import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Note 314. Finite algebra and exponent estimates of the short variance. -/
noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

theorem crt_mark_phase {d p q x u v m z w f : ℤ}
    (hd : d ≠ 0) (hp : p ≠ 0) (hf : p-q = d*f) (hm : p*m = x+d*u*z) :
    q*m = x+d*v*w ↔ q*u*z - x*f = p*v*w := by
  constructor
  · intro h
    apply mul_left_cancel₀ hd
    linear_combination x * hf - q * hm + p * h
  · intro h
    apply mul_left_cancel₀ hp
    linear_combination -x * hf + q * hm + d * h

theorem merged_mark_phase {R S r s k t b z : ℤ}
    (h : R*r*k*b = 1+z*(S*s*t)) (x y : ℤ) :
    R*k*(r*b) = 1+(z*s)*(S*t) ∧ r*k*(R*b) = 1+(z*S)*(s*t) ∧
    x*(r*b)*s - y*(R*b)*S = (x*(r*s)-y*(R*S))*b := by
  exact ⟨by linear_combination h, by linear_combination h, by ring⟩

theorem short_compatible {l u v p q m x a b : ℤ} (hu : p*m=x+l*u*a)
    (hv : q*m=x+l*v*b) (hx : IsCoprime l x) : l ∣ p-q := by
  obtain ⟨i,j,h⟩ := hx
  refine ⟨(p-q)*i+j*(q*u*a-p*v*b),?_⟩
  linear_combination -(p-q)*h - j*p*hv + j*q*hu

theorem diagonal_mark_step {a b u v h k : ℤ} (ha : IsCoprime u a)
    (hb : IsCoprime v b) (he : a*h*v=b*k*u) : u ∣ h*v ∧ v ∣ k*u := by
  obtain ⟨x,y,hx⟩ := ha
  obtain ⟨c,d,hc⟩ := hb
  constructor
  · refine ⟨x*h*v+y*b*k,?_⟩
    linear_combination -h*v*hx + y*he
  · refine ⟨c*k*u+d*a*h,?_⟩
    linear_combination -k*u*hc - d*he

theorem mixed_fourth_sqr {ι : Type*} (s : Finset ι) (u v w : ι → ℝ) {R : ℝ}
    (hw : ∀ i ∈ s, 0 ≤ w i) (hu : ∀ i ∈ s, 0 ≤ u i ∧ u i ≤ R) :
    (∑ i ∈ s, w i * u i ^ 2 * v i ^ 2)^2 ≤
       R^2 * (∑ i ∈ s, w i * u i ^ 2) * ∑ i ∈ s, w i * v i ^ 4 := by
  let a := fun i => Real.sqrt (w i) * u i
  let b := fun i => Real.sqrt (w i) * v i ^ 2
  have h : (∑ i ∈ s, w i * u i ^ 2 * v i ^ 2) ≤ R * ∑ i ∈ s, a i * b i := by
    rw [mul_sum]
    refine sum_le_sum fun i hi => ?_
    have h0 := hw i hi
    have h1 := (hu i hi).1
    dsimp only [a,b]
    rw [mul_mul_mul_comm (Real.sqrt (w i)), Real.mul_self_sqrt h0]
    have hh := mul_le_mul_of_nonneg_right (hu i hi).2
      (show 0 ≤ w i * u i * v i^2 by positivity)
    linarith only [hh]
  have ha : ∑ i ∈ s, a i ^ 2 = ∑ i ∈ s, w i * u i ^ 2 :=
    sum_congr rfl fun i hi => by dsimp only [a]; rw [mul_pow,Real.sq_sqrt (hw i hi)]
  have hb : ∑ i ∈ s, b i ^ 2 = ∑ i ∈ s, w i * v i ^ 4 := by
    refine sum_congr rfl fun i hi => ?_
    dsimp only [b]
    rw [mul_pow,Real.sq_sqrt (hw i hi)]
    ring
  have h0 : 0 ≤ ∑ i ∈ s, w i * u i ^ 2 * v i ^ 2 :=
    sum_nonneg fun i hi => mul_nonneg (mul_nonneg (hw i hi) (sq_nonneg _)) (sq_nonneg _)
  apply (pow_le_pow_left₀ h0 h 2).trans
  rw [mul_pow,← ha,← hb,mul_assoc]
  exact mul_le_mul_of_nonneg_left (sum_mul_sq_le_sq_mul_sq s a b) (sq_nonneg _)

theorem bad_part_compensation {h T J q r : ℝ}
    (hh : 1 ≤ h) (hT : 0 ≤ T) (hJ : 0 ≤ J) (hq : 0 ≤ q) :
    (T+h*q)*(T+J)*r^2 ≤ (T+q)*(T+h*J)*(h*r)^2 := by
  have hh0 : 0 ≤ h := zero_le_one.trans hh
  have h₁ : T+h*q ≤ h*(T+q) := by nlinarith
  have h₂ : T+J ≤ h*(T+h*J) := by
    have h₃ := mul_le_mul_of_nonneg_right (one_le_pow₀ hh (n:=2)) hJ
    nlinarith [mul_le_mul_of_nonneg_right hh hT]
  exact (mul_le_mul_of_nonneg_right (mul_le_mul h₁ h₂ (by positivity) (by positivity))
    (sq_nonneg r)).trans_eq (by ring)

theorem uniform_small_P {n e : ℝ} (hn : n ≤ 64/1000) (he : e ≤ 1/16) :
    n+e ≤ 253/2000 := by linarith

theorem diagonal_large_P {n e : ℝ} (hn : 64/1000 ≤ n) (he : e ≤ 1/16) :
    e - n + n/1000 ≤ -359/250000 := by linarith

theorem short_zero_gain {t f b : ℝ} (ht : t ≤ 319/2500)
    (hf : f ≤ 1/16) (hb : 111/256 ≤ b) :
    2*(t+f)-b ≤ -53/1000 := by linarith

theorem short_variance_saving {t f b : ℝ} (ht : t ≤ 319/2500)
    (hf : f ≤ 1/16) (hb : b ≤ 1/2) :
    -1+7/64+6*t+2*f+max 0 (1/4-2*t)+(2*b-1) ≤ -1/40000 ∧
    -1+7/64+(5+8*(7/64))*t+f+max 0 (1/4-2*t)+2*(7/64)*(2*b-1) ≤ -7/100 := by
  rcases le_total 0 (1/4-2*t) with h|h
  · rw [max_eq_right h]
    constructor <;> linarith
  · rw [max_eq_left h]
    constructor <;> linarith

theorem short_original_saving {t f b : ℝ} (ht : t ≤ 127/1000)
    (hf : f ≤ 1/16) (hb : b ≤ 1/2) :
    -1+7/64+6*t+2*f+max 0 (1/4-2*t)+(2*b-1) ≤ -29/8000 := by
  rcases le_total 0 (1/4-2*t) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

end GoldbachCollab.MajorBridge
end
