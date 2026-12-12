import LowRows

/-!
A disjoint partition on the original wide set, including the nonprime rows.
The equivalence of the two little-o estimates needs no GRH.
-/

noncomputable section
open Finset Filter
open scoped Classical
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail

namespace GoldbachB13Mid

def lowSieveRegion (n : ℕ) (i : ℕ × ℕ) (a c : ℕ) : Prop :=
  itemStep i ≤ longPrimeShiftRemoteModulusCap n ∧
    a*c ∈ longPrimeShiftSieveProductWindow n

def lowSieveWideKeep (n : ℕ) (i : ℕ × ℕ) (a c : ℕ) : Prop :=
  longPrimeShiftWideRemainingKeep n i a c ∧ lowSieveRegion n i a c

def afterLowSieveKeep (n : ℕ) (i : ℕ × ℕ) (a c : ℕ) : Prop :=
  longPrimeShiftWideRemainingKeep n i a c ∧ ¬ lowSieveRegion n i a c

def lowSieveWideRows (n : ℕ) : ℂ :=
  longPrimeShiftReciprocalWindowRows n (longPrimeShiftWideItems n) (lowSieveWideKeep n) 0 (n-1)

def afterLowSieveRows (n : ℕ) : ℂ :=
  longPrimeShiftReciprocalWindowRows n (longPrimeShiftWideItems n) (afterLowSieveKeep n) 0 (n-1)

/-- Generic partition, including both literal endpoints and the original weights. -/
theorem reciprocal_window_partition (n : ℕ) (s : Finset (ℕ × ℕ))
    (keep part : (ℕ × ℕ) → ℕ → ℕ → Prop) (lo hi : ℕ) :
    longPrimeShiftReciprocalWindowRows n s keep lo hi =
      longPrimeShiftReciprocalWindowRows n s (fun i a c => keep i a c ∧ part i a c) lo hi +
      longPrimeShiftReciprocalWindowRows n s (fun i a c => keep i a c ∧ ¬part i a c) lo hi := by
  unfold longPrimeShiftReciprocalWindowRows
  rw [← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [← mul_add, ← sum_add_distrib]
  apply congrArg (itemCoefficient i * ·)
  refine sum_congr rfl fun a _ => ?_
  rw [← mul_add]
  apply congrArg (leftDivisorWeight n a * ·)
  simp only [sum_filter, ← sum_add_distrib]
  refine sum_congr rfl fun c _ => ?_
  by_cases h : part i a c <;> simp [h]

theorem wideRemainingRows_split_low (n : ℕ) :
    longPrimeShiftWideRemainingRows n = lowSieveWideRows n + afterLowSieveRows n :=
  reciprocal_window_partition n _ (longPrimeShiftWideRemainingKeep n) (lowSieveRegion n) 0 (n-1)

namespace Low

/-- For a compatible prime row in this slice the product cutoff and coprimality
follow automatically. The remote interval starts strictly above our top endpoint. -/
theorem keep_iff {n : ℕ} (hn : 1 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    {i : ℕ × ℕ} (hi : i ∈ longPrimeShiftRemoteItems n)
    {a c : ℕ} (hc : c ∈ longPrimeShiftCompatibleCofactors n i a) :
    lowSieveWideKeep n i a c ↔ a*c ∈ longPrimeShiftSieveProductWindow n := by
  refine ⟨fun h => h.2.2, fun hw => ?_⟩
  have hp := (largeStepItem_data (longPrimeShiftRemoteItems_subset_largeStep n hi)).1.2.2.1
  exact ⟨⟨⟨longPrimeShiftSieve_product_gt hn hScale hi hw,
      fun h => (mem_Ioc.mp h.2).1.not_ge (mem_Ioc.mp hw).2⟩,
    hp.coprime_iff_not_dvd.mpr (mem_filter.mp hc).2.2.2⟩, (mem_filter.mp hi).2, hw⟩

theorem prime_slice {n : ℕ} (hn : 1 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ)) :
    longPrimeShiftReciprocalWindowRows n (retainedLongPrimeShiftItems n)
      (lowSieveWideKeep n) 0 (n-1) = longPrimeShiftSieveRows n := by
  unfold longPrimeShiftSieveRows longPrimeShiftReciprocalWindowRows longPrimeShiftRemoteItems
  rw [sum_filter]
  refine sum_congr rfl fun i hi => ?_
  by_cases hv : itemStep i ≤ longPrimeShiftRemoteModulusCap n
  · rw [ite_eq_left hv]
    apply congrArg (itemCoefficient i * ·)
    refine sum_congr rfl fun a _ => congrArg (leftDivisorWeight n a * ·) ?_
    refine sum_congr ?_ fun _ _ => rfl
    ext c
    simp only [mem_filter]
    exact and_congr_right fun hc => keep_iff hn hScale (mem_filter.mpr ⟨hi, hv⟩) hc
  · rw [ite_eq_right hv]
    have hEmpty (a : ℕ) :
        (longPrimeShiftCompatibleCofactors n i a).filter (lowSieveWideKeep n i a) = ∅ := by
      ext c
      simp [lowSieveWideKeep, lowSieveRegion, hv]
    simp [hEmpty]

theorem wide_close (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ keep : (ℕ × ℕ) → ℕ → ℕ → Prop,
      ‖longPrimeShiftReciprocalWindowRows n (longPrimeShiftWideItems n) keep 0 (n-1) -
        longPrimeShiftReciprocalWindowRows n (retainedLongPrimeShiftItems n) keep 0 (n-1)‖ ≤
        e * (n : ℝ) := by
  obtain ⟨D, hD, hDiv⟩ := divisor_envelope_for_power 1024 (by norm_num)
  have hGrowth : ∀ᶠ n : ℕ in atTop,
      10 * (n : ℝ)^(209 / 256 : ℝ) * (D * (n : ℝ)^(1 / 1024 : ℝ))^5 *
        (logBudget n)^3 ≤ e * (n : ℝ) :=
    eventually_power_log_budget_at_exponent (show (0 : ℝ) < 1/1024 by norm_num)
      (show (209/256 : ℝ) + (1/1024 : ℝ) * ((5+3 : ℕ) : ℝ) < 1 by norm_num)
      hD (by norm_num) he
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop (2 : ℕ), hGrowth] with n hn hG
  intro keep
  have hT : 0 ≤ D * (n : ℝ)^(1/1024 : ℝ) :=
    mul_nonneg (zero_le_one.trans hD) (Real.rpow_nonneg (Nat.cast_nonneg _) _)
  exact (norm_longPrimeShiftReciprocalWindowRows_wide_sub_prime_le hn keep hT (hDiv n)).trans hG

/-- Transfer in either direction when the complex difference is small. -/
theorem small_iff {A B : ℕ → ℂ}
    (h : ∀ e : ℝ, 0 < e → ∃ N : ℕ, ∀ n ≥ N, ‖A n - B n‖ ≤ e * (n : ℝ)) :
    eventually_small_real_part_on_even A ↔ eventually_small_real_part_on_even B := by
  have hOne (f g : ℕ → ℂ)
      (hD : ∀ e : ℝ, 0 < e → ∃ N : ℕ, ∀ n ≥ N, ‖f n - g n‖ ≤ e * (n : ℝ))
      (hf : eventually_small_real_part_on_even f) : eventually_small_real_part_on_even g := by
    intro e he
    obtain ⟨N₁, h₁⟩ := hD (e/2) (by positivity)
    obtain ⟨N₂, h₂⟩ := hf (e/2) (by positivity)
    refine ⟨max N₁ N₂, fun n hn hEven => ?_⟩
    have hB := (Complex.abs_re_le_norm _).trans (h₁ n (by omega))
    rw [Complex.sub_re] at hB
    have hA := h₂ n (by omega) hEven
    rw [abs_le] at hA hB ⊢
    constructor <;> linarith
  refine ⟨hOne A B h, hOne B A ?_⟩
  intro e he
  obtain ⟨N, hN⟩ := h e he
  exact ⟨N, fun n hn => (norm_sub_rev _ _).trans_le (hN n hn)⟩

end Low

theorem lowSieveWideRows_norm_saving (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N, ‖lowSieveWideRows n‖ ≤ e * (n : ℝ) := by
  obtain ⟨N₁, h₁⟩ := Low.wide_close (e/2) (by positivity)
  obtain ⟨N₂, h₂⟩ := longPrimeShiftSieveRows_norm_saving (e/2) (by positivity)
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop (1 : ℕ), eventually_ge_atTop N₁, eventually_ge_atTop N₂,
    B13BoundedStepProductSavingProof.eventually_large_high_product_scale] with n hn hn₁ hn₂ hScale
  have hD := h₁ n hn₁ (lowSieveWideKeep n)
  rw [Low.prime_slice hn hScale] at hD
  calc
    _ = ‖lowSieveWideRows n - longPrimeShiftSieveRows n + longPrimeShiftSieveRows n‖ := by
      rw [sub_add_cancel]
    _ ≤ _ := (norm_add_le ..).trans ((add_le_add hD (h₂ n hn₂)).trans_eq (by ring))

theorem wideRemainingRows_small_iff_afterLowSieve :
    eventually_small_real_part_on_even longPrimeShiftWideRemainingRows ↔
      eventually_small_real_part_on_even afterLowSieveRows := by
  apply Low.small_iff
  intro e he
  obtain ⟨N, hN⟩ := lowSieveWideRows_norm_saving e he
  refine ⟨N, fun n hn => ?_⟩
  rw [wideRemainingRows_split_low, add_sub_cancel_right]
  exact hN n hn

theorem receipt_of_afterLowSieve (hGRH : Goldbach.GRH)
    (h : eventually_small_real_part_on_even afterLowSieveRows) : receiptStatement :=
  receipt_of_wide_remaining_large_prime_shift_bound hGRH
    (wideRemainingRows_small_iff_afterLowSieve.mpr h)

end GoldbachB13Mid

end

#print axioms GoldbachB13Mid.wideRemainingRows_split_low
#print axioms GoldbachB13Mid.lowSieveWideRows_norm_saving
#print axioms GoldbachB13Mid.wideRemainingRows_small_iff_afterLowSieve
#print axioms GoldbachB13Mid.receipt_of_afterLowSieve
