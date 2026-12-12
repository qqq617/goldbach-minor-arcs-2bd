import SharpRecover

/-! Arbitrary logarithmic saving for the ordinary Mertens function.
This entire dependency chain uses Mathlib only. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem mertens_trivial (x : ℕ) : |mertens x| ≤ x := by
  apply (abs_sum_le_sum_abs ..).trans
  apply (sum_le_sum (fun n _ => mob_le n)).trans
  simp [Nat.card_Icc]

/-- An unconditional estimate for every fixed power of log, uniform down to x=1. -/
theorem ordinary_mertens_all (J : ℕ) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ x : ℕ, 1 ≤ x → |mertens x| * L x ^ J ≤ C*x := by
  obtain ⟨C,hC,h⟩ := ordinary_eventual J
  obtain ⟨N,hN⟩ := eventually_atTop.mp h
  have hn := zero_le_one.trans (one_L N)
  refine ⟨C + L N ^ J,add_nonneg hC (pow_nonneg hn _),fun x _ => ?_⟩
  rcases le_total N x with hx|hx
  · exact (hN x hx).trans (mul_le_mul_of_nonneg_right
      (le_add_of_nonneg_right (pow_nonneg hn _)) (Nat.cast_nonneg _))
  · have hle : L x ≤ L N := by
      unfold L
      exact add_le_add le_rfl (Real.log_le_log (by positivity)
        (add_le_add (Nat.cast_le.mpr hx) le_rfl))
    have hl := zero_le_one.trans (one_L x)
    rw [mul_comm _ (x:ℝ)]
    exact mul_le_mul (mertens_trivial x)
      ((pow_le_pow_left₀ hl hle _).trans (le_add_of_nonneg_left hC))
      (pow_nonneg hl _) (Nat.cast_nonneg _)

theorem ordinary_mertens : MertensBound := ordinary_mertens_all 101

#print axioms ordinary_mertens_all
#print axioms ordinary_mertens

end GoldbachCollab.MajorBridge
end
