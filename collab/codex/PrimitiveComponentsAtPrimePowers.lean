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


theorem levelLiftExpansion (p u v w : ℤ) :
    (v+p*w)*u = v*u+p*(w*u) := by ring

theorem levelLiftChart (p a b x y z k : ℤ)
    (e : y-z*x=p*k) :
    a*y+b*x-a*(z*x)-b*x=p*(a*k) := by
  linear_combination a*e

theorem levelLastFiber (p b c : ℝ) (h : b+c=0) :
    (p-1)*b-c=p*b := by linear_combination -h

theorem levelRamanujanStep (q t b c : ℝ) (h : b+c=0) :
    (q-t)*b-t*c=q*b := by linear_combination -t*h

theorem levelRadicalCost (d D t q : ℝ) (hd : 1 ≤ d) (hD : d ≤ D) :
    (t/d)^2+q^2/D ≤ (t^2+q^2)/d := by
  rw [div_pow, add_div]
  exact add_le_add (div_le_div_of_nonneg_left (sq_nonneg _) (by linarith) (by nlinarith))
    (div_le_div_of_nonneg_left (sq_nonneg _) (by linarith) hD)

theorem levelExponentProbability (a : ℝ) (ha : 1 ≤ a) :
    1/a-1/(a+1) = 1/(a*(a+1)) := by
  have h : 0 < a := by linarith
  field_simp
  ring

theorem levelInverseProbability (a : ℝ) (ha : 1 ≤ a) :
    a*(a+1) ≤ (a+1)^2 := by nlinarith

theorem levelSelectedEnergy (q x : ℝ) (hq : 0 < q) :
    q*(x/q)^2=x^2/q := by field_simp

theorem levelProjectedDifference (a b c d : ℝ) :
    (a-b)-(c-d) = (a-c)-(b-d) := by ring

end GoldbachCollab.MajorBridge
end
