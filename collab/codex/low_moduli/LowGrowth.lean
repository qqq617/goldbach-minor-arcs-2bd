import LowBase

/-!
Local versions of the private divisor and growth lemmas from
Task2BDMidIntegratedReceipt.lean, lines 18723–18799.
-/

open Finset Filter Topology ArithmeticFunction
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4EnergyTail DyadicMixedB4FinalGrowth
open scoped Classical

noncomputable section
namespace GoldbachB13Mid.Low

theorem divisor_envelope_for_power (k : ℕ) (hk : 0 < k) :
    ∃ D : ℝ, 1 ≤ D ∧ ∀ n m : ℕ, m ≤ n →
      (m.divisors.card : ℝ) ≤ D * (n : ℝ) ^ (1 / (k : ℝ)) := by
  obtain ⟨C, hC, hPow⟩ := DyadicMixedB4DivisorGrowth.divisorPower k hk
  let p : ℝ := 1 / (k : ℝ)
  have hp : 0 ≤ p := by dsimp only [p]; positivity
  have hC0 : 0 ≤ C := zero_le_one.trans hC
  have hkR : (k : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hk.ne'
  have hkp : (k : ℝ) * p = 1 := by dsimp only [p]; field_simp [hkR]
  refine ⟨C ^ p, Real.one_le_rpow hC hp, fun n m hm => ?_⟩
  by_cases hm0 : m = 0
  · subst m
    simp only [Nat.divisors_zero, card_empty, Nat.cast_zero]
    positivity
  · have hmR : (m : ℝ) ≤ (n : ℝ) := by exact_mod_cast hm
    have h := (hPow m (Nat.pos_of_ne_zero hm0)).trans (mul_le_mul_of_nonneg_left hmR hC0)
    have hpw := Real.rpow_le_rpow (pow_nonneg (Nat.cast_nonneg m.divisors.card) k) h hp
    rw [← Real.rpow_natCast, ← Real.rpow_mul (Nat.cast_nonneg m.divisors.card), hkp,
      Real.rpow_one, Real.mul_rpow hC0 (Nat.cast_nonneg n)] at hpw
    exact hpw

private theorem eventually_log_budget_le_rpow {p : ℝ} (hp : 0 < p) :
    ∀ᶠ n : ℕ in atTop, logBudget n ≤ (n : ℝ)^p := by
  have hLimit : Tendsto (fun n : ℕ => Real.log n / (n : ℝ)^p) atTop (𝓝 0) := by
    have h := (isLittleO_log_rpow_rpow_atTop (1 : ℕ) hp).tendsto_div_nhds_zero
    simpa only [Real.rpow_one, Nat.cast_one, Function.comp_def] using
      h.comp (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [eventually_ge_atTop (2 : ℕ), hLimit.eventually_lt_const (by norm_num : (0 : ℝ) < 1 / 4)]
    with n hn hSmall
  have hTwo : (2 : ℝ) ≤ n := by exact_mod_cast hn
  have hnP : (0 : ℝ) < n := by linarith
  have hLogTwo := Real.log_le_log (by norm_num : (0 : ℝ) < 2) hTwo
  have hSq : (n : ℝ) + 2 ≤ (n : ℝ)^2 := by
    nlinarith only [mul_nonneg (show 0 ≤ (n : ℝ) - 2 by linarith)
      (show 0 ≤ (n : ℝ) + 1 by positivity)]
  have hLogN := Real.log_le_log (by positivity : (0 : ℝ) < (n : ℝ) + 2) hSq
  rw [Real.log_pow] at hLogN
  norm_num at hLogN
  have hBound : logBudget n ≤ 4 * Real.log (n : ℝ) := by
    unfold logBudget
    linarith only [hLogN, hLogTwo, Real.log_two_gt_d9]
  exact hBound.trans (by
    have h := (div_lt_iff₀ (Real.rpow_pos_of_pos hnP _)).mp hSmall
    linarith only [h])

theorem eventually_power_log_budget_at_exponent {p t : ℝ} {a b : ℕ}
    (ht : 0 < t) (hp : p + t * ((a + b : ℕ) : ℝ) < 1)
    {D K : ℝ} (hD : 1 ≤ D) (hK : 0 ≤ K) {e : ℝ} (he : 0 < e) :
    ∀ᶠ n : ℕ in atTop, K * (n : ℝ)^p * (D * (n : ℝ)^t)^a * (logBudget n)^b ≤ e * (n : ℝ) := by
  let w := 1 - (p + t * ((a + b : ℕ) : ℝ))
  have hw : 0 < w := sub_pos.mpr hp
  have hVanish : Tendsto (fun n : ℕ => (n : ℝ)^(-w)) atTop (𝓝 0) :=
    (tendsto_rpow_neg_atTop hw).comp (tendsto_natCast_atTop_atTop (R := ℝ))
  have hScale : Tendsto (fun n : ℕ => (K * D^a) * (n : ℝ)^(-w)) atTop (𝓝 0) := by
    simpa only [mul_zero] using tendsto_const_nhds.mul hVanish
  filter_upwards [eventually_ge_atTop (1 : ℕ), eventually_log_budget_le_rpow ht,
    hScale.eventually_lt_const he] with n hn hL hSmall
  have hnP : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hD0 : 0 ≤ D := zero_le_one.trans hD
  have hFac : 0 ≤ K * (n : ℝ)^p * (D * (n : ℝ)^t)^a := by positivity
  calc
    _ ≤ K * (n : ℝ)^p * (D * (n : ℝ)^t)^a * ((n : ℝ)^t)^b :=
      mul_le_mul_of_nonneg_left
        (pow_le_pow_left₀ (zero_le_one.trans (one_le_logBudget n)) hL b) hFac
    _ = (K * D^a) * ((n : ℝ)^p * ((n : ℝ)^t)^(a + b)) := by
      rw [mul_pow, pow_add]
      ring
    _ = (K * D^a) * (n : ℝ)^(-w) * (n : ℝ) := by
      have hExp : p + t * ((a + b : ℕ) : ℝ) = -w + 1 := by
        unfold w
        ring
      have hPower : (n : ℝ)^p * ((n : ℝ)^t)^(a + b) = (n : ℝ)^(-w) * (n : ℝ) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul hnP.le, ← Real.rpow_add hnP,
          hExp, Real.rpow_add hnP, Real.rpow_one]
      rw [hPower]
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_right hSmall.le hnP.le

end GoldbachB13Mid.Low

end
