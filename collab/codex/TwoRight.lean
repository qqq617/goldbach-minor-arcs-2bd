import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


/-! Scale checks for (4), (8), (13) and (14) in note 341. -/

variable {x y z t u w p e q l r n f h s E : ℝ}

def twoRightData (x y z t u w p e q l r n f h s E : ℝ) : Prop :=
  0.13835 ≤ x ∧ x ≤ y ∧ y ≤ z ∧ z ≤ t ∧ t ≤ u ∧ u ≤ w ∧
  x+y+z+t+u+w=1 ∧ 0.2495 ≤ w ∧ w ≤ 0.27118 ∧
  n=x+y+w ∧ 0.52 ≤ n ∧ n ≤ q+0.00021 ∧
  0.5495 ≤ q ∧ q=p+e ∧ p ≤ 0.5 ∧ e ≤ 0.0625 ∧
  0 ≤ l ∧ r=e-l ∧ 0.0305 ≤ r ∧ f=n-q+r ∧ 0.0303 ≤ f ∧
  h=f+2*q-1 ∧ s=x+2*r ∧ E=q+f/2+3*s/2-1

theorem two_right_ranges (a : twoRightData x y z t u w p e q l r n f h s E) :
    r ≤ 0.0625 ∧ q ≤ 0.5625 ∧ f ≤ r+0.00021 ∧
    0.1293 ≤ h ∧ h ≤ 0.18771 ∧ 1.5*(n+r)-1 < -0.062 ∧
    f+r-s ≤ -0.13814 ∧ h-s+r ≤ -0.01314 ∧
    7/32*(h+s)-h ≤ -0.04 ∧ 2*h-n+x ≤ -0.0415 := by
  unfold twoRightData at a
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem two_right_diagonal (a : twoRightData x y z t u w p e q l r n f h s E) :
    f+h-s=2*n-1-x ∧ f+h-s=y+w-z-t-u ∧
    2*(1-w) ≤ 5*(t+u) ∧ f+h-s ≤ -0.02034 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem two_right_main (a : twoRightData x y z t u w p e q l r n f h s E) :
    E=r-(n-x)+h+(f+s)/2 ∧ -2*E=z+t+u-3*x+(0.5-p)+8*(0.0625-e)+7*l ∧
    E ≤ -3*(1-w-5*x)/8-3.5*(0.0625-r) ∧ E ≤ 0 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem two_right_left_shared {b : ℝ} (a : twoRightData x y z t u w p e q l r n f h s E)
    (hb : x ≤ b) :
    E+f-3*b/2+max 0 (h-s+b)/2+7/64 ≤ -0.004 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  rcases le_total (0:ℝ) (h-s+b) with h₁|h₁
  · rw [max_eq_right h₁]
    linarith
  · rw [max_eq_left h₁]
    linarith

theorem two_right_both_shared (a : twoRightData x y z t u w p e q l r n f h s E) :
    E-3*r+max 0 (h-s+2*r)/2+7/64 ≤ -0.04 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  rcases le_total (0:ℝ) (h-s+2*r) with h₁|h₁
  · rw [max_eq_right h₁]
    linarith
  · rw [max_eq_left h₁]
    linarith

theorem two_right_one_shared (a : twoRightData x y z t u w p e q l r n f h s E) :
    E-3*r/2+7/128+max 0 (0.5-2*s+r)/4+max 0 (2*f-r)/4 ≤ -0.014 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  rcases le_total (0:ℝ) (0.5-2*s+r) with h₁|h₁
  · rw [max_eq_right h₁]
    rcases le_total (0:ℝ) (2*f-r) with h₂|h₂
    · rw [max_eq_right h₂]
      linarith
    · rw [max_eq_left h₂]
      linarith
  · rw [max_eq_left h₁]
    rcases le_total (0:ℝ) (2*f-r) with h₂|h₂
    · rw [max_eq_right h₂]
      linarith
    · rw [max_eq_left h₂]
      linarith

theorem two_right_small (a : twoRightData x y z t u w p e q l r n f h s E)
    (hr : r ≤ 0.037) :
    E+7/128+max 0 (0.5-2*s)/4+f/2 ≤ -0.0008 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  rcases le_total (0:ℝ) (0.5-2*s) with h₁|h₁
  · rw [max_eq_right h₁]
    linarith
  · rw [max_eq_left h₁]
    linarith

theorem two_right_choose_smaller {b : ℝ} (hb : r ≤ b) (hs : b+r ≤ 0.0625) :
    r ≤ 0.03125 := by linarith

end GoldbachCollab.MajorBridge
end
