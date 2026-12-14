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


theorem srt_residue_change (c d a u i s y : ℤ)
    (hd : d = c*u + a*y) (hu : u*s-1 = a*i) :
    d*s-c = a*(c*i+y*s) := by
  rw [hd]
  linear_combination c * hu

theorem srt_reciprocal (d c a u y i j : ℤ)
    (hd : d = c*u + a*y) (hi : d*i-1 = c*j) :
    y*(a*i)-1 = c*(j-u*i) := by
  rw [hd] at hi
  linear_combination hi

theorem srt_scale (s f h a : ℝ) (s₀ : 0.27 ≤ s) (s₁ : s ≤ 0.31)
    (f₁ : f ≤ 0.045) (h₀ : 2*s/5 ≤ h) (h₁ : h ≤ 3*s/5)
    (a₁ : 7*a ≤ 2*s/5) :
    a < 0.06*s ∧ a+(1+f)/2-2*s ≤ -0.002 ∧
    a+7/32*(s+h)-h < -0.009 ∧
    f+7/64+h/2-s ≤ -0.034 ∧ 2*f+h-s ≤ -0.018 ∧
    2*h < 0.38 ∧ f+h < s ∧ a < h := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem srt_short (s h a : ℝ) (s₀ : 0.27 ≤ s) (h₁ : h ≤ 3*s/5)
    (a₁ : 7*a ≤ 2*s/5) :
    7/32*s-25/32*(s-h) < -0.025 ∧
    3*a-25/32*(s-h) < -0.038 ∧ a < 7/32*s := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem srt_large (s h a v z : ℝ)
    (hv : v ≤ h) (hv₀ : 0 ≤ v) (hz : 0 ≤ z) (hl : a+h ≤ 2*v) :
    s+(s-h)+v ≤ 2*s ∧ 7/32*z-z-v ≤ 0 ∧
    7/32*z+a+h-2*z-2*v ≤ 0 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem srt_cost (a s q f h : ℝ) (hh : h = 2*q+f-1) :
    (17/4+7/64)*a + s/4 - h + (f-a) =
          (13/4+7/64)*a + s/4 - (2*q-1) := by
  rw [hh]; ring

theorem srt_ratio (n q s f h a g : ℝ)
    (hn : f = n-q) (hh : h = n+q-1) (hg : g ≤ f-a) :
    (n-a) + (2*s-a) + (a+s)/2 + h + 7/64*(f-a-g)
      - (2*n+s-g-2*a) ≤ n+3*s/2-1-a/2 := by
  linarith

end GoldbachCollab.MajorBridge
end
