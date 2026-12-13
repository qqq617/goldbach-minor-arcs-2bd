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

theorem sp14284_low (x q : ℝ) (hx : x ≤ 0.14284) (hq : q ≤ 0.53475) :
    6*x+2*q+7/96 ≤ 1.9997 := by linarith

theorem sp14284_scales (x p e : ℝ)
    (hx : 0.13938 ≤ x) (hx' : x ≤ 0.14284)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hq : 0.53475 ≤ p+e) :
    let h := x+2*p+e-1
    let r := 2*x-h
    let f := x-e
    x-e ≥ 0.07688 ∧ p ≥ 0.47225 ∧ f ≤ r ∧ r ≤ x-0.007 ∧
       7*x+e-1 ≥ 0.01041 ∧ 7/32*(h+2*x)-h ≤ -0.05 ∧
       2*h-p ≤ -0.089 ∧ f+h ≤ 2*x := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem sp14284_common (x p e g : ℝ) (hx : x ≤ 0.14284)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hg : 0 ≤ g) (hg' : g ≤ x-e) :
    let h := x+2*p+e-1
    let a := 3*x+p+e-1
    let t : ℝ := 7/64
    a+t-x+(h-x)/2+t*(x-e-g) ≤ -0.0024 ∧
    a+t+g-2*x+h/2+t*(x-e-g) ≤ -0.00227 := by
  dsimp
  constructor <;> linarith

theorem sp14284_distinct (x p e g : ℝ) (hx : x ≤ 0.14284)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hg : 0 ≤ g) (hg' : g ≤ x-e)
    (hw : 7*x+0.0001 ≤ 2*p+e/2) :
    let r := x+1-2*p-e
    let a := 3*x+p+e-1
    2*a+7/32*(x-e-g) ≤ -0.000385 ∧ 2*a+r-x/2 ≤ -0.00904 ∧
    2*a+2*r+g/2-3*x/2 ≤ -0.0001 ∧ 2*a+g+r-x ≤ -0.00012 := by
  dsimp
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem sp14284_refined (x p e : ℝ) (hp : p ≤ 0.5) :
    let r := x+1-2*p-e
    let a := 3*x+p+e-1
    2*a+2*r+(x-e)/2-3*x/2=7*x-2*p-e/2 ∧
    2*a+(x-e)+r-x=7*x-1 ∧ 7*x-1 ≤ 7*x-2*p := by
  dsimp
  refine ⟨?_,?_,?_⟩ <;> linarith

#print axioms sp14284_low
#print axioms sp14284_scales
#print axioms sp14284_common
#print axioms sp14284_distinct
#print axioms sp14284_refined

end GoldbachCollab.MajorBridge
end
