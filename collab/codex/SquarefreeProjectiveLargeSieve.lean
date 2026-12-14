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


theorem squarefreeLineProduct (a b c d r : ℝ) :
    (a+b)*(c+d)-a*c+r=a*d+b*c+b*d+r := by ring

theorem squarefreeLineYoung (x y t : ℝ) (ht : 0<t) :
    2*x*y ≤ t*x^2+y^2/t := by
  rw [← sub_le_iff_le_add', le_div_iff₀ ht]
  nlinarith [sq_nonneg (t*x-y)]

theorem squarefreeLineSwitch (T D R : ℝ) (h : T*D=R^2) (hd : 0<D) :
    T/D*(D^2+R^2)=T^2+R^2 := by rw [← h]; field_simp; ring

theorem squarefreeLineBudget (k l : ℝ) (hl : 1 ≤ l) (hk : 0 ≤ k) :
    (3/2+3*l)*k ≤ 5*l*k := by nlinarith

theorem squarefreeLineSubsets (n i j b : ℝ)
    (e : i*j=b*n) (hi : i ≠ 0) : j=b*n/i := by
  rw [eq_div_iff hi, mul_comm, e]

theorem squarefreeLineEstimate (X Y R t : ℝ)
    (hx : 0 ≤ X) (hy : 0 ≤ Y) (ht : t ≤ 1/4)
    (h1 : X ≤ t*(X+Y)+R) (h2 : Y ≤ t*(X+Y)+R) :
    X ≤ 2*R ∧ Y ≤ 2*R := by
  constructor <;> nlinarith

theorem squarefreeLineRecursion (A c : ℝ) (ha : 1 ≤ A)
    (hc : 10*A+5 ≤ c) : A*(5/c)/(1-5/c) ≤ 1/2 := by
  have h : 0 < c := by linarith
  have h' : 0 < 1-5/c := sub_pos.mpr ((div_lt_iff₀ h).2 (by linarith))
  rw [div_le_iff₀ h']
  field_simp
  linarith

theorem squarefreeLineGeometric (x r : ℝ) (hr : r < 1)
    (h : x*(1-r) ≤ r) : x ≤ r/(1-r) := by
  apply (le_div_iff₀ (by linarith : 0 < 1-r)).2
  exact h

end GoldbachCollab.MajorBridge
end
