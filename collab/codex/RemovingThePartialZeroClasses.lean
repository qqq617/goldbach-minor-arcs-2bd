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


theorem partialZeroLift (a b h x i y p q : ℤ)
    (e : i*b=1+p*q*y) :
    h*a*(p*x)*(i*b-1)=p*q*(h*a*p*x*y) := by
  linear_combination h*a*p*x*e

theorem partialZeroSurvivor (i s q y p : ℤ)
    (e : i*s=1+p*q*y) : q ∣ i*s-1 := by
  refine ⟨p*y,?_⟩
  linear_combination e

theorem partialZeroUnitProduct (A x a b y z q : ℤ)
    (e : a*A+b*q=1) (f : y*x+z*q=1) :
    (a*y)*(A*x)+(a*A*z+b)*q=1 := by
  linear_combination a*A*f+e

theorem partialZeroLSScale (Q S H : ℝ) (hs : 0 ≤ S) (hh : 0 ≤ H)
    (hq : 0 ≤ Q) (he : Q ≤ S) (hl : H ≤ Q) :
    ((Q^2+S^2)*S^2)*((Q^2+H^2)*H^2) ≤ (2*Q*S^2*H)^2 := by
  have h1 : (Q^2+S^2)*S^2 ≤ 2*S^4 := by
    have : Q^2 ≤ S^2 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_right this (sq_nonneg S)]
  have h2 : (Q^2+H^2)*H^2 ≤ 2*Q^2*H^2 := by
    have : H^2 ≤ Q^2 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_right this (sq_nonneg H)]
  calc
    _ ≤ (2*S^4)*(2*Q^2*H^2) := mul_le_mul h1 h2 (by positivity) (by positivity)
    _ = _ := by ring

theorem partialZeroCombining (N S H : ℝ) :
    N*(S*S^2*H)+S*(N*S^2*H)=2*(N*S)*S^2*H := by ring

theorem partialZeroFourth (C N S H : ℝ)
    (hc : 0 < C) (hn : 0 < N) (hs : 0 < S) :
    (C*S^2*H)*S^2/(C*N*S^4)=H/N := by field_simp

theorem partialZeroShifted (C N S H : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hc : 0 < C) :
    (C*S^4*H)*(C^2*(S*H)^2)/(C*N*S^4)^2=C*H^3/(N^2*S^2) := by
  field_simp

theorem partialZeroMargin (z s h : ℝ)
    (hz : 0.28995 ≤ z) (hs : 0.29989 ≤ s) (hh : h ≤ 0.152735) :
    h-z ≤ -0.137215 ∧ 3*h-z-s ≤ -0.131635 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
