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


theorem laroc_swap (d p r w : ℤ) : d*p*(r*w) = d*w*(p*r) := by ring

theorem laroc_classes (d p u l g a : ℤ) (he : u-d*p=l*a*g) :
    a*g ∣ u-d*p := by
  refine ⟨l, ?_⟩
  rw [he]
  ring

theorem laroc_first (n r c d s z : ℝ) (hc : c=n*r/z)
    (hd : d=c/s) (hs : 0<s) (hz : 0<z) :
    c*d*s*z^2=n^2*r^2 := by
  rw [hd,hc]
  field_simp

theorem laroc_norm (d s g : ℝ) (hd : 0<d) (hs : 0<s) (hg : 0<g) :
    g*(d*s)*d*(d^2*s^3/g)=(d*s)^4 := by field_simp

theorem laroc_edges (x t o b e : ℝ)
    (hx : 14995/100000 ≤ x) (hx' : x ≤ 15005/100000)
    (ht : 29995/100000 ≤ t) (ht' : t ≤ 30005/100000)
    (ho : 5810/100000 ≤ o) (ho' : o ≤ 6030/100000)
    (hb : 49995/100000 ≤ b) (hb' : b ≤ 1/2)
    (he : 6245/100000 ≤ e) (he' : e ≤ 625/10000) :
    20805/100000 ≤ x+o ∧ x+o ≤ 21035/100000 ∧
    800/100000 ≤ x+t+o-b ∧ x+t+o-b ≤ 1045/100000 ∧
    13285/100000 ≤ x+t+o+b+2*e-1 ∧ x+t+o+b+2*e-1 ≤ 13540/100000 ∧
    x+t+o+e ≤ 57290/100000 := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem laroc_range (x t o b e : ℝ)
    (hx' : x ≤ 15005/100000)
    (ht' : t ≤ 30005/100000)
    (ho' : o ≤ 6030/100000)
    (hb : 49995/100000 ≤ b) (hb' : b ≤ 1/2)
    (he' : e ≤ 625/10000)
    (f h : ℝ) (hf : f=x+t+o-b) (hh : h=2*(b+e)+f-1) :
    x-2*f ≥ 12915/100000 ∧ o-f ≥ 4985/100000 ∧
    2*f+h-(x+o) ≤ -5410/100000 ∧ 2*h-b-e ≤ -29170/100000 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem laroc_spectral (x t o b e : ℝ)
    (hx' : x ≤ 15005/100000) (ht' : t ≤ 30005/100000)
    (ho' : o ≤ 6030/100000)
    (hb' : b ≤ 1/2)
    (he' : e ≤ 625/10000)
    (f h : ℝ) (hf : f=x+t+o-b) (hh : h=2*(b+e)+f-1) :
    b+e+f+3*(x+o)/2-1+h/2 ≤ -43875/1000000 ∧
    b+e+5*f/4+(x+o)/2-3/4+h/2 ≤ -1625/1000000 := by
  constructor <;> linarith

theorem laroc_short (s h : ℝ) (hs : s ≤ 21035/100000)
    (hh : 13285/100000 ≤ h) : 7*s < 25*h := by linarith

end GoldbachCollab.MajorBridge
end
