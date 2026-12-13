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


/-! Logarithms of the length bounds in notes 342 and 343. -/
variable {s r x w y l u : ℝ}

theorem mixed_inverse_conductor {a c cp : ℝ}
    (ha : 0 ≤ a) (hc : a ≤ c) (ht : cp ≤ max c (2*a)) :
    cp-c ≤ a := by
  rcases le_total c (2*a) with h|h
  · rw [max_eq_right h] at ht
    linarith
  · rw [max_eq_left h] at ht
    linarith

theorem mixed_inverse_twist {b a e cp c : ℝ}
    (hb : 0 ≤ b) (ha : b ≤ a) (he : e ≤ 2*a) (ht : cp-c ≤ a) :
    b+(7/32)*e+cp-c-2*a ≤ b/2 := by linarith

theorem mixed_inverse_collision {a b y u r s : ℝ} (hg : 0 ≤ a) (hb : a ≤ b) :
    max 0 (s+b+u-a-y)+max 0 (a+u+r-s) ≤ b+max 0 (s+u-y)+max 0 (u+r-s) := by
  have h₁ : max 0 (s+b+u-a-y) ≤ b-a+max 0 (s+u-y) := by
    apply max_le <;> linarith [le_max_left (0:ℝ) (s+u-y), le_max_right (0:ℝ) (s+u-y)]
  have h₂ : max 0 (a+u+r-s) ≤ a+max 0 (u+r-s) := by
    apply max_le <;> linarith [le_max_left (0:ℝ) (u+r-s), le_max_right (0:ℝ) (u+r-s)]
  linarith

def inverseFourthData (s r x y w l : ℝ) : Prop :=
  0 ≤ s ∧ s/4 ≤ r ∧ r ≤ x ∧ x ≤ s/2 ∧ x ≤ r+s/4 ∧
  s ≤ y ∧ y ≤ s+x ∧ w=max (s+2*(x-r)) (3*s/7+2*x) ∧ l=2*y-s-w

theorem inverse_fourth_lengths (a : inverseFourthData s r x y w l) :
    s ≤ w ∧ w ≤ s/2+2*x ∧ l ≤ 2*r ∧ l ≤ 4*s/7 ∧
    x ≤ 2*x-s/7 ∧ l+2*x-s/7 ≤ w ∧ s+3*x+s/7 ≤ 2*w ∧
    9*s/7+6*x ≤ 3*w ∧ 5*x+s/7 ≤ 2*w := by
  obtain ⟨_,_,_,_,_,_,_, hw, _⟩ := a
  rw [hw] at *
  have ha := le_max_left (s+2*(x-r)) (3*s/7+2*x)
  have hb := le_max_right (s+2*(x-r)) (3*s/7+2*x)
  repeat' apply And.intro
  all_goals first | linarith | apply max_le <;> linarith

theorem inverse_fourth_large (a : inverseFourthData s r x y w l)
    (hu : 2*s/7 ≤ u) :
    l+r ≤ w ∧ l+w-2*u ≤ w := by
  obtain ⟨_,_,_,_,h₁,h₂,_,_,_⟩ := inverse_fourth_lengths a
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := a
  constructor <;> linarith

theorem inverse_fourth_middle (a : inverseFourthData s r x y w l)
    (hu : s/7 ≤ u) (hv : u ≤ 2*s/7) :
    u+r ≤ s ∧ l+x ≤ w ∧ l+2*x-u ≤ w ∧ l+2*x+s-y ≤ w ∧
    l+2*x+w-y-2*u ≤ w ∧ l+2*x+s+w-2*y-u ≤ w := by
  obtain ⟨_,_,_,_,_,_,_,hw,_⟩ := a
  have ha : s+2*(x-r) ≤ w := le_trans (le_max_left _ _) hw.ge
  have hb : 3*s/7+2*x ≤ w := le_trans (le_max_right _ _) hw.ge
  repeat' apply And.intro
  all_goals linarith

theorem inverse_fourth_small (a : inverseFourthData s r x y w l)
    (hu : 0 ≤ u) (hv : u ≤ s/7) :
    l+2*x-s/7 ≤ w ∧ 2*x+y-s-r ≤ w ∧ 4*x-s ≤ w ∧
    y+4*x+u-s-w ≤ w ∧ s+6*x+2*u-2*w ≤ w := by
  obtain ⟨_,_,_,_,_,_,h₁,h₂,h₃⟩ := inverse_fourth_lengths a
  obtain ⟨_,_,_,_,_,_,_,hw,_⟩ := a
  have ha : s+2*(x-r) ≤ w := le_trans (le_max_left _ _) hw.ge
  have hb : 3*s/7+2*x ≤ w := le_trans (le_max_right _ _) hw.ge
  repeat' apply And.intro
  all_goals linarith

theorem inverse_fourth_poles (a : inverseFourthData s r x y w l) :
    l+w-2*r ≤ w ∧ l+2*x-r ≤ w ∧ l+2*x+w-r-y ≤ w ∧ 3*x-r ≤ w := by
  obtain ⟨_,_,_,_,_,_,_,hw,_⟩ := a
  have ha : s+2*(x-r) ≤ w := le_trans (le_max_left _ _) hw.ge
  have hb : 3*s/7+2*x ≤ w := le_trans (le_max_right _ _) hw.ge
  repeat' apply And.intro
  all_goals linarith

theorem inverse_fourth_old {d b q t : ℝ}
    (hs : 0 ≤ s) (ht : s ≤ t) (ht' : t ≤ s+x) (hr : r ≤ x) (hx : x ≤ s/2)
    (hn : s/2 ≤ d) (hq : d ≤ q) (hb : 0 ≤ b) (hd : b ≤ d) :
    -q + max 0 (s+d-b-t)+max 0 (r+b-s)+max 0 (t+q-s-d) ≤ 0 := by
  rcases le_total (0:ℝ) (s+d-b-t) with h|h
  · rw [max_eq_right h]
    rcases le_total (0:ℝ) (r+b-s) with k|k
    · rw [max_eq_right k]
      rcases le_total (0:ℝ) (t+q-s-d) with m|m
      · rw [max_eq_right m]
        linarith
      · rw [max_eq_left m]
        linarith
    · rw [max_eq_left k]
      rcases le_total (0:ℝ) (t+q-s-d) with m|m
      · rw [max_eq_right m]
        linarith
      · rw [max_eq_left m]
        linarith
  · rw [max_eq_left h]
    rcases le_total (0:ℝ) (r+b-s) with k|k
    · rw [max_eq_right k]
      rcases le_total (0:ℝ) (t+q-s-d) with m|m
      · rw [max_eq_right m]
        linarith
      · rw [max_eq_left m]
        linarith
    · rw [max_eq_left k]
      rcases le_total (0:ℝ) (t+q-s-d) with m|m
      · rw [max_eq_right m]
        linarith
      · rw [max_eq_left m]
        linarith

end GoldbachCollab.MajorBridge
end
