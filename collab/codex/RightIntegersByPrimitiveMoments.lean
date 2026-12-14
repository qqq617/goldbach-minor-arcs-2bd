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


theorem ripm_auto (n w q h : ℝ)
    (hh : h=n+w+q-1) (hq : 529/1000≤q) (hf : 0<n+w-q)
    (ha : 2*h<w) (hb : 3*h<2*n) :
    5*(n+w)<7*(1-q) ∧ n+w<2/3 ∧ n+w-q<1336/10000 ∧
    n+w-q<h ∧ h<w ∧ h<n := by
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem ripm_drop (c s h a : ℝ) (ha : 1≤a) (hh : 0≤h) (hs : 0≤s) :
    (c^2+(s/a)^3*h)*(s/a*h)^2 ≤ (c^2+s^3*h)*(s*h)^2 := by
  have ha0 : 0<a := by linarith
  have u := div_le_self hs ha
  have hp : 0≤s/a := by positivity
  gcongr

theorem ripm_trade (n s h b : ℝ)
    (hn : 0<n) (hs : 0<s) (hb : 0<b) :
    (n^2*s/b)^3*((n*s)^2/b+b*s^3*h)*(s*h)^2/(n^2*s^2)^4 =
      h^2/(b^4*s)+h^3/(b^2*n^2) := by field_simp

theorem ripm_short (x y d q : ℝ)
    (hx : 151/1000 ≤ x) (hx' : x ≤ 16/100)
    (hy : y ≤ 268/1000) (hd : x-5/10000≤d)
    (hd' : d ≤ 2*y-3749/10000)
    (hq : 561/1000 ≤ q) (hq' : q ≤ 5625/10000) :
    15/100000 ≤ x+y+d-q ∧ x+y+d-q ≤ 281/10000 := by
  constructor <;> linarith

theorem ripm_old (y f q : ℝ) (hy : 258/1000 ≤ y) (hy' : y ≤ 268/1000)
    (hf : f ≤ 281/10000) (hq : q ≤ 5625/10000) :
    3*f+2*q-y ≤ 9998/10000 ∧
    q+5*f/4+y/2 ≤ 7498/10000 ∧ q+f+3*y/2 ≤ 9998/10000 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem ripm_y (y d p e : ℝ)
    (hd : 1505/10000≤d) (hd' : d ≤ y-e-1/10000)
    (hs : 2*y-3749/10000≤d)
    (hp : p≤1/2) (he : e≤625/10000) :
    1/10000 ≤ y-e-d ∧ 2*y+p-d+2*(p+e)-2 ≤ -(1:ℝ)/10000 ∧
    y+3*(p-d)+3*(p+e)-3 ≤ -(13:ℝ)/10000 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem ripm_z (y z t d p e : ℝ)
    (hy : 258/1000 ≤ y) (hz : 28/100 ≤ z) (hz' : z ≤ 29/100)
    (ht : 286/1000 ≤ t) (hw : 2*z-y ≤ 312/1000)
    (hd : y-e-1/10000 ≤ d) (hd' : d ≤ p-t+15/100000)
    (hp : p ≤ 1/2) (he : e ≤ 625/10000) :
    335/100000 ≤ z-e-d ∧ 2*z+p-d+2*(p+e)-2 ≤ -(4:ℝ)/10000 ∧
    z+3*(p-d)+3*(p+e)-3 ≤ -(1:ℝ)/10 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem ripm_high (t d p e : ℝ) (ht : t ≤ 303/1000)
    (hd : p-t+15/100000 ≤ d) (hd' : d ≤ p/2)
    (hp : p ≤ 1/2) (he : e ≤ 625/10000) :
    d ≤ 1/4 ∧ t+e+d ≥ p+e+15/100000 ∧
    2*(t+e)+d ≤ 9998/10000 ∧ t+e+p+e ≤ 995/1000 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
