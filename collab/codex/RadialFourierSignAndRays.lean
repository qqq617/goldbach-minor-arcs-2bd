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


theorem rfr_anti (x a : ℝ) :
    (2-2*x)*a-a = -((2*x-1)*a) := by ring

theorem rfr_line (x a : ℝ) :
    (1-2*x)*a-a = -2*x*a := by ring

theorem rfr_poisson (p r b : ℝ) (hr : 0<r)
    (eq : r*(-1+2*p) = -2*b) : p=1/2-b/r := by
  field_simp
  linarith

theorem rfr_positive (p e : ℝ) (h : 2*p=1-e) (he : e<1/2) :
    1/4<p := by linarith

theorem rfr_pair (y x z : ℝ) (hy : 0<y) :
    y^2*(-z)+y^2*((-x)/y^2) = -(x+y^2*z) := by field_simp; ring

theorem rfr_heights (c v m d : ℝ)
    (hc : 0<c) (hv : 0<v) (hm : 0<m) (hd : d=m/(c*v)) :
    m=c*v*d ∧ c^2*v/m=c/d ∧ c/d*(d^2*v)=m := by
  rw [hd]
  refine ⟨?_,?_,?_⟩ <;> field_simp

theorem rfr_balance (c v m d u : ℝ)
    (hc : 0<c) (hv : 0<v) (hm : 0<m) (hu : 0<u) (hd : d=m/(c*v)) :
    c^2*v/(m*u) = (c/d)/u ∧ (m*u)/(c*v)=d*u := by
  rw [hd]
  constructor <;> field_simp

theorem rfr_inverse (c v m d : ℝ)
    (hc : 0<c) (hv : 0<v) (hm : 0<m) (hd : d=m/(c*v)) :
    m/(d*v)=c := by rw [hd]; field_simp

end GoldbachCollab.MajorBridge
end
