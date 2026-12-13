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


theorem md_common (x r g : ℝ) (hg : g ≤ r) (hr : r ≤ x) :
    let b := (5*r+2*g-4*x)/3
    2*r+g-2*x ≤ b ∧ r+g/2-x ≤ max 0 b := by
  dsimp
  constructor
  · linarith
  · have h1 := le_max_right (0:ℝ) ((5*r+2*g-4*x)/3)
    have h2 := le_max_left (0:ℝ) ((5*r+2*g-4*x)/3)
    linarith

theorem md_crossover (x r g X : ℝ) (hg : g ≤ r) :
    let b := (5*r+2*g-4*x)/3
    let d := g+r-X
    min d (2*r+(X+g)/2-2*x) ≤ b ∧
      min d (r+X+g/2-2*x) ≤ max 0 b := by
  dsimp
  have h1 := le_max_right (0:ℝ) ((5*r+2*g-4*x)/3)
  have h2 := le_max_left (0:ℝ) ((5*r+2*g-4*x)/3)
  constructor
  · rcases le_total (g+r-X) (2*r+(X+g)/2-2*x) with h | h
    · rw [min_eq_left h]
      linarith
    · rw [min_eq_right h]
      linarith
  · rcases le_total (g+r-X) (r+X+g/2-2*x) with h | h
    · rw [min_eq_left h]
      linarith
    · rw [min_eq_right h]
      linarith

theorem md_scales (x p e : ℝ) (hx : 0.14284 ≤ x) (hu : x ≤ 0.14582)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hq : 0.529 ≤ p+e)
    (ha : 21*x + 0.0001 ≤ 1+4*p+e) :
    let h := x+2*p+e-1
    let f := x-e
    let r := 2*x-h
    0.07688 ≤ f ∧ f ≤ r ∧ r ≤ x-0.014 ∧ 1+f-8*x ≤ -0.028 ∧
    7/32*(h+2*x)-h ≤ -0.05 ∧ 2*h-p ≤ -0.083 ∧ f+h ≤ 2*x := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem md_threshold (x p e g : ℝ) (hu : x ≤ 0.14582)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hg : g ≤ x-e)
    (ha : 21*x + 0.0001 ≤ 1+4*p+e) :
    let r := x+1-2*p-e
    let a := 3*x+p+e-1
    2*a+(5*r+2*(x-e)-4*x)/3 = (21*x-1-4*p-e)/3 ∧
    2*a+max 0 ((5*r+2*g-4*x)/3) ≤ -1/30000 := by
  dsimp
  constructor
  · ring
  · rcases le_total (0:ℝ) ((5*(x+1-2*p-e)+2*g-4*x)/3) with h | h
    · rw [max_eq_right h]
      linarith
    · rw [max_eq_left h]
      linarith
end GoldbachCollab.MajorBridge
end
