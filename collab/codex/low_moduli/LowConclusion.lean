import LowBounds

/-! Exact high-modulus residuals for the conditional B13 receipt. -/

noncomputable section
open Finset Filter
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid

def lowRowsAt (n V : ℕ) : ℂ := remainingOn n (lowItemsAt n V)

def highRowsAt (n V : ℕ) : ℂ :=
  remainingOn n ((longPrimeShiftWideItems n).filter fun i => V < itemStep i)

theorem wideRemainingRows_split_at (n V : ℕ) :
    longPrimeShiftWideRemainingRows n = lowRowsAt n V + highRowsAt n V := by
  unfold longPrimeShiftWideRemainingRows lowRowsAt highRowsAt lowItemsAt remainingOn
    longPrimeShiftReciprocalWindowRows
  rw [sum_filter, sum_filter, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  by_cases hi : itemStep i ≤ V
  · simp [hi, not_lt.mpr hi]
  · simp [hi, lt_of_not_ge hi]

/-- Once V is at least the original cap, no additional remote exclusion is needed. -/
theorem highRowsAt_eq {n V : ℕ} (hV : longPrimeShiftRemoteModulusCap n ≤ V) :
    highRowsAt n V = longPrimeShiftReciprocalWindowRows n (longPrimeShiftWideItems n)
      (fun i a c => V < itemStep i ∧ longPrimeShiftLargeProduct n i a c ∧ i.1.Coprime (a*c))
      0 (n-1) := by
  unfold highRowsAt remainingOn
  rw [Low.clip]
  congr 1
  funext i a c
  apply propext
  exact ⟨fun h => ⟨h.2, h.1.1.1, h.1.2⟩,
    fun h => ⟨⟨⟨h.2.1, fun e => (e.1.trans hV).not_gt h.1⟩, h.2.2⟩, h.1⟩⟩

theorem lowRowsAt_norm_saving (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ V ≤ movingCap n, ‖lowRowsAt n V‖ ≤ e * (n : ℝ) := by
  obtain ⟨N,hN⟩ := rowMass_moving_saving e he
  exact ⟨N, fun n hn V hV =>
    (norm_remainingOn_le_mass (Finset.Subset.refl (lowItemsAt n V))).trans
      ((rowMass_mono n hV).trans (hN n hn))⟩

theorem wideRemainingRows_small_iff_at {V : ℕ → ℕ} (hV : ∀ᶠ n in atTop, V n ≤ movingCap n) :
    eventually_small_real_part_on_even longPrimeShiftWideRemainingRows ↔
      eventually_small_real_part_on_even (fun n => highRowsAt n (V n)) := by
  apply Low.small_iff
  intro e he
  obtain ⟨N, hN⟩ := lowRowsAt_norm_saving e he
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop N, hV] with n hn hv
  rw [wideRemainingRows_split_at n (V n), add_sub_cancel_right]
  exact hN n hn _ hv

theorem wideRemainingRows_small_iff_power {δ : ℝ} (hδ : 0 < δ) :
    eventually_small_real_part_on_even longPrimeShiftWideRemainingRows ↔
      eventually_small_real_part_on_even (fun n => highRowsAt n (floorPow n (1/2-δ))) :=
  wideRemainingRows_small_iff_at (eventually_atTop.mpr (movingCap_dominates hδ))

def lowModulusRows (n : ℕ) : ℂ := lowRowsAt n (longPrimeShiftRemoteModulusCap n)
def highModulusRows (n : ℕ) : ℂ := highRowsAt n (longPrimeShiftRemoteModulusCap n)
def movingHighRows (n : ℕ) : ℂ := highRowsAt n (movingCap n)

theorem wideRemainingRows_split_modulus (n : ℕ) :
    longPrimeShiftWideRemainingRows n = lowModulusRows n + highModulusRows n :=
  wideRemainingRows_split_at n _

theorem lowModulusRows_norm_saving (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N, ‖lowModulusRows n‖ ≤ e * (n : ℝ) := by
  obtain ⟨N,hN⟩ := lowRowsAt_norm_saving e he
  exact ⟨N, fun n hn => hN n hn _ (Low.old_le_moving n)⟩

theorem wideRemainingRows_small_iff_highModulus :
    eventually_small_real_part_on_even longPrimeShiftWideRemainingRows ↔
      eventually_small_real_part_on_even highModulusRows :=
  wideRemainingRows_small_iff_at (V := longPrimeShiftRemoteModulusCap)
    (Eventually.of_forall Low.old_le_moving)

theorem movingHighRows_eq (n : ℕ) :
    movingHighRows n = longPrimeShiftReciprocalWindowRows n (longPrimeShiftWideItems n)
      (fun i a c => movingCap n < itemStep i ∧ longPrimeShiftLargeProduct n i a c ∧
        i.1.Coprime (a*c)) 0 (n-1) :=
  highRowsAt_eq (Low.old_le_moving n)

theorem wideRemainingRows_small_iff_movingHigh :
    eventually_small_real_part_on_even longPrimeShiftWideRemainingRows ↔
      eventually_small_real_part_on_even movingHighRows :=
  wideRemainingRows_small_iff_at (V := movingCap) (Eventually.of_forall fun _ => le_rfl)

theorem receipt_of_high_modulus_bound (hGRH : Goldbach.GRH)
    (h : eventually_small_real_part_on_even highModulusRows) : receiptStatement :=
  receipt_of_wide_remaining_large_prime_shift_bound hGRH
    (wideRemainingRows_small_iff_highModulus.mpr h)

theorem receipt_of_moving_high_bound (hGRH : Goldbach.GRH)
    (h : eventually_small_real_part_on_even movingHighRows) : receiptStatement :=
  receipt_of_wide_remaining_large_prime_shift_bound hGRH
    (wideRemainingRows_small_iff_movingHigh.mpr h)

end GoldbachB13Mid
end

#print axioms GoldbachB13Mid.wideRemainingRows_split_at
#print axioms GoldbachB13Mid.highRowsAt_eq
#print axioms GoldbachB13Mid.lowModulusRows_norm_saving
#print axioms GoldbachB13Mid.wideRemainingRows_small_iff_power
#print axioms GoldbachB13Mid.wideRemainingRows_small_iff_highModulus
#print axioms GoldbachB13Mid.movingHighRows_eq
#print axioms GoldbachB13Mid.wideRemainingRows_small_iff_movingHigh
#print axioms GoldbachB13Mid.receipt_of_moving_high_bound
