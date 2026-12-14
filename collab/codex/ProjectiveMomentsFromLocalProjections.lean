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


theorem cylinderDifferenceFour (a b c d : ℝ) :
    (a-b)*(c-d)=a*c-a*d-b*c+b*d := by ring

theorem cylinderCenterOrthogonal (a b c d : ℝ) (h : a+b=0) :
    (a*c+b*c)*d=0 := by rw [← add_mul,h,zero_mul,zero_mul]

theorem cylinderTwoTop (q x y z : ℝ) (hq : 0<q) :
    (Real.sqrt q*x)*(Real.sqrt q*y)*z/q=x*y*z := by
  rw [div_eq_iff hq.ne']
  linear_combination (x*y*z)*(Real.sq_sqrt hq.le)

theorem cylinderMaxNorm (a q s : ℝ) (hq : 0 ≤ q) (hs : 0 ≤ s)
    (ha : a^2 ≤ q*s^2) : |a| ≤ Real.sqrt q*s := by
  have hk : 0 ≤ Real.sqrt q*s := by positivity
  have hh : (Real.sqrt q*s)^2=q*s^2 := by rw [mul_pow, Real.sq_sqrt hq]
  nlinarith [sq_abs a]

theorem cylinderBoolean (A b x y : ℝ) : A*(b*x-b*y) = A*b*(x-y) := by ring

theorem cylinderPermutationCost (r f s U : ℝ) (h : f*s ≤ U) (hr : 0 ≤ r) : f*r*s ≤ r*U := by
  nlinarith [mul_le_mul_of_nonneg_left h hr]

theorem cylinderEulerFactor (p : ℝ) (hp : 2 ≤ p) :
    1/(p-1) ≤ 2/p := by
  rw [div_le_div_iff₀ (by linarith : 0<p-1) (by linarith : 0<p)]
  linarith

theorem cylinderTwoSides (s t h j : ℝ) :
    (s*h)*(t*j)=s*t*(h*j) := by ring

theorem cylinderRootProduct (s t : ℝ) (hs : 0≤s) (ht : 0≤t) :
    (Real.sqrt s*Real.sqrt t)^2 = s*t := by
  rw [mul_pow, Real.sq_sqrt hs, Real.sq_sqrt ht]

end GoldbachCollab.MajorBridge
end
