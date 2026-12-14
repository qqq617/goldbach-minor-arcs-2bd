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


theorem exceptionProductWindow (D s b : ℝ) (h : 0 < D) :
    D*s ≤ b ↔ s ≤ b/D := by
  rw [le_div_iff₀ h,mul_comm D]

theorem exceptionNodeSquare (x y : ℝ) : (x+y)^2 ≤ 2*(x^2+y^2) := by
  nlinarith [sq_nonneg (x-y)]

theorem exceptionDifference (u d l g : ℤ) (h : u-d=l*g) :
    u-d-l*g=0 := by linear_combination h

theorem exceptionCrtFirst (A l g s i u d R j : ℤ)
    (h : u-d=l*g) (hi : d*s*i=1+u*R*j) :
    A*(1+l*g*s*i)=u*(A*(s*i-R*j)) := by
  linear_combination -A*s*i*h-A*hi

theorem exceptionCrtSecond (A l g s i u d R j m : ℤ)
    (h : d*s*i=1+u*R*j) (h1 : u-d=l*g)
    (hm : m=A*(s*i-R*j)) :
    m*d-A=A*l*g*R*j := by
  linear_combination d*hm+A*h+A*R*j*h1

theorem exceptionPoissonScale (M N P S : ℝ) (h : S ≠ 0) (hp : P ≠ 0) :
    M/(P*S^2)*(N^2*S^2)=M*N^2/P := by
  field_simp

theorem exceptionPoissonCauchy (M N P : ℝ) (hp : P ≠ 0) :
    M*P*(M*N^2/P)=(M*N)^2 := by field_simp

theorem exceptionCostOfExclusion (s h : ℝ)
    (hs : 29989/100000 ≤ s) (hh : h ≤ 152735/1000000) :
    h-s ≤ -(147155/1000000) := by linarith

theorem exceptionMixedCost (z s : ℝ)
    (hz : z ≤ 29005/100000) (hs : s ≤ 300185/1000000) :
    3*(z+s)/2-1 ≤ -(1146475/10000000) := by linarith

theorem exceptionChoiceMargin (e : ℝ) (h : 0 < e) :
    5285/1000000 + 2*(e/8) + e/4 < 5285/1000000 + e := by linarith

end GoldbachCollab.MajorBridge
end
