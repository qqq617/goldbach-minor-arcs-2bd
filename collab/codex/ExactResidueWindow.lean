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


theorem erw_intersection (n s q a m : ℝ)
    (ha : 2*n+3*s-2+m ≤ a) (hf : a+m ≤ n-q) :
    n+3*s+q+2*m ≤ 2 := by
  linarith

theorem erw_construction (n s q : ℝ)
    (n₀ : 0.5769 ≤ n) (n₁ : n ≤ 0.5771)
    (s₀ : 0.2867 ≤ s) (s₁ : s ≤ 0.2872)
    (q₀ : 0.5618 ≤ q) (q₁ : q ≤ 0.5625)
    (he : n+3*s+q ≤ 1.9998) :
    let a := 2*n+3*s-2+0.0001
    let f := n-q
    let h := n+q-1
    0.0001 ≤ a ∧ a+0.0001 ≤ f ∧ f ≤ 0.045 ∧
    2*s/5 ≤ h ∧ h ≤ 3*s/5 ∧ 7*a+0.0001 ≤ 2*s/5 ∧
    (13/4+7/64)*a+s/4+0.0001 ≤ 2*q-1 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem erw_floor (n s q a : ℝ) (ha : a < n-q) :
    (n+3*s+q-2)/2 < n+3*s/2-1-a/2 := by
  linarith

theorem erw_critical (a : ℝ) (ha : a < 0.577-0.5625) :
    1/4000 < 0.577+3*0.287/2-1-a/2 := by
  linarith

theorem erw_box (s w q a : ℝ)
    (s₀ : 0.28695 ≤ s) (w₀ : 0.28995 ≤ w)
    (q₀ : 0.5624 ≤ q) (ha : a < s+w-q) :
    0.000075 < s+w+3*s/2-1-a/2 := by
  linarith

theorem erw_old_cost (s n q a : ℝ)
    (s₀ : 0.286130 ≤ s) (n₀ : 0.575160 ≤ n)
    (q₁ : q ≤ 0.557192) (ha : 2*n+3*s-2+0.0001 ≤ a) :
    let t := (7/64:ℝ)
    let h := n+q-1
    let f := n-q
    0.0016 < t*(a+h)+(1-t)*((17/4+t)*a+s/4-h)+(1-3*t)*(f-a) := by
  dsimp
  linarith

end GoldbachCollab.MajorBridge
end
