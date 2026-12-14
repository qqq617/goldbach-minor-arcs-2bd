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


theorem orpr_split (y u b e : ℝ)
    (hy : 25995/100000 ≤ y) (hy' : y ≤ 26005/100000)
    (hu : 1497/10000 ≤ u) (hu' : u ≤ 1527/10000)
    (hb : b ≤ 1/2) (he : e ≤ 625/10000) :
    4475/100000 ≤ y-u-e ∧
    2*y+(b-u)+2*(b+e)-2 ≤ -46/10000 ∧
    y+3*(b-u)+3*(b+e)-3 ≤ -155/100000 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem orpr_bottom (x y d q f h : ℝ)
    (hx : 14995/100000 ≤ x) (hx' : x ≤ 15005/100000)
    (hy : 25995/100000 ≤ y) (hy' : y ≤ 26005/100000)
    (hd : 1972/10000 ≤ d) (hd' : d ≤ 2003/10000)
    (hq : 5624/10000 ≤ q) (hq' : q ≤ 5625/10000)
    (hf : f=x+y+d-q) (hh : h=2*q+f-1) :
    446/10000 ≤ f ∧ f ≤ 48/1000 ∧ 1694/10000 ≤ h ∧ h ≤ 173/1000 ∧
    q+f+18/1000 < 2/3 ∧ q+f+3*y/2=x+5*y/2+d := by
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem orpr_amp (y q f h a : ℝ)
    (hy : 25995/100000 ≤ y) (hy' : y ≤ 26005/100000)
    (hq : 5624/10000 ≤ q) (hq' : q ≤ 5625/10000)
    (hf : 446/10000 ≤ f) (hf' : f ≤ 48/1000)
    (hh : 1694/10000 ≤ h) (hh' : h ≤ 173/1000)
    (ha : a=18/1000) :
    2*a<f ∧ 8*a<y ∧ 4*a<h ∧ 7*y/25+a<h ∧ 23*a<9*(y-h) ∧
    3*a/2+y/4<2*q-1 ∧ 2*f+h-y-a<0 ∧ 2*h+a<q ∧
    5*f/4+2*h-q+1/4-y/2-a/4<0 ∧ 4*q+5*f+2*y-3<a := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem orpr_top (t e b d : ℝ) (ht : t ≤ 30005/100000)
    (he : e ≤ 625/10000) (hb : b ≤ 1/2) (hd : d ≤ 2003/10000) :
    t+(b+e)<1 ∧ 2*(t+e)+d<1 ∧ 2*(t+e)+(b+e)+2*d<2 ∧
    (t+e)+(b+e)+4*d+7/96+4*(1/4-d)/3 < 187/100 ∧
    t+e+d-(b+e)=t-(b-d) := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem orpr_cofactor (y v j q : ℝ) (hy : y ≤ 26005/100000)
    (hv : v ≤ 3028/10000) (hj : j ≤ 29/10000)
    (hq : q ≤ 5625/10000) :
    2*y+(v+j)+2*q-2<0 ∧ y+3*(v+j)+3*q-3<0 := by
  constructor <;> linarith

theorem orpr_interval (x y t b d j z : ℝ)
    (hx' : x ≤ 15005/100000)
    (hy' : y ≤ 26005/100000) (ht : 29995/100000 ≤ t)
    (hb : b ≤ 1/2) (hz : z ≤ 1/100000)
    (hl : 1-x-5*y/2-z < d) (hr : d < b-t+z)
    (hj : y+(b-d)+j < b+625/10000+z) :
    199815/1000000 < d ∧ d < 20006/100000 ∧
    j < 262/100000 ∧ x+5*y/2+b-t>1-2*z := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem orpr_marked (a b d w z : ℝ)
    (ha : |a|≤z) (hb : |b|≤z)
    (hd : |w-(-d+a+b)|≤z) : |w+d|≤3*z := by
  rw [abs_le] at *
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
