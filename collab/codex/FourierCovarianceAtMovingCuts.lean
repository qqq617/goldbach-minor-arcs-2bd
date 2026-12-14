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

theorem fcm_local (x y u v w : ℝ) :
    (1-w)+w*((1-x)*(1-u)+y*v) = 1+w*(x*u+y*v-x-u) ∧
    w*(y*(1-u)-v*(1-x)) = w*(y-v-y*u+x*v) := by
  constructor <;> ring

theorem fcm_norm (a b w : ℝ) (ha : a^2 + b^2 ≤ 9) :
    (1+w*a)^2+(w*b)^2 ≤ 1+2*w*a+9*w^2 := by
  nlinarith [mul_le_mul_of_nonneg_left ha (sq_nonneg w)]

theorem fcm_outer (t x r : ℝ) (ht : 1 ≤ t) (hx : 0 < x)
    (hr : 1 ≤ r) (h : x ≤ t*r) :
    1/(t*r) ≤ 1/x ∧ 1/(t*r) ≤ 1/t := by
  have ht' : 0 < t := by linarith
  exact ⟨one_div_le_one_div_of_le hx h,
         one_div_le_one_div_of_le ht' (by nlinarith)⟩

theorem fcm_inner (t e r : ℝ) (ht : 1 ≤ t) (h : r*t ≤ e) :
    r ≤ e/t := (le_div_iff₀ (by linarith : 0 < t)).mpr h

theorem fcm_shift {ι : Type*} (S : Finset ι) (f g : ι → ℝ)
    (b : ℝ) (hf : ∑ i ∈ S, (f i)^2 ≤ b)
    (hg : ∑ i ∈ S, (g i)^2 ≤ b) :
    ∑ i ∈ S, f i*g i ≤ b := by
  have h : ∑ i ∈ S, f i*g i ≤ ∑ i ∈ S, ((f i)^2+(g i)^2)/2 :=
    sum_le_sum fun i _ => by nlinarith [sq_nonneg (f i-g i)]
  simp only [div_eq_mul_inv, ← sum_mul, sum_add_distrib] at h
  linarith

theorem fcm_major (x a b r : ℝ) (hx : 0 < x) (ha : 0 ≤ a)
    (hr : x ≤ r) :
    a+r*b/x ≤ r*(a+b)/x := by
  rw [← sub_nonneg]
  have hh : r*(a+b)/x-(a+r*b/x) = (r-x)*a/x := by field_simp; ring
  rw [hh]
  exact div_nonneg (mul_nonneg (sub_nonneg.mpr hr) ha) hx.le

theorem fcm_edge {ι : Type*} (S : Finset ι) (f g : ι → ℝ)
    (h : ∀ i ∈ S, |f i| ≤ g i) :
    |∑ i ∈ S, f i| ≤ ∑ i ∈ S, g i :=
  (abs_sum_le_sum_abs _ _).trans (sum_le_sum h)

theorem fcm_square (a b c : ℝ) :
    (a+b+c)^2 ≤ 3*(a^2+b^2+c^2) := by
  nlinarith [sq_nonneg (a-b),sq_nonneg (b-c),sq_nonneg (a-c)]
end GoldbachCollab.MajorBridge
end
