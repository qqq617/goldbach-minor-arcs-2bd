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


theorem pf_choice {p r l : ℕ} (h : Nat.Coprime p r) (hl : ¬p*r ∣ l) :
    ¬p ∣ l ∨ ¬r ∣ l := by
  by_cases hp : p ∣ l
  · exact Or.inr fun hr => hl (h.mul_dvd_of_dvd_of_dvd hp hr)
  · exact Or.inl hp

theorem pf_length (I S b : ℝ) (hi : I ≤ S) (hb : S ≤ b^2) :
    1 + I/b^2 ≤ 2 := by
  linarith [div_le_one_of_le₀ (hi.trans hb) (sq_nonneg b)]

theorem pf_gauss (Y X b V W Z : ℝ)
    (hY : 0 < Y) (hX : 0 < X) (hb : 0 < b) (hV : 0 < V)
    (hW : 0 < W) (hZ : 0 < Z) :
    let D := X*Y/(W*Z)/b^2
    Y/(D*V^2*b) = b*W/(X*(V^2/Z)) := by
  dsimp
  field_simp

theorem pf_count (Y X S b : ℝ) (hS : 0 < S) (hX : 0 < X) (hb : 0 < b) :
    X*Y/S^2/b*(b*S/X) = Y/S := by
  field_simp

theorem pf_unit (N S R v : ℝ) (hN : 0 < N) (hS : 0 < S) (hv : 0 < v) :
    (1+S*R*v/S)/(v*N) = 1/(v*N)+R/N := by
  field_simp

theorem pf_two (S R v G : ℝ) (hS : 0 < S) (hv : 0 < v) :
    G/v*(1+S*R*v*R/S^2) = G/v+G*R^2/S := by
  field_simp
end GoldbachCollab.MajorBridge
end
