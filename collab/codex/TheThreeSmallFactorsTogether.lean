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


theorem tstf_min (x u w b : ℝ) :
    b < min x (min u w) ↔ b<x ∧ b<u ∧ b<w := by
  simp

theorem tstf_gap (x y t p a r m d z : ℝ)
    (l : 1-m-5*y/2-z<d-a)
    (h : d+r<p-(x+t-m)+z) :
    2*(x-m)+a+r < x+5*y/2+p-t-1+2*z := by
  linarith

theorem tstf_total (x y t p a r c m q d z : ℝ)
    (h : d+r<p-(x+t-m)+z)
    (k : y+(p-d)+a+c<q+z) :
    x-m+a+r+c < q-y-t+2*z := by linarith

theorem tstf_window (x y t p a r d m z : ℝ) :
    1-m-5*y/2-z<d-a ∧ d+r<p-(x+t-m)+z ↔
    max (1-5*y/2-d+a-z) (x+t+d+r-p-z)<m := by
  rw [max_lt_iff]
  constructor <;> rintro ⟨h,k⟩ <;> constructor <;> linarith

theorem tstf_ends (x y t p a r z u w m : ℝ)
    (hx : 14995/100000 ≤ x) (hy : y≤26005/100000)
    (ht : 29995/100000 ≤ t) (ht' : t ≤ 30005/100000)
    (hp : p ≤ 1/2) (hz : z ≤ 1/100000)
    (ha : 0≤a) (hr : 0≤r)
    (hm : m≤u) (hw : m≤w) (hs : u+w=t)
    (h : 2*(x-m)+a+r < x+5*y/2+p-t-1+2*z) :
    1498775/10000000<u ∧ u<1501225/10000000 ∧
    1498775/10000000<w ∧ w<1501225/10000000 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem tstf_width (x y t p a r d z : ℝ) :
    t-2*max (1-5*y/2-d+a-z) (x+t+d+r-p-z) ≤
       5*y/2+p-1-x-a-r+2*z := by
  have h := le_max_left (1-5*y/2-d+a-z) (x+t+d+r-p-z)
  have k := le_max_right (1-5*y/2-d+a-z) (x+t+d+r-p-z)
  linarith

theorem tstf_left (m y d a q : ℝ)
    (hm : 1484/10000 ≤ m) (hm' : m ≤ 15005/100000)
    (hy : 25995/100000 ≤ y) (hy' : y ≤ 26005/100000)
    (hd : 1972/10000 ≤ d) (hd' : d ≤ 2003/10000)
    (ha : 0≤a) (ha' : a ≤ 3/1000)
    (hq : 5624/10000 ≤ q) (hq' : q ≤ 5625/10000) :
    4005/100000 ≤ m+y+d-a-q ∧ m+y+d-a-q ≤ 48/1000 ∧
    16495/100000 ≤ m+y+d-a+q-1 ∧ m+y+d-a+q-1 ≤ 173/1000 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem tstf_right (x t m d r e p : ℝ)
    (hx : x≤15005/100000) (ht : t≤30005/100000)
    (hm : 1484/10000 ≤ m) (hd : d≤2003/10000) (hr : r≤3/1000)
    (he : e≤625/10000) (hp : p≤1/2) :
    x+t-m+e ≤ 3642/10000 ∧ 2*(x+t-m+e)+d+r < 1 ∧
    2*(x+t-m+e)+p+e+2*(d+r) < 2 ∧
    x+t-m+e+p+e+4*(d+r)+7/96+4*(1/4-d-r)/3 < 188/100 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
