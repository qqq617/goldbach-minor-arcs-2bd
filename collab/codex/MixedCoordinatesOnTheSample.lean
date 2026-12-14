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


theorem torusLinearTerm (a b : ℝ) :
    (a+b)^4-a^4-4*a^3*b=6*a^2*b^2+4*a*b^3+b^4 := by ring

theorem torusYoungStep (a b : ℝ) :
    6*a^2*b^2+4*a*b^3+b^4 ≤ 8*a^2*b^2+3*b^4 := by
  nlinarith [sq_nonneg (a*b-b^2)]

theorem torusCost (a b d : ℝ) (h : b^2 ≤ 4*d^2) :
    a^4+8*a^2*b^2+3*b^4 ≤ (a^2+16*d^2)^2 := by
  have h₁ : b^4 ≤ 16*d^4 := by
    nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg b),
      mul_le_mul_of_nonneg_right h (sq_nonneg d)]
  nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg a), sq_nonneg (d^2)]

theorem torusWeight (j : ℝ) (h : 1 ≤ j) :
    16*(1+j)^2 ≤ (1+j)^6 := by
  have h1 : 4 ≤ (1+j)^2 := by nlinarith
  have h2 : 16 ≤ (1+j)^4 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right h2 (sq_nonneg (1+j))]

theorem torusProductDifference (a b c d : ℝ) :
    a*b-c*d=(a-c)*b+c*(b-d) := by ring

theorem torusShiftSum (u a b c d x y z w : ℝ) :
    (u*a-x)+(u*b-y)-(u*c-z)-(u*d-w)
       =u*(a+b-c-d)-(x+y-z-w) := by ring

theorem torusProductWithSum (x y z w : ℤ) (h : x+y=z+w) :
    (x-z)*(x-w)=z*w-x*y := by
  linear_combination x*h

theorem torusUnitDifference (a b d : ℤ) (ha : a=b*d) (hd : b=0) :
    a=0 := by rw [ha,hd,zero_mul]

end GoldbachCollab.MajorBridge
end
