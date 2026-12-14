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


theorem reciprocalCentersPosition (A u r g l d a b : ℤ)
    (ha : g*a-1=r*b) (hd : d=u-l*g) :
    A*g*(u*a-l)-A*d=u*r*(A*b) := by
  linear_combination A*u*ha-A*hd

theorem reciprocalCentersDistance (u a b l m : ℤ)
    (hu : 0<u) (h : a<b) (hl : 0≤l) (hm : m<u) :
    u*a-l < u*b-m := by
  nlinarith

theorem reciprocalCentersTail (x y : ℝ) (hy : 0 ≤ y) (h : y ≤ x) :
    y^18*x^2 ≤ x^20 := by
  calc
    _ ≤ x^18*x^2 := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hy h _) (sq_nonneg _)
    _ = x^20 := by ring

theorem reciprocalCentersMain (N S F H : ℝ) (hf : 0 < F) (hs : 0 < S) :
    (1/(S*F))^2*(N*S*S*F^2)*((N*S)^3*(S*H)^2) =
        (N^2*S^3)^2*(H^2/S) := by
  field_simp

theorem reciprocalCentersMoment (S F : ℝ)
    (hs : 0 ≤ S) (hf : 0 ≤ F) (ht : F^10 ≤ S) :
    S*F*(S*F^10+F^20) ≤ 2*S^2*F^11 := by
  have h := mul_le_mul_of_nonneg_left ht (show 0 ≤ S*F^11 by positivity)
  linarith

theorem reciprocalCentersRange (s f : ℝ) (hs : 0.29989 ≤ s) (hf : f ≤ 0.027835) :
    s-10*f ≥ 0.02154 := by linarith

theorem reciprocalCentersCost (s h : ℝ) (hg : 2*h-s ≤ 0.005285) :
    h-s/2-9*0.006/20 ≤ -0.0000575 ∧
    h-s/2-9*0.00031 ≤ -0.0001475 ∧
    h-s/2-0.0028 ≤ -0.0001575 := by
  repeat' first | apply And.intro | linarith

theorem reciprocalCentersWindow (s f : ℝ) (hs : s=0.30) (hf : f=0.0275) :
    s+f-0.006=0.3215 ∧ s+f=0.3275 ∧
    f/2+0.00031=0.01406 := by
  repeat' first | apply And.intro | linarith

end GoldbachCollab.MajorBridge
end
