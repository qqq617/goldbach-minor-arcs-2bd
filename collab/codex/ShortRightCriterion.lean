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


theorem src_square (n s f h q : ℝ)
    (hf : f = n+s-q) (hh : h = n+s+q-1)
    (ha : n+s < 2/3) (hq : q ≤ 0.5625) :
    1+f+h = 2*n+2*s ∧ f+2*h-n-s < -0.1 := by
  constructor <;> linarith

theorem src_count (n s : ℝ) :
    (2*n+s + (2*n+3*s)) / 2 = 2*n+2*s := by ring

theorem src_bands (n s q b : ℝ) :
    n+6*s+q-2+max 0 ((1:ℝ)/2-3*s)+max 0 (2*n+s-1) ≤ -b ↔
    n+6*s+q+b ≤ 2 ∧ n+3*s+q+b ≤ 3/2 ∧
    3*n+7*s+q+b ≤ 3 ∧ 3*n+4*s+q+b ≤ 5/2 := by
  simp only [max_def]
  split_ifs <;> constructor
  all_goals
    intro hx
    first | (refine ⟨?_,?_,?_,?_⟩ <;> linarith) | linarith

theorem src_interval (n s q : ℝ)
    (n₀ : 0.435 ≤ n) (n₁ : n ≤ 0.436)
    (s₀ : 0.13 ≤ s) (s₁ : s ≤ 0.15)
    (q₀ : 0.5615 ≤ q) (q₁ : q ≤ 0.5625) :
    let f := n+s-q
    let h := n+s+q-1
    0.0025 ≤ f ∧ f ≤ 0.0245 ∧ n+s ≤ 0.586 ∧ 7*s/25+0.00015 ≤ h ∧
    n+q ≤ 0.9985 ∧ 1 ≤ 2*n+s ∧
    n+6*s+q-2+max 0 ((1:ℝ)/2-3*s)+max 0 (2*n+s-1) ≤ -0.0295 := by
  dsimp
  rw [max_eq_right (by linarith : (0:ℝ) ≤ 1/2-3*s),
    max_eq_right (by linarith : (0:ℝ) ≤ 2*n+s-1)]
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem src_cost_one :
    (0.41:ℝ)+6*0.2+0.5625-2+max 0 ((1:ℝ)/2-3*0.2)+max 0 (2*0.41+0.2-1)
    = 2*0.09625 := by norm_num

theorem src_cost_two :
    (0.423:ℝ)+6*0.207+0.5625-2+max 0 ((1:ℝ)/2-3*0.207)+max 0 (2*0.423+0.207-1)
    = 2*0.14025 := by norm_num

end GoldbachCollab.MajorBridge
end
