import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


theorem esl_insert_level (A d u v t : ℤ) (ha : A ≠ 0)
    (ht : u-v = A*t) : d ∣ t ↔ u ≡ v [ZMOD A*d] := by
  rw [Int.modEq_iff_dvd]
  constructor
  · rintro ⟨s,hs⟩
    exact ⟨-s, by rw [hs] at ht; linear_combination -ht⟩
  · rintro ⟨s,hs⟩
    refine ⟨-s, ?_⟩
    apply mul_left_cancel₀ ha
    linear_combination -ht - hs

theorem esl_separate_units (Q a b i j u v : ℤ)
    (ha : a*i ≡ 1 [ZMOD Q]) (hb : b*j ≡ 1 [ZMOD Q]) :
    b*u ≡ a*v [ZMOD Q] ↔ i*u ≡ j*v [ZMOD Q] := by
  constructor
  · intro h
    have hh := h.mul_left (i*j)
    rw [show i*j*(b*u) = b*j*(i*u) by ring,
        show i*j*(a*v) = a*i*(j*v) by ring] at hh
    have he := ((hb.mul_right (i*u)).symm.trans hh).trans (ha.mul_right (j*v))
    simpa only [one_mul] using he
  · intro h
    have hh := h.mul_left (a*b)
    rw [show a*b*(i*u) = a*i*(b*u) by ring,
        show a*b*(j*v) = b*j*(a*v) by ring] at hh
    have he := ((ha.mul_right (b*u)).symm.trans hh).trans (hb.mul_right (a*v))
    simpa only [one_mul] using he

theorem esl_projection_step {R : Type*} [Ring R] (p q : R)
    (hp : p*p=p) (hq : q*q=q) (hl : p*q=q) (hr : q*p=q) :
    (p-q)*(p-q)=p-q ∧ (p-q)*q=0 ∧ q*(p-q)=0 := by
  simp only [sub_mul,mul_sub,hp,hq,hl,hr,sub_self,sub_zero,and_self]

theorem esl_commute_product {R : Type*} [Ring R] (p q : R)
    (hp : p*p=p) (hq : q*q=q) (hc : p*q=q*p) :
    p*q*(p*q)=p*q := by
  rw [←mul_assoc,mul_assoc p q p,←hc,←mul_assoc p p q,hp,mul_assoc,hq]

theorem esl_missing_level {R : Type*} [Ring R] (p q v : R)
    (h : p*v=q*v) : (p-q)*v=0 := by rw [sub_mul,h,sub_self]

theorem esl_gram {R I J : Type*} [CommSemiring R]
    (s : Finset I) (t : Finset J) (f g : I → R) (u v : J → I → R) :
    (∑ x ∈ s, ∑ y ∈ s, f x*g y*∑ j ∈ t, u j x*v j y) =
    ∑ j ∈ t, (∑ x ∈ s, f x*u j x)*(∑ y ∈ s, g y*v j y) := by
  simp only [Finset.mul_sum, Finset.sum_mul]
  calc
    _ = ∑ x ∈ s, ∑ j ∈ t, ∑ y ∈ s, f x*g y*(u j x*v j y) := by
      apply sum_congr rfl
      intro x _
      rw [sum_comm]
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      rw [sum_comm]
      apply sum_congr rfl
      intro y _
      apply sum_congr rfl
      intro x _
      ring

theorem esl_local_mass (A d g q : ℝ) (ha : 0 < A) (hd : 0 < d)
    (hg : g*q=A*d) :
    g*(q/(A*d))=1 := by rw [←mul_div_assoc,hg,div_self (by positivity)]

theorem esl_model_difference (n e h c err : ℝ)
    (hn : n ≤ e+err) (hh : h ≤ e+err) (hc : e-err ≤ c) :
    n+h-2*c ≤ 4*err := by linarith

theorem esl_window (w r : ℝ) (hw : 0 ≤ w) (hw' : w ≤ 1) (hr : 0 ≤ r) :
    w^2*r ≤ w*r := by
  apply mul_le_mul_of_nonneg_right _ hr
  nlinarith

end GoldbachCollab.MajorBridge
end
