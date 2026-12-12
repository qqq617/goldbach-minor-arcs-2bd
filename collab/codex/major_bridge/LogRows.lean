import RowFinal

/-! Arbitrarily high logarithmic savings for the comparison, uniformly with weights. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge


theorem L_atTop : Tendsto L atTop atTop := by
  have ht : Tendsto (fun n : ℕ => Real.log (n:ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  apply tendsto_atTop_mono' atTop _ ht
  filter_upwards [eventually_ge_atTop 1] with n hn
  exact DyadicMixedB4TailScale.log_le_logBudget hn le_rfl

/-- Every fixed power of the logarithm, without a parity restriction. -/
theorem absolute_rows_log (J : ℕ) :
    ∀ᶠ n : ℕ in atTop, (∑ b ∈ middlePrimes n, ‖rowMinor n b - rowTotal n b‖) * L n^J ≤ n := by
  have hp := power_log_any (p:=9/10) (t:=0) (a:=0) (b:=J) (by norm_num) (D:=1) le_rfl
    (K:=1) (by norm_num) (e:=1/2) (by norm_num)
  filter_upwards [absolute_rows_split,centre_all (J+1),hp,L_atTop.eventually
    (eventually_ge_atTop 4)] with n hr hc hh hl
  have h1 : (n:ℝ)^(9/10:ℝ) * L n^J ≤ 1/2 * n := by simpa only [one_mul,pow_zero,mul_one] using hh
  have h2 : ‖H n * centre n‖ * L n^J ≤ 1/2 * n := by
    apply le_of_mul_le_mul_right _ (by linarith : 0 < L n)
    rw [mul_assoc,← pow_succ]
    exact hc.trans (by linarith only [mul_le_mul_of_nonneg_right hl (Nat.cast_nonneg n)])
  apply (mul_le_mul_of_nonneg_right hr (by positivity)).trans
  rw [add_mul]
  linarith only [h1,h2]

theorem weighted_rows_log (B J : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ w : ℕ → ℂ, (∀ b ∈ middlePrimes n, ‖w b‖ ≤ L n^B) →
      ‖(∑ b ∈ middlePrimes n, w b * rowMinor n b) -
        (∑ b ∈ middlePrimes n, w b * rowTotal n b)‖ ≤ n / L n^J := by
  filter_upwards [absolute_rows_log (B+J)] with n h w hw
  have hl := zero_lt_one.trans_le (one_L n)
  rw [← sum_sub_distrib,le_div_iff₀ (by positivity)]
  rw [pow_add,←mul_assoc,sum_mul] at h
  apply le_trans _ h
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  apply (norm_sum_le ..).trans
  refine sum_le_sum fun b hb => ?_
  rw [← mul_sub,norm_mul,mul_comm]
  exact mul_le_mul_of_nonneg_left (hw _ hb) (norm_nonneg _)

theorem pointwise_comparison_log (J : ℕ) :
    ∀ᶠ n : ℕ in atTop, ‖originalIntegral n - aggregate original n‖ ≤ n / L n^J := by
  filter_upwards [eventually_ge_atTop 2,absolute_rows_log J] with n hn h
  have hl := zero_lt_one.trans_le (one_L n)
  rw [←rowMinor_sum hn,←rowTotal_sum n,←sum_sub_distrib,le_div_iff₀ (by positivity)]
  exact (mul_le_mul_of_nonneg_right (norm_sum_le ..) (by positivity)).trans h

#print axioms absolute_rows_log
#print axioms weighted_rows_log
#print axioms pointwise_comparison_log

end GoldbachCollab.MajorBridge
end
