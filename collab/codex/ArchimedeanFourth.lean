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

/-! Finite identities and real majorants in the switched level argument of 420. -/

theorem arch4_rescale (J S h n : ℝ) (hj : J ≠ 0) (hs : S ≠ 0) (hh : h ≠ 0) :
    J/S * (n/(J/h)) = (h*n)/S := by
  field_simp

theorem arch4_dilate (X b₁ b₂ a : ℝ)
    (hx : X ≠ 0) (h₁ : b₁ ≠ 0) (h₂ : b₂ ≠ 0) (ha : a ≠ 0) :
    (X/(b₂*a))/(X/(b₁*a)) = b₁/b₂ := by
  field_simp

theorem arch4_freq (B V : ℝ) (hb : 1 ≤ B) (hv : 1 ≤ V) :
    V+B ≤ 2*(V*B) := by
  have h₁ := mul_le_mul_of_nonneg_left hb (show 0 ≤ V by linarith)
  have h₂ := mul_le_mul_of_nonneg_right hv (show 0 ≤ B by linarith)
  linarith

theorem arch4_cost (B V z r : ℝ) (hb : 1 ≤ B) (hv : 1 ≤ V)
    (hz : z ≤ 1) (hr : z*r ≤ 1) :
    z*B*(V^2+(V+B)^2*r) ≤ 5*V^2*B^3 := by
  have hb0 : 0 ≤ B := by linarith
  have h₁ := mul_le_mul_of_nonneg_right hz (show 0 ≤ B*V^2 by positivity)
  have h₂ := mul_le_mul_of_nonneg_right hr (show 0 ≤ B*(V+B)^2 by positivity)
  have h₃ := mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (show 0 ≤ V+B by linarith) (arch4_freq B V hb hv) 2) hb0
  have hh : 1 ≤ B^2 := by nlinarith
  have h₄ := mul_le_mul_of_nonneg_left hh (show 0 ≤ B*V^2 by positivity)
  linarith

theorem arch4_kernel (V Z : ℝ) (hz : 0 < Z) :
    (1/Z)/(1+V^2/Z)*V^2 ≤ 1 := by
  rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
  field_simp
  linarith

theorem arch4_count (X B S : ℝ) (hx : 0 ≤ X) (hh : X ≤ B*S)
    (hb : 0 < B) (hs : 0 < S) (hf : B^5 ≤ S) :
    (X^2/S^2)*B^3 ≤ S := by
  rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
  have h₁ := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hx hh 2)
    (show 0 ≤ B^3 by positivity)
  have h₂ := mul_le_mul_of_nonneg_right hf (sq_nonneg S)
  linarith

theorem arch4_poles (X B S : ℝ) (hx : 0 ≤ X)
    (hh : X ≤ B*S) (hb : 0 < B) (hs : 0 < S) :
    X^2/(S*B^2) ≤ S := by
  rw [div_le_iff₀ (by positivity)]
  linarith [pow_le_pow_left₀ hx hh 2]

theorem arch4_margin (x y z p g : ℝ)
    (hx : 0.22999 ≤ x) (hy : 0.22999 ≤ y) (hz : 0.22999 ≤ z)
    (hp : 0.49999 ≤ p) (hg : 0 ≤ g) :
    5*(1-y-z-p-g)-x ≤ -0.02984 := by linarith

end GoldbachCollab.MajorBridge
end
