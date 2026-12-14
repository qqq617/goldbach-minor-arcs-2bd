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


theorem maskProjectors (x a b : ℝ) :
    x-(1-a)*(1-b)*x=a*x+b*x-a*b*x := by ring

theorem maskKernelPeriod (d t y a k e : ℤ)
    (ey : y=t*e) :
    (a+k*d)*y-a*y=(d*e)*(k*t) := by
  linear_combination k*d*ey

theorem maskJointPair (x y a b d e : ℤ)
    (hx : x=d*a) (hy : y=e*b) :
    x*y=(d*e)*(a*b) := by
  linear_combination y*hx+d*a*hy

theorem maskRemovedEnergy (x a : ℝ) :
    (x-a)^2 ≤ 2*x^2+2*a^2 := by nlinarith [sq_nonneg (x+a)]

theorem maskSingleCost (N S H F L : ℝ)
    (hn : 0 < N) (hs : 0 < S) :
    ((N*S)*F*L*S*S*H)/(N^2*S^3)=L*F*H/N := by field_simp

theorem maskDoubleCost (N S H L : ℝ)
    (hn : 0 < N) (hs : 0 < S) :
    ((N*S)*N*L*S*H)/(N^2*S^3)=L*H/S := by field_simp

theorem maskAxisCost (N S H L : ℝ)
    (hn : 0 < N) (hs : 0 < S) :
    (L/N)*((N*S)^2*(S*H)^2)/((N*S)*N*S^4)=L*H^2/(N*S) := by
  field_simp

theorem maskNumericalMargins (z s f h : ℝ)
    (hz : 0.28995 ≤ z) (hs : 0.29989 ≤ s)
    (hf : f ≤ 0.027835) (hh : h ≤ 0.152735) :
    0.108+f+h-z ≤ -0.00138 ∧ 0.108+h-s ≤ -0.039155 ∧
    0.108+2*h-z-s ≤ -0.17637 := by
  constructor
  · linarith
  · constructor <;> linarith

end GoldbachCollab.MajorBridge
end
