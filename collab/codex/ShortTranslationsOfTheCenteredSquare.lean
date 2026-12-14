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


theorem shearOrigin (u g v b c k p : ℤ)
    (e : g*v=1+b*p) (f : c=u*p) :
    g*(u*v-k)-(u-k*g)=c*b := by
  linear_combination u*e-b*f

theorem shearIdentity (x y z h r a b : ℤ)
    (e : x*z=1+a*r) (f : y*(z+h)=1+b*r) :
    y*(1+h*x)-x=r*(b*x-a*y) := by
  linear_combination x*f-y*e

theorem shearInverse (x h t b r : ℤ)
    (e : (1+h*x)*t=1+r*b) :
    1-h*(x*t)=t-r*b := by linear_combination -e

theorem shearPreservesZero (p x t : ℤ) (hx : p ∣ x) : p ∣ x*t :=
  dvd_mul_of_dvd_left hx t

theorem shearCentering (s z c r : ℝ)
    (hr : 1 < r) (e : c=(s-z)/(r-1)) :
    s-z-(r-1)*c=0 := by
  rw [e]
  have h : r-1 ≠ 0 := by linarith
  field_simp
  ring

theorem shearNormalization (N S T : ℝ)
    (hn : 0 < N) (hs : 0 < S) :
    (N*S*N*T)/(N^2*S^3)^2=T/((N*S)*N*S^4) := by field_simp

theorem shearMean (N S H : ℝ)
    (hn : 0 < N) (hs : 0 < S) :
    (N*S*N)*(S*H)/(N^2*S^3)=H/S := by field_simp

theorem shearLoss (N S H J : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hj : 0 < J) :
    (N*S)^2*(S*H)^2/J/((N*S)*N*S^4)=H^2/(S*J) := by field_simp

theorem shearShortMargin (s h : ℝ)
    (hh : 2*h-s ≤ 0.005285) :
    2*h-s-0.0054 ≤ -0.000115 := by linarith

end GoldbachCollab.MajorBridge
end
