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


theorem tirc_separate (x y t b q d v a r j z : ℝ)
    (hv : v=b-d)
    (hl : 1-x-5*y/2-z<d-a)
    (hr : d+r<b-t+z)
    (hc : y+v+a+j<q+z) :
    a+r<x+5*y/2+b-t-1+2*z ∧ a+r+j<q-y-t+2*z := by
  constructor <;> linarith

theorem tirc_ranges (x y t b q z : ℝ)
    (hx : x ≤ 15005/100000) (hy : y ≥ 25995/100000)
    (hy' : y ≤ 26005/100000) (ht : t ≥ 29995/100000)
    (hb : b≤1/2) (hq : q≤5625/10000) (hz : z ≤ 1/100000) :
    x+5*y/2+b-t-1+2*z ≤ 245/1000000 ∧
    q-y-t+2*z ≤ 262/100000 ∧ y+t-2*z ≥ 55988/100000 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem tirc_box (a r j : ℝ) (ha : a≤25/100000) (hr : r≤25/100000)
    (hj : j≤263/100000) :
    a+r ≤ 5/10000 ∧ a+r+j ≤ 313/100000 := by
  constructor <;> linarith

theorem tirc_extra (y t q a : ℝ)
    (hy : 25995/100000 ≤ y) (hy' : y ≤ 26005/100000)
    (ht : 29995/100000 ≤ t) (ht' : t ≤ 30005/100000)
    (hq : 5624/10000 ≤ q) (hq' : q ≤ 5625/10000)
    (ha : 3/1000 ≤ a) (ha' : a ≤ 3/100) :
    4/10000 ≤ y+t+a-q ∧ y+t+a-q ≤ 277/10000 := by
  constructor <;> linarith

theorem tirc_move_left (x y d q a f : ℝ)
    (hx : 14995/100000 ≤ x) (hx' : x ≤ 15005/100000)
    (hy : 25995/100000 ≤ y) (hy' : y ≤ 26005/100000)
    (hd : 1972/10000 ≤ d) (hd' : d ≤ 2003/10000)
    (hq : 5624/10000 ≤ q) (hq' : q ≤ 5625/10000)
    (ha : 0≤a) (ha' : a ≤ 3/1000) (hf : f=x+y+d-a-q) :
    416/10000 ≤ f ∧ f ≤ 48/1000 ∧
    1664/10000 ≤ 2*q+f-1 ∧ 2*q+f-1 ≤ 173/1000 ∧
    q+f+3*y/2=x+5*y/2+d-a := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem tirc_move_right (t e b d r : ℝ) (ht : t ≤ 30005/100000)
    (he : e ≤ 625/10000) (hb : b ≤ 1/2) (hd : d ≤ 2003/10000)
    (hr : r ≤ 3/1000) :
    t+b+e<1 ∧ 2*(t+e)+d+r<1 ∧ 2*(t+e)+(b+e)+2*(d+r)<2 ∧
    t+e+(b+e)+4*(d+r)+7/96+4*(1/4-d-r)/3 < 188/100 ∧
    t+e+d+r-(b+e)=t-(b-d-r) := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem tirc_moving_pair (y v a j q : ℝ) (hy : y ≤ 26005/100000)
    (hv : v ≤ 3028/10000) (ha : a+j ≤ 3/1000)
    (hq : q ≤ 5625/10000) :
    2*y+(v+a+j)+2*q-2<0 ∧ y+3*(v+a+j)+3*q-3<0 := by
  constructor <;> linarith

theorem tirc_signed (p q r s : ℝ) :
    (p+q+r)-2*q-2*r-s/2=(p-q-r)-s/2 := by ring

end GoldbachCollab.MajorBridge
end
