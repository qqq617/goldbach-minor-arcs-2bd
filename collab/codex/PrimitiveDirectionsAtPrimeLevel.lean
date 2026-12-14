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


theorem directionDetExpansion (a b c d x y u v : ℝ) :
    (a*x+b*y)*(c*u+d*v)-(c*x+d*y)*(a*u+b*v)
      = (a*d-b*c)*(x*v-y*u) := by ring

theorem directionRotationForm (a b c d x y : ℝ) (h : a*d-b*c=1) :
    a*(-(c*x+d*y))+c*(a*x+b*y) = -y ∧
    b*(-(c*x+d*y))+d*(a*x+b*y) = x := by
  constructor
  · linear_combination (-y)*h
  · linear_combination x*h

theorem directionCyclicGap (q M u v : ℝ) (hm : 0<M) (hd : q ≤ M^2*(v-u)) :
    u + q/M^2 ≤ v := by
  rw [add_comm, ← le_sub_iff_add_le, div_le_iff₀ (by positivity : 0 < M^2)]
  nlinarith

theorem directionPackBound (q M n p : ℝ) (hq : 0<q)
    (he : (n-1)*q ≤ p*M^2) : n ≤ 1+p*M^2/q := by
  rw [add_comm, ← sub_le_iff_le_add, le_div_iff₀ hq]
  exact he

theorem directionLocalTransform (q b z : ℝ) (hz : z+b=0) :
    (q-1)*b-z=q*b := by linear_combination -hz

theorem directionLocalSize (q : ℝ) (hq : 2 ≤ q) : q+1 ≤ 3*q/2 := by
  linarith

theorem directionPrimeCorrection (q M : ℝ) (hq : 0<q) :
    q*((M/q)^2+q)=M^2/q+q^2 := by field_simp

theorem directionPrimeAbsorb (a b k t : ℝ) (h : a+b ≤ t+k*b)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hk : k ≤ 1/2) :
    a ≤ t ∧ b ≤ 2*t := by constructor <;> nlinarith

end GoldbachCollab.MajorBridge
end
