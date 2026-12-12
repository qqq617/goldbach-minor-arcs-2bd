import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

/-! Basic definitions for a self-contained quantitative Mertens estimate. -/
open Finset
open scoped Classical
noncomputable section
namespace GoldbachCollab.MajorBridge

def mob (d : ℕ) : ℝ := ((ArithmeticFunction.moebius d : ℤ) : ℝ)

def L (n : ℕ) := 1 + Real.log ((n:ℝ)+2)

theorem mob_le (d : ℕ) : |mob d| ≤ 1 := by
  unfold mob
  exact_mod_cast ArithmeticFunction.abs_moebius_le_one (n:=d)

theorem one_L (n : ℕ) : 1 ≤ L n := by
  unfold L
  exact le_add_of_nonneg_right (Real.log_nonneg (by linarith [Nat.cast_nonneg (α:=ℝ) n]))

def mertens (t : ℕ) := ∑ j ∈ Icc 1 t, mob j
def MertensBound : Prop := ∃ C : ℝ, 0 ≤ C ∧
  ∀ t : ℕ, 1 ≤ t → |mertens t| * L t ^ 101 ≤ C * t

end GoldbachCollab.MajorBridge
end
