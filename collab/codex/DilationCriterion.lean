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


/- Dependence on the exponent of the gcd in 441. -/

theorem dc_cross (s h a u x M : ℝ) (hx : 0 ≤ x) (hm : 0 ≤ M)
    (h₁ : 71/32*a-h ≤ M)
    (h₂ : 2*a-9/16*(s+a-h) ≤ M)
    (h₃ : (h+a+5*u+10*(s+a-h)-5*s)/6 ≤ M)
    (h₄ : (h+a+2*u+4*(s+a-h)-2*s)/3-max 0 ((1+u)/2-2*s) ≤ M) :
    let H := h-x
    let U := u-x
    max (max (max (max 0 (71/32*a-H)) (2*a-9/16*(s+a-H)))
      ((H+a+5*U+10*(s+a-H)-5*s)/6))
      ((H+a+2*U+4*(s+a-H)-2*s)/3-max 0 ((1+U)/2-2*s)) ≤ M+x := by
  dsimp
  have hmax : max 0 ((1+u)/2-2*s) ≤ max 0 ((1+(u-x))/2-2*s)+x/2 := by
    have hL := le_max_left (0 : ℝ) ((1+(u-x))/2-2*s)
    have hR := le_max_right (0 : ℝ) ((1+(u-x))/2-2*s)
    apply max_le <;> linarith
  simp only [max_le_iff]
  exact ⟨⟨⟨⟨by linarith,by linarith⟩,by linarith⟩,by linarith⟩,by linarith⟩

theorem dc_equal (s h x M : ℝ) (hx : 0 ≤ x) (hm : 0 ≤ M)
    (h₁ : (10*s-27*h)/134 ≤ M) (h₂ : (20*s-67*h)/134 ≤ M) :
    max (max 0 ((10*s-27*(h-x))/134)) ((20*s-67*(h-x))/134) ≤ M+x/2 := by
  rw [max_le_iff, max_le_iff]
  exact ⟨⟨by linarith, by linarith⟩, by linarith⟩

theorem dc_gcd (s q f h a x : ℝ) :
    let F := f-a-x
    let H := h+a-x
    let C := q+f-x
    2*F+H-s = 2*f+h-s-a-3*x ∧
    F+2*H-C = 2*h+a-q-2*x ∧
    2*F+2*H-C+1/4+F/4-s/2 =
        5/4*f+2*h-q+1/4-s/2-a/4-13*x/4 ∧
    F+3*s/2+H-C = 3*s/2+h-q-x := by
  dsimp
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem dc_equal_exponent (s q f h a x : ℝ) (he : h = 2*q+f-1) :
    (f-a-x)+3*s/2+(h+a-x)-(q+f-x) = q+f+3*s/2-1-x := by
  linear_combination he

theorem dc_endpoint (h f a s x : ℝ) (hd : 0 ≤ x) (he : x ≤ a)
    (hf : 2*a < f) (hh : 3*a < h) (hs : h+a < s)
    (ht : 7/32*(s+h) < h) :
    0 < f-a-x ∧ 2*a < h-x ∧ h+a-x < s ∧
      7/32*(s+h+a-x) < h+a-x := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
