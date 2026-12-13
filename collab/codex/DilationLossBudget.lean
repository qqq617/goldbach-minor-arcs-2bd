import Mathlib.Data.Finset.Max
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


theorem lb_cutoff (Good : ℕ → ℕ → Prop)
    (h : ∀ k, ∃ N, ∀ n ≥ N, Good k n) :
    ∃ f : ℕ → ℕ, ∀ k, ∃ N, ∀ n ≥ N, k ≤ f n ∧ Good (f n) n := by
  classical
  let F (n : ℕ) := insert 0 ((Finset.range (n+1)).filter (fun j => Good j n))
  have hne (n : ℕ) : (F n).Nonempty := ⟨0, Finset.mem_insert_self _ _⟩
  refine ⟨fun n => (F n).max' (hne n), ?_⟩
  intro k
  obtain ⟨N,hN⟩ := h (k+1)
  refine ⟨N+k+1, ?_⟩
  intro n hn
  have hk : k+1 ∈ F n := by
    apply Finset.mem_insert_of_mem
    exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), hN n (by omega)⟩
  have hm : k+1 ≤ (F n).max' (hne n) := Finset.le_max' _ _ hk
  refine ⟨by dsimp; omega, ?_⟩
  rcases Finset.mem_insert.mp (Finset.max'_mem (F n) (hne n)) with he | he
  · omega
  · exact (Finset.mem_filter.mp he).2

theorem lb_tail (C D n : ℝ) (hn : 0 < n) :
    C+1-((C+D+2)*n)/n = -D-1 := by
  field_simp
  ring

theorem lb_total (d l a u : ℝ)
    (hd : d ≤ -0.00092) (hl : l ≤ 0.0003) (ha : a ≤ 0.0001) (hu : u ≤ 0.0001) :
    d+l ≤ -0.0005 ∧ (d+l)/2+a ≤ -0.00015 ∧
      -0.001+u ≤ -0.0009 ∧ 0 < 0.00035-l := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem lb_short (x r : ℝ) (hx : x ≤ 0.23001) (hr : 0.0649 ≤ r) : 0.00035 ≤ 25/32*(x+r)-x := by
  linarith

end GoldbachCollab.MajorBridge
end
