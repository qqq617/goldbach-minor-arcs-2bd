import Mathlib.Data.Nat.Prime.Basic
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


theorem cor_clip {U T b e : ℕ} (hb : 0 < b) :
    e ≤ min U (T/b) ↔ e ≤ U ∧ b*e ≤ T := by
  rw [le_min_iff, Nat.le_div_iff_mul_le hb, Nat.mul_comm e b]

theorem cor_bounds {U T b m : ℕ} (hb : 0 < b) (hm : m ≤ U)
    (h : b*m ≤ T) : m ≤ min U (T/b) ∧ min U (T/b) ≤ U := by
  exact ⟨(cor_clip hb).mpr ⟨hm,h⟩, min_le_left _ _⟩

theorem cor_separate {V d j : ℕ} (hj : 0 < j) :
    d*j ≤ V ↔ d ≤ V/j := (Nat.le_div_iff_mul_le hj).symm

theorem cor_strip (U T b e : ℕ) (hb : 0 < b) (z : ℤ) :
    (if e ≤ U then z else 0) - (if e ≤ min U (T/b) then z else 0) =
      (if e ≤ U ∧ T < b*e then z else 0) := by
  simp only [cor_clip hb]
  by_cases h : e ≤ U
  · by_cases h' : b*e ≤ T
    · simp [h, h', not_lt.mpr h']
    · simp [h, h', lt_of_not_ge h']
  · simp [h]

theorem cor_row (S : Finset ℕ) (w : ℕ → ℤ) (U T b : ℕ) (hb : 0 < b) :
    (∑ e ∈ S, if e ≤ U then w e else 0) -
      (∑ e ∈ S, if e ≤ min U (T/b) then w e else 0) =
    ∑ e ∈ S, if e ≤ U ∧ T < b*e then w e else 0 := by
  rw [← sum_sub_distrib]
  exact Finset.sum_congr rfl fun i _ => cor_strip U T b i hb (w i)

theorem cor_no_hit (S : Finset ℕ) (w : ℕ → ℤ) (U T b : ℕ)
    (hs : ∀ e ∈ S, e ≤ U → T < b*e → w e = 0) :
    (∑ e ∈ S, if e ≤ U ∧ T < b*e then w e else 0) = 0 := by
  refine sum_eq_zero fun e he => ?_
  split_ifs with h
  · exact hs e he h.1 h.2
  · rfl

theorem cor_large_prime {c U b e T : ℕ} (hc : Nat.Prime c)
    (hcU : U < c) (hb : b ≤ T) (h : e ∣ c) (hu : e ≤ U) : b*e ≤ T := by
  rcases (Nat.dvd_prime hc).mp h with h | h
  · simpa [h] using hb
  · exact False.elim ((not_le_of_gt hcU) (h ▸ hu))

theorem cor_projection (P E T₃ T₅ R : ℝ)
    (hp : |P - (2*T₃+2*T₅)| ≤ E) (h₃ : |T₃| ≤ R) (h₅ : |T₅| ≤ R) :
    |P| ≤ E+4*R := by
  rw [abs_le] at hp h₃ h₅ ⊢
  constructor <;> linarith

theorem cor_scales (π η κ : ℝ) (hp : π ≤ 1/2)
    (hq : 529/1000 < π+η) (he : η ≤ 1/16) (hk : κ ≤ 1/1000) :
    29/1000 < η ∧ 933/2000 < π ∧ 28/1000 < η-κ ∧ 529/1000 < (17:ℝ)/32 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem cor_three_errors (x a b d e : ℝ) (ha : |a| ≤ e)
    (hb : |b| ≤ d) (hx : |x-a+b| ≤ d) : |x| ≤ e+2*d := by
  rw [abs_le] at ha hb hx ⊢
  constructor <;> linarith
end GoldbachCollab.MajorBridge
end
