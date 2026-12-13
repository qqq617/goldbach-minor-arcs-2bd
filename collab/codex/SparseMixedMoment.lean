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

theorem smm_dual (J T c u w i k m : ℝ) (ht : 0 < T) (hc : 0 < c)
    (h : u*w-i*k=c*m) :
    (J*T/c)*(u/T*(w/T)-i/T*(k/T))=m*J/T := by
  field_simp
  linear_combination J*h

theorem smm_norm (J T c R : ℝ) (hj : 0 < J) (ht : 0 < T)
    (hc : 0 < c) (hr : 0 < R) :
    J^2/(J*T*R*c)/(J*T/c)=1/(T^2*R) := by
  field_simp

theorem smm_expand (S X Y R G : ℝ) (hs : 0 < S) (hy : 0 < Y)
    (hr : 0 < R) :
    (Y^2/(S*Y))^2*(1+G/Y)*(S*Y*(1+X/R^2)+X^2*R^2) =
       Y^2*(Y+G)/S*(1+X/R^2)+Y*(Y+G)*X^2*R^2/S^2 := by
  field_simp

theorem smm_bound (S X R : ℝ) (hs : 0 < S) (hx : 0 < X)
    (hr : 0 < R) (h : X^2 ≤ S) :
    2*X^3/S*(1+X/R^2) + 2*X^4*R^2/S^2 ≤
        2*(X/R+X^2*R/S)^2 := by
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left h hs.le,
    mul_nonneg hx.le (mul_nonneg hs.le (sq_nonneg R))]

theorem smm_hecke (J T S h : ℝ) (ht : 0 < T)
    (hs : 0 < S) (hj' : J ≤ S) (hh : h^2*S^2 < J*T) :
    h*S < T ∨ h < 1 := by
  rcases lt_or_ge h 1 with v|v
  · exact Or.inr v
  left
  have hu : h ≤ h^2 := by nlinarith
  have hw : h*S^2 < S*T := by
    nlinarith [mul_le_mul_of_nonneg_right hu (sq_nonneg S),
               mul_le_mul_of_nonneg_right hj' ht.le]
  apply lt_of_mul_lt_mul_left _ hs.le
  nlinarith

#print axioms smm_dual
#print axioms smm_norm
#print axioms smm_expand
#print axioms smm_bound
#print axioms smm_hecke

end GoldbachCollab.MajorBridge
end
