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


theorem inverseRowsClearProduct (A b y u t z m j : ℤ)
    (h : b*y*z=1+u*m) (g : t=A*z+u*j) :
    b*y*t=A+u*(A*m+j*b*y) := by
  linear_combination A*h+b*y*g

theorem inverseRowsReduce (x r b u s i k : ℤ)
    (h : s*i=1+b*u*r*k) :
    s*(i*x)=x+u*r*(b*k*x) := by
  linear_combination x*h

theorem inverseRowsTwoTerms (x y : ℝ) :
    (x+y)^4 ≤ 8*(x^4+y^4) := by
  have h1 : (x+y)^2 ≤ 2*(x^2+y^2) := by nlinarith [sq_nonneg (x-y)]
  have h2 : (x^2+y^2)^2 ≤ 2*(x^4+y^4) := by nlinarith [sq_nonneg (x^2-y^2)]
  nlinarith [mul_nonneg (sub_nonneg.mpr h1)
                  (show 0 ≤ 2*(x^2+y^2)+(x+y)^2 by positivity)]

theorem inverseRowsDyadicBalance (C B M J : ℝ)
    (hc : C ≠ 0) (hb : B ≠ 0) (hj : J ≠ 0) :
    (1+B/J)*((C/B)^2+M)/C^2 =
       (1/B+1/J)*(1/B+B*M/C^2) := by field_simp

theorem inverseRowsDivisorScale (N S H : ℝ)
    (hn : N ≠ 0) (hs : S ≠ 0) (hh : H ≠ 0) :
    S*(N*S)*S^3*H/((N*S)^2*(S*H)^2)=S/(N*H) := by field_simp

theorem inverseRowsLowGcd (s h z : ℝ)
    (hs : s ≤ 300185/1000000) (hh : h ≤ 152735/1000000)
    (hz : 28995/100000 ≤ z) :
    s+h-2*z ≤ -(12698/100000) := by linarith

theorem inverseRowsCut (b : ℝ) (hb : b ≥ 28/10000) :
    -2*b ≤ -(56/10000) := by linarith

theorem inverseRowsFlatPart (z s j : ℝ)
    (hs : s ≤ 300185/1000000) (hz : 28995/100000 ≤ z)
    (hj : 11/1000 ≤ j) :
    s-z-j ≤ -(765/1000000) := by linarith

theorem inverseRowsVolume (B D V : ℝ) (hb : B ≠ 0) :
    (1+B/D)*V/B=(1/B+1/D)*V := by
  by_cases hd : D=0
  · simp [hd, div_eq_mul_inv, mul_comm]
  · field_simp

end GoldbachCollab.MajorBridge
end
