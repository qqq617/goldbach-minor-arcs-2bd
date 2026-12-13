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


theorem ir_case_i (r w d : ℝ) (r1 : 2*r ≤ w)
    (d1 : d ≤ 200300)
    (hp : w ≤ 290050 ∨ (r ≤ 148400 ∧ d ≤ 198700)) :
    r+d ≤ 347100 := by
  rcases hp with h | ⟨h,h'⟩ <;> linarith

theorem ir_marker (r y d q f : ℝ) (hr : 133600 ≤ r)
    (hy : 259950 ≤ y) (hy' : y ≤ 260050) (hd : 197200 ≤ d)
    (h : r+d ≤ 347100) (hq : 562400 ≤ q) (hq' : q ≤ 562500)
    (hf : f=y+r+d-q) :
    150 ≤ f ∧ 3*f+2*q-y ≤ 999800 ∧ 4*q+5*f+2*y ≤ 2999200 ∧
    2*q+2*f+3*y ≤ 1999600 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem ir_right (x s p e d : ℝ)
    (hu : x+s ≤ 316500) (hl : 500150 ≤ x+s+d) (hp : p ≤ 500000)
    (he : e ≤ 62500) (hd : d ≤ 210300) :
    d ≤ 250000 ∧ x+s+e+d ≥ p+e+150 ∧ 2*(x+s+e)+d ≤ 999800 ∧
    x+s+e+(p+e) ≤ 995000 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem ir_tail_i (x s r w d : ℝ)
    (hx : 149950 ≤ x) (hx' : x ≤ 150050)
    (hr : 133600 ≤ r) (hr' : r ≤ 148400)
    (hw : 299950 ≤ w) (hw' : w ≤ 300050) (he : s+r=w)
    (hd : 198700 ≤ d) : x+s ≤ 316500 ∧ 500150 ≤ x+s+d := by
  constructor <;> linarith

theorem ir_tail_ii (x s r w d : ℝ)
    (hx : 155950 ≤ x) (hx' : x ≤ 156050)
    (hr : 133600 ≤ r) (hr' : r ≤ s)
    (hw : 286950 ≤ w) (hw' : w ≤ 290050) (he : s+r=w)
    (hd : 204200 ≤ d) : x+s ≤ 316500 ∧ 500150 ≤ x+s+d := by
  constructor <;> linarith

theorem ir_double_split (z t a b c : ℝ) (hz : a=0) (ht : c=0) :
    z*t-a-b+c = z*t-b := by rw [hz,ht]; ring

theorem ir_short_budget (d j u v m : ℝ) (h : j+d ≤ m)
    (h₁ : u ≤ d+v) : j+u ≤ m+v := by linarith

#print axioms ir_case_i
#print axioms ir_marker
#print axioms ir_right
#print axioms ir_tail_i
#print axioms ir_tail_ii
#print axioms ir_double_split
#print axioms ir_short_budget

end GoldbachCollab.MajorBridge
end
