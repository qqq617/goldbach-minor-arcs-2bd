import LowProjection
import LowSparse

/-! Conditional receipt with only high original moduli and high reduced denominators. -/

noncomputable section
open Finset Filter
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid

def modeCap (n : ℕ) : ℕ := ⌊(movingCap n : ℝ) / modulusLoss n⌋₊

namespace Low

theorem modeCap_le (n : ℕ) : modeCap n ≤ movingCap n :=
  Nat.floor_le_of_le (div_le_self (Nat.cast_nonneg _) (loss_one n))

theorem moving_le_n {n : ℕ} (hn : 1 ≤ n) : movingCap n ≤ n := by
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  exact (moving_le_sqrt hn).trans (Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num)))

theorem moving_positive {n : ℕ} (hn : 1 ≤ n) : 0 < movingCap n := by
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  exact lt_of_lt_of_le (show 0 < longPrimeShiftRemoteModulusCap n from
    Nat.le_floor (Real.one_le_rpow hnR (by norm_num))) (old_le_moving n)

theorem early_scale (n : ℕ) :
    ((n/movingCap n : ℕ) : ℝ) * modeCap n ≤ (n : ℝ) / modulusLoss n := by
  have hF := zero_lt_one.trans_le (loss_one n)
  have hw : ((n/movingCap n : ℕ) : ℝ) * movingCap n ≤ (n : ℝ) := by
    exact_mod_cast Nat.div_mul_le_self n (movingCap n)
  have hq : (modeCap n : ℝ) ≤ (movingCap n : ℝ) / modulusLoss n := Nat.floor_le (by positivity)
  refine (mul_le_mul_of_nonneg_left hq (Nat.cast_nonneg _)).trans ?_
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_right hw hF.le

theorem mid_scale {n : ℕ} (hn : 1 ≤ n) (hl : modulusLoss n ≤ (n : ℝ)^(1/1024 : ℝ)) :
    Real.sqrt n * movingCap n ≤ (n : ℝ) / modulusLoss n := by
  have h0 := zero_le_one.trans (loss_one n)
  rw [moving_eq hn hl]
  refine (mul_le_mul_of_nonneg_left (Nat.floor_le (by positivity)) (Real.sqrt_nonneg _)).trans_eq ?_
  rw [← mul_div_assoc, Real.mul_self_sqrt (Nat.cast_nonneg n)]

def primeAbove (n : ℕ) : Finset Item :=
  (retainedLongPrimeShiftItems n).filter fun i => movingCap n < itemStep i

def highZone {n : ℕ} (hn : 1 ≤ n) : Zone n where
  V := movingCap n
  items := (primeAbove n).filter fun i => n.gcd (itemStep i) ≤ gcdCap n
  edge := floorPow n (11/12 : ℝ)
  minV := old_le_moving n
  maxV := moving_le_sqrt hn
  sub := (filter_subset ..).trans ((filter_subset ..).trans (retained_sub n))
  above := le_rfl

theorem highZone_start {n : ℕ} (hn : 1 ≤ n) :
    remainingOn n (highZone hn).items = shortPrime (highZone hn) + tailPrime (highZone hn) := by
  rw [remaining_high_eq (highZone hn) (fun _ hi =>
    (old_le_moving n).trans_lt (mem_filter.mp (mem_filter.mp hi).1).2), split_all]
  rfl

theorem highZone_wide {n : ℕ} (hn : 2 ≤ n) {hn1 : 1 ≤ n}
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖movingHighRows n - remainingOn n (highZone hn1).items‖ ≤
      10 * (n : ℝ)^(209/256 : ℝ) * T^5 * (logBudget n)^3 + 2 * (n : ℝ) / logBudget n := by
  have hp : ‖movingHighRows n - remainingOn n (primeAbove n)‖ ≤
      10 * (n : ℝ)^(209/256 : ℝ) * T^5 * (logBudget n)^3 := by
    unfold movingHighRows highRowsAt primeAbove remainingOn
    simp only [clip]
    exact norm_longPrimeShiftReciprocalWindowRows_wide_sub_prime_le hn _ (zero_le_one.trans hT) hDiv
  let E := (primeAbove n).filter fun i => gcdCap n < n.gcd (itemStep i)
  have hs : E ⊆ largeStepItems n := (filter_subset ..).trans ((filter_subset ..).trans (retained_sub n))
  have hG := large_gcd_mass hn1 hs (fun _ hi => (mem_filter.mp hi).2) (longPrimeShiftWideRemainingKeep n)
  have he : remainingOn n (primeAbove n) - remainingOn n (highZone hn1).items = remainingOn n E := by
    rw [← remainingOn_singletons, ← remainingOn_singletons n (highZone hn1).items, ← remainingOn_singletons n E]
    simp only [highZone, E, sum_filter, ← sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    by_cases h : n.gcd (itemStep i) ≤ gcdCap n
    · simp [h, not_lt.mpr h]
    · simp [h, lt_of_not_ge h]
  refine (norm_sub_le_norm_sub_add_norm_sub _ _ _).trans (add_le_add hp ?_)
  rw [he, ← remainingOn_singletons]
  exact (norm_sum_le ..).trans hG

end Low

/-- Both cutoffs dominate every fixed power strictly below one half. -/
theorem modeCap_dominates {δ : ℝ} (hδ : 0 < δ) :
    ∃ N : ℕ, ∀ n ≥ N, floorPow n (1/2-δ) ≤ modeCap n := by
  obtain ⟨N,hN⟩ := movingCap_dominates (half_pos hδ)
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop (1 : ℕ), eventually_ge_atTop N,
    Low.loss_small (half_pos hδ) 2 (by norm_num)] with n hn hN' hL
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hp := zero_lt_one.trans_le hnR
  have hV : (1 : ℝ) ≤ movingCap n := by exact_mod_cast Low.moving_positive hn
  have hFloor : (floorPow n (1/2-δ/2) : ℝ) ≤ movingCap n := by exact_mod_cast hN n hN'
  have hP : (n : ℝ)^(1/2-δ/2) < (floorPow n (1/2-δ/2) : ℝ) + 1 := Nat.lt_floor_add_one _
  apply Nat.floor_mono
  apply (le_div_iff₀ (zero_lt_one.trans_le (Low.loss_one n))).mpr
  have h := mul_le_mul_of_nonneg_left hL (Real.rpow_nonneg (Nat.cast_nonneg n) (1/2-δ))
  rw [← Real.rpow_add hp, show 1/2-δ+δ/2 = 1/2-δ/2 by ring] at h
  linarith only [h, hP, hV, hFloor]

def highFrequencyRows (n : ℕ) : ℂ :=
  if hn : 1 ≤ n then Low.spectralSum (Low.highZone hn) (modeCap n) else 0

theorem movingHighRows_sub_frequency_le {n : ℕ} (hn : 2 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hl : modulusLoss n ≤ (n : ℝ)^(1/1024 : ℝ)) :
    ‖movingHighRows n - highFrequencyRows n‖ ≤ 105 * (n : ℝ) / logBudget n := by
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  let X := (n : ℝ) / modulusLoss n
  let T := divisorMaximum n
  let L := logBudget n
  have hL : 1 ≤ L := one_le_logBudget n
  have hT : 1 ≤ T := Low.max_one n
  have hL0 := zero_lt_one.trans_le hL
  have hT0 := zero_lt_one.trans_le hT
  have hF := zero_lt_one.trans_le (Low.loss_one n)
  have hX0 : 0 ≤ X := by unfold X; positivity
  have hX : (n : ℝ)^(209/256 : ℝ) ≤ X := by
    have h := Low.power_div_loss hn1 hl 1
    rw [Real.rpow_one] at h
    exact (Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)).trans h
  have hw := Low.highZone_wide hn (hn1 := hn1) hT (Low.max_div n)
  have hp := Low.projection_bound hn hScale ((Low.modeCap_le n).trans (Low.moving_le_n hn1))
    (Low.highZone hn1) hT (Low.max_div n) (Low.early_scale n) (Low.mid_scale hn1 hl)
  rw [Low.highZone_start] at hw
  rw [highFrequencyRows, dite_eq_left hn1]
  refine (norm_sub_le_norm_sub_add_norm_sub _ _ _).trans ((add_le_add hw hp).trans ?_)
  change 10 * (n : ℝ)^(209/256 : ℝ) * T^5 * L^3 + 2 * (n : ℝ)/L +
    93 * X * T^6 * L^6 ≤ 105 * (n : ℝ) / L
  have hx : X * T^6 * L^6 = (n : ℝ) / L := by
    change ((n : ℝ)/(T^6*L^7)) * T^6 * L^6 = _
    field_simp
  calc
    _ ≤ 10 * X * T^6 * L^6 + 2 * (n : ℝ)/L + 93 * X * T^6 * L^6 := by gcongr <;> norm_num
    _ = 103 * (X * T^6 * L^6) + 2 * (n : ℝ)/L := by ring
    _ = _ := by rw [hx]; ring

theorem movingHighRows_sub_frequency_saving (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N, ‖movingHighRows n - highFrequencyRows n‖ ≤ e * (n : ℝ) := by
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop (2 : ℕ),
    B13BoundedStepProductSavingProof.eventually_large_high_product_scale,
    Low.loss_small (by norm_num : (0 : ℝ) < 1/1024) 1 zero_le_one,
    Low.log_tends.eventually (eventually_ge_atTop (105/e))] with n hn hScale hl hL
  rw [one_mul] at hl
  refine (movingHighRows_sub_frequency_le hn hScale hl).trans ?_
  rw [mul_comm 105, mul_div_assoc, mul_comm e]
  exact mul_le_mul_of_nonneg_left ((div_le_iff₀ (zero_lt_one.trans_le (one_le_logBudget n))).mpr
    (by rw [mul_comm]; exact (div_le_iff₀ he).mp hL)) (Nat.cast_nonneg _)

theorem wideRemainingRows_small_iff_highFrequency :
    eventually_small_real_part_on_even longPrimeShiftWideRemainingRows ↔
      eventually_small_real_part_on_even highFrequencyRows :=
  wideRemainingRows_small_iff_movingHigh.trans (Low.small_iff movingHighRows_sub_frequency_saving)

theorem receipt_of_high_frequency_bound (hGRH : Goldbach.GRH)
    (h : eventually_small_real_part_on_even highFrequencyRows) : receiptStatement :=
  receipt_of_wide_remaining_large_prime_shift_bound hGRH
    (wideRemainingRows_small_iff_highFrequency.mpr h)

end GoldbachB13Mid
end

#print axioms GoldbachB13Mid.modeCap_dominates
#print axioms GoldbachB13Mid.movingHighRows_sub_frequency_le
#print axioms GoldbachB13Mid.movingHighRows_sub_frequency_saving
#print axioms GoldbachB13Mid.wideRemainingRows_small_iff_highFrequency
#print axioms GoldbachB13Mid.receipt_of_high_frequency_bound
