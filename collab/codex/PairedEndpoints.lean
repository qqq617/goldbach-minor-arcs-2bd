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


theorem pea_single (D p d : ℕ) (hp : 0 < p) (x : ℤ) :
    (if d ≤ D then x else 0) - (if p*d ≤ D then x else 0) =
        if D/p < d ∧ d ≤ D then x else 0 := by
  have hi : d ≤ p*d := by simpa using Nat.mul_le_mul_right d hp
  have he : D/p < d ↔ D < p*d := by
    rw [← not_le, Nat.le_div_iff_mul_le hp, Nat.mul_comm d p, not_le]
  by_cases h : p*d ≤ D
  · simp [he,h,hi.trans h,not_lt.mpr h]
  · simp [he,h,lt_of_not_ge h]

theorem pea_pair (U V p d : ℕ) (hp : 0 < p) (hv : V ≤ U) (x : ℤ) :
    (if V < d ∧ d ≤ U then x else 0) -
      (if V < p*d ∧ p*d ≤ U then x else 0) =
    (if U/p < d ∧ d ≤ U then x else 0) -
      (if V/p < d ∧ d ≤ V then x else 0) := by
  have g (n : ℕ) :
      (if V < n ∧ n ≤ U then x else 0) =
        (if n ≤ U then x else 0) - (if n ≤ V then x else 0) := by
    by_cases h : n ≤ V
    · simp [h,h.trans hv,not_lt.mpr h]
    · simp [h,lt_of_not_ge h]
  rw [g, g, ← pea_single U p d hp x, ← pea_single V p d hp x]
  ring

theorem pea_sum (S : Finset ℕ) (f : ℕ → ℤ) (U V p : ℕ)
    (hp : 0 < p) (hv : V ≤ U) :
    (∑ d ∈ S, ((if V < d ∧ d ≤ U then f d else 0) -
      (if V < p*d ∧ p*d ≤ U then f d else 0))) =
    (∑ d ∈ S, if U/p < d ∧ d ≤ U then f d else 0) -
      (∑ d ∈ S, if V/p < d ∧ d ≤ V then f d else 0) := by
  rw [← sum_sub_distrib]
  exact sum_congr rfl fun d _ => pea_pair U V p d hp hv (f d)

theorem pea_hit {S : Finset ℕ} {f : ℕ → ℤ} {U V p : ℕ}
    (hn : (∑ d ∈ S, if U/p < d ∧ d ≤ U then f d else 0) ≠
          (∑ d ∈ S, if V/p < d ∧ d ≤ V then f d else 0)) :
    ∃ d ∈ S, (U/p < d ∧ d ≤ U) ∨ (V/p < d ∧ d ≤ V) := by
  by_contra h
  apply hn
  refine sum_congr rfl fun d hd => ?_
  have hu : ¬ (U/p < d ∧ d ≤ U) := fun h' => h ⟨d,hd,Or.inl h'⟩
  have hv : ¬ (V/p < d ∧ d ≤ V) := fun h' => h ⟨d,hd,Or.inr h'⟩
  simp [hu,hv]

theorem pea_reflection (U V d e m : ℕ) (he : 0 < e) (hm : m = d*e) :
    (V < d ∧ d ≤ U) ↔ (V*e < m ∧ m ≤ U*e) := by
  rw [hm, Nat.mul_lt_mul_right he, Nat.mul_le_mul_right_iff he]

theorem pea_half (U V d e : ℕ) (he : 0 < e) (hv : 0 < V) (hu : 0 < U)
    (h : d*e = V*U) :
    (V < d ∧ d ≤ U) ↔ (V ≤ e ∧ e < U) := by
  rw [pea_reflection U V d e _ he h.symm, Nat.mul_lt_mul_left hv,
      Nat.mul_comm U e, Nat.mul_le_mul_right_iff hu, and_comm]

theorem pea_interp (a b e d : ℝ)
    (ha : |a| ≤ e) (hb : |b| ≤ d) : |a-b| ≤ e+d :=
  (abs_sub a b).trans (add_le_add ha hb)
end GoldbachCollab.MajorBridge
end
