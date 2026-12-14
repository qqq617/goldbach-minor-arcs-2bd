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


/- Logarithmic lengths.  s is log S, v=s-b, a=log κ, z=log(J*/J).
   The coefficients 7 and 25 implement 2θ and 1−2θ in units of 1/32. -/

theorem aq_reduce_multiple (w v k u x : ℤ)
    (h : (k*v)*x ≡ 1 [ZMOD w]) :
    v*(k*x) ≡ 1 [ZMOD w] ∧
    (u*k)*x ≡ u*(k*x) [ZMOD w] := by
  constructor
  · rwa [show v*(k*x) = k*v*x by ring]
  · rw [mul_assoc]

theorem aq_reduced_fractions (w x t y a c : ℤ)
    (h : w*a+x*c = 1) (hxy : t*x=w*y) : w ∣ t := by
  refine ⟨t*a+y*c, ?_⟩
  linear_combination -t*h + c*hxy

theorem aq_lift_splitting (a g v z : ℝ)
    (hz : 0 ≤ z) :
    min (-32*z) (max (-32*z-32*g) (32*a-32*v)) + 7*z ≤
    max (-32*g) (25*(a-v)) := by
  rcases le_total (-32*z-32*g) (32*a-32*v) with h|h
  · rw [max_eq_right h]
    apply le_trans _ (le_max_right _ _)
    rcases le_total (-32*z) (32*a-32*v) with hh|hh
    · rw [min_eq_left hh]; linarith
    · rw [min_eq_right hh]; linarith
  · rw [max_eq_left h]
    apply le_trans _ (le_max_left _ _)
    linarith [min_le_right (-32*z) (-32*z-32*g)]

theorem aq_difference_column (a d h s : ℝ)
    (ha : 0 ≤ a) (hd : 0 ≤ d) (hle : d ≤ h+s-a)
    (hh : 7*s ≤ 25*h) :
    max (7*d-32*h) (7*d-32*max d a) ≤ 0 := by
  refine max_le ?_ ?_
  · linarith
  · linarith [le_max_left d a]

theorem aq_absorb_sparse_index (a b d h s f g : ℝ)
    (hb : 0 ≤ b) (ha : a ≤ s-b) (hd : d ≤ h+s-a) (hh : h ≤ s)
    (hf : 32*f ≤ 25*h) (hg : g+b ≤ f) :
    25*(a-(s-b)) + max (7*d-32*h) (7*d-32*max d a) ≤ -32*g := by
  rw [add_max]
  refine max_le ?_ ?_
  · linarith
  · linarith [le_max_left d a,le_max_right d a]

theorem aq_pair_of_columns (a b d h s f g z : ℝ)
    (hb : 0 ≤ b) (ha : a ≤ s-b) (hal : 0 ≤ a) (hl : 0 ≤ d)
    (hd : d ≤ h+s-a) (hh : h ≤ s) (hf : 32*f ≤ 25*h)
    (hg : g+b ≤ f) (hz : 0 ≤ z) (h0 : 7*s ≤ 25*h) :
    min (-32*z) (max (-32*z-32*g) (32*a-32*(s-b))) + 7*z +
    max (7*d-32*h) (7*d-32*max d a) ≤ -32*g := by
  have hh1 := aq_lift_splitting a g (s-b) z hz
  have hh2 := aq_difference_column a d h s hal hl hd h0
  have hh3 := aq_absorb_sparse_index a b d h s f g hb ha hd hh hf hg
  rcases le_total (-32*g) (25*(a-(s-b))) with hh4|hh4
  · rw [max_eq_right hh4] at hh1
    linarith
  · rw [max_eq_left hh4] at hh1
    linarith

theorem aq_level_recombination (n s b m g h : ℝ) :
    (3*s-b-m)+(n+s-m/2)+(g+s-b-g)/2+h+m/2+(m+b)/2-(2*n+3*s) =
        h+3*s/2-n-b-m/2 := by ring

theorem aq_small_quotient (g f : ℝ) (hg : g ≤ f) :
    (g-f) + 7/64*(f-g) ≤ 0 := by linarith

theorem aq_automatic (f h q : ℝ)
    (hf : f ≤ 133600) (hq : 529000 ≤ q) (hh : h = f+2*q-1000000) :
    32*f ≤ 25*h := by linarith

theorem aq_new_exponent (n s q : ℝ) :
    let f := n+s-q
    let h := n+s+q-1000000
    2*(h+3*s/2-n)+max 0 (500000-3*s)+max 0 (f+h-s) =
      5*s+2*q-2000000+max 0 (500000-3*s)+max 0 (2*n+s-1000000) := by
  dsimp
  rw [show n+s-q+(n+s+q-1000000)-s = 2*n+s-1000000 by ring]
  ring

end GoldbachCollab.MajorBridge
end
