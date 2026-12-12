import LowItem

/-! Uniform transfer, including when the outer rows are reweighted.
The analytic estimates are applied on the selected rows before taking the
four real and imaginary sign classes. -/

noncomputable section
open Finset Filter
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid
namespace Low

def chosen (n : ℕ) (s : Finset Item) := (retainedLongPrimeShiftItems n).filter fun i => i ∈ s

def chosenLow (n : ℕ) (s : Finset Item) := (chosen n s).filter fun i => itemStep i ≤ movingCap n

def chosenExceptional (n : ℕ) (s : Finset Item) :=
  (chosen n s).filter fun i => movingCap n < itemStep i ∧ gcdCap n < n.gcd (itemStep i)

def chosenHigh {n : ℕ} (hn : 1 ≤ n) (s : Finset Item) := selectZone (highZone hn) s

theorem chosen_split {n : ℕ} (hn : 1 ≤ n) (s : Finset Item) :
    remainingOn n (chosen n s) = remainingOn n (chosenLow n s) +
      remainingOn n (chosenExceptional n s) + remainingOn n (chosenHigh hn s).items := by
  rw [← remainingOn_singletons n (chosen n s), ← remainingOn_singletons n (chosenLow n s),
    ← remainingOn_singletons n (chosenExceptional n s), ← remainingOn_singletons n (chosenHigh hn s).items]
  simp only [chosenHigh, selected_items, highZone, primeAbove, chosenExceptional, chosenLow, chosen,
    sum_filter, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  by_cases hi : i ∈ s
  · by_cases hv : itemStep i ≤ movingCap n
    · simp [hi,hv,not_lt.mpr hv]
    · by_cases hg : n.gcd (itemStep i) ≤ gcdCap n
      · simp [hi,hv,hg,lt_of_not_ge hv,not_lt.mpr hg]
      · simp [hi,hv,hg,lt_of_not_ge hv,lt_of_not_ge hg]
  · simp [hi]

theorem chosen_wide {n : ℕ} (hn : 2 ≤ n) {s : Finset Item} (hs : s ⊆ longPrimeShiftWideItems n) :
    ‖remainingOn n s - remainingOn n (chosen n s)‖ ≤
      10 * (n : ℝ)^(209/256 : ℝ) * divisorMaximum n ^ 5 * logBudget n ^ 3 := by
  let P (i : Item) := i ∈ s
  have hP : (longPrimeShiftWideItems n).filter P = s := by
    ext i
    exact mem_filter.trans ⟨fun h => h.2, fun h => ⟨hs h,h⟩⟩
  have hw := norm_longPrimeShiftReciprocalWindowRows_wide_sub_prime_le hn
    (fun i a c => longPrimeShiftWideRemainingKeep n i a c ∧ P i)
    (zero_le_one.trans (max_one n)) (max_div n)
  rw [← clip, ← clip, hP] at hw
  exact hw

theorem chosen_exceptional {n : ℕ} (hn : 1 ≤ n) (s : Finset Item) :
    ‖remainingOn n (chosenExceptional n s)‖ ≤ 2 * (n : ℝ) / logBudget n := by
  have he : chosenExceptional n s ⊆ largeStepItems n :=
    (filter_subset ..).trans ((filter_subset ..).trans (retained_sub n))
  have hG := large_gcd_mass hn he (fun _ hi => (mem_filter.mp hi).2.2) (longPrimeShiftWideRemainingKeep n)
  rw [← remainingOn_singletons]
  exact (norm_sum_le ..).trans hG

theorem chosen_projection {n : ℕ} (hn : 2 ≤ n) (h1 : 1 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hl : modulusLoss n ≤ (n : ℝ)^(1/1024 : ℝ)) (s : Finset Item) :
    ‖remainingOn n (chosenHigh h1 s).items - (arithmeticOn n s : ℂ)‖ ≤
      93 * ((n : ℝ)/modulusLoss n) * divisorMaximum n ^ 6 * logBudget n ^ 6 := by
  let u := chosenHigh h1 s
  have he : remainingOn n u.items = shortPrime u + tailPrime u := by
    have hH (i : Item) (hi : i ∈ u.items) : longPrimeShiftRemoteModulusCap n < itemStep i :=
      (old_le_moving n).trans_lt (mem_filter.mp (mem_filter.mp (mem_filter.mp hi).1).1).2
    rw [remaining_high_eq u hH, split_all]
    rfl
  have hp := projection_bound hn hScale ((modeCap_le n).trans (moving_le_n h1))
    u (max_one n) (max_div n) (early_scale n) (mid_scale h1 hl)
  rw [spectral_arithmetic h1, ← he] at hp
  rw [arithmeticOn, dite_eq_left h1]
  exact hp

end Low

/-- Any subset of outer rows can be replaced at once, with uniform error. -/
theorem remainingOn_sub_arithmetic_le {n : ℕ} (hn : 2 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hl : modulusLoss n ≤ (n : ℝ)^(1/1024 : ℝ))
    {s : Finset (ℕ × ℕ)} (hs : s ⊆ longPrimeShiftWideItems n) :
    ‖remainingOn n s - (arithmeticOn n s : ℂ)‖ ≤ 279 * (n : ℝ) / logBudget n := by
  have h1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast h1
  let T := divisorMaximum n
  let L := logBudget n
  let X := (n : ℝ)/modulusLoss n
  have hT : 1 ≤ T := Low.max_one n
  have hL : 1 ≤ L := one_le_logBudget n
  have hT0 := zero_lt_one.trans_le hT
  have hL0 := zero_lt_one.trans_le hL
  have hX0 : 0 ≤ X := by
    have hF := zero_lt_one.trans_le (Low.loss_one n)
    unfold X
    positivity
  have hX : (n : ℝ)^(209/256 : ℝ) ≤ X := by
    have h := Low.power_div_loss h1 hl 1
    rw [Real.rpow_one] at h
    exact (Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)).trans h
  have hx : X * T^6 * L^6 = (n : ℝ) / L := by
    change ((n : ℝ)/(T^6*L^7)) * T^6 * L^6 = _
    field_simp
  have hw := Low.chosen_wide hn hs
  have hlo := remainingOn_retained_le hn hScale (Low.old_le_moving n) (Low.moving_le_sqrt h1) hT
    (Low.max_div n) (show Low.chosenLow n s ⊆ retainedLongPrimeShiftItems n from
      (filter_subset ..).trans (filter_subset ..)) (fun _ hi => (mem_filter.mp hi).2)
  have hg := Low.chosen_exceptional h1 s
  have hh := Low.chosen_projection hn h1 hScale hl s
  have hDiff : remainingOn n s - (arithmeticOn n s : ℂ) =
      (remainingOn n s - remainingOn n (Low.chosen n s)) +
        remainingOn n (Low.chosenLow n s) + remainingOn n (Low.chosenExceptional n s) +
        (remainingOn n (Low.chosenHigh h1 s).items - (arithmeticOn n s : ℂ)) := by
    rw [Low.chosen_split h1]
    abel
  rw [hDiff]
  refine (norm_add_le ..).trans ((add_le_add ((norm_add_le ..).trans
    (add_le_add ((norm_add_le ..).trans (add_le_add hw hlo)) hg)) hh).trans ?_)
  have hm : Real.sqrt n * movingCap n ≤ X := Low.mid_scale h1 hl
  change 10 * (n : ℝ)^(209/256 : ℝ) * T^5 * L^3 +
    174 * (Real.sqrt n * movingCap n) * T^6 * L^6 + 2 * (n : ℝ)/L +
    93 * X * T^6 * L^6 ≤ 279 * (n : ℝ)/L
  calc
    _ ≤ 10 * X * T^6 * L^6 + 174 * X * T^6 * L^6 + 2 * (n : ℝ)/L +
        93 * X * T^6 * L^6 := by gcongr <;> norm_num
    _ = 277 * (X * T^6 * L^6) + 2 * (n : ℝ)/L := by ring
    _ = _ := by rw [hx]; ring

theorem wideRemainingRows_sub_arithmetic_le {n : ℕ} (hn : 2 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hl : modulusLoss n ≤ (n : ℝ)^(1/1024 : ℝ)) :
    ‖longPrimeShiftWideRemainingRows n - (arithmeticRows n : ℂ)‖ ≤
      279 * (n : ℝ)/logBudget n := by
  rw [arithmeticRows_eq_sum, arithmeticOn_singletons]
  exact remainingOn_sub_arithmetic_le hn hScale hl (Finset.Subset.refl _)

/-- Norms are taken separately for each (b,d) row. -/
theorem row_replacement_le {n : ℕ} (hn : 2 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hl : modulusLoss n ≤ (n : ℝ)^(1/1024 : ℝ)) :
    (∑ i ∈ longPrimeShiftWideItems n, ‖remainingOn n {i} - (arithmeticItem n i : ℂ)‖) ≤
      1116 * (n : ℝ) / logBudget n := by
  have h : 4 * (279 * (n : ℝ)/logBudget n) = 1116 * (n : ℝ)/logBudget n := by ring
  rw [← h]
  apply Low.complex_l1
  intro s hs
  rw [sum_sub_distrib, remainingOn_singletons, ← Complex.ofReal_sum, arithmeticOn_singletons]
  exact remainingOn_sub_arithmetic_le hn hScale hl hs

theorem row_replacement_saving (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N,
      (∑ i ∈ longPrimeShiftWideItems n, ‖remainingOn n {i} - (arithmeticItem n i : ℂ)‖) ≤
        e * (n : ℝ) := by
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop (2 : ℕ),
    B13BoundedStepProductSavingProof.eventually_large_high_product_scale,
    Low.loss_small (by norm_num : (0 : ℝ) < 1/1024) 1 zero_le_one,
    Low.log_tends.eventually (eventually_ge_atTop (1116/e))] with n hn hScale hl hL
  rw [one_mul] at hl
  refine (row_replacement_le hn hScale hl).trans ?_
  rw [mul_comm 1116, mul_div_assoc, mul_comm e]
  exact mul_le_mul_of_nonneg_left ((div_le_iff₀ (zero_lt_one.trans_le (one_le_logBudget n))).mpr
    (by rw [mul_comm]; exact (div_le_iff₀ he).mp hL)) (Nat.cast_nonneg _)

/-- The same N works for all complex weights bounded by one. -/
theorem weighted_replacement_saving (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ z : (ℕ × ℕ) → ℂ, (∀ i ∈ longPrimeShiftWideItems n, ‖z i‖ ≤ 1) →
      ‖(∑ i ∈ longPrimeShiftWideItems n, z i * remainingOn n {i}) -
        (∑ i ∈ longPrimeShiftWideItems n, z i * (arithmeticItem n i : ℂ))‖ ≤ e * (n : ℝ) := by
  obtain ⟨N,hN⟩ := row_replacement_saving e he
  refine ⟨N, fun n hn z hz => ?_⟩
  rw [← sum_sub_distrib]
  refine (norm_sum_le ..).trans (le_trans ?_ (hN n hn))
  refine sum_le_sum fun i hi => ?_
  rw [← mul_sub, norm_mul]
  exact mul_le_of_le_one_left (norm_nonneg _) (hz i hi)

end GoldbachB13Mid
end

#print axioms GoldbachB13Mid.remainingOn_sub_arithmetic_le
#print axioms GoldbachB13Mid.wideRemainingRows_sub_arithmetic_le
#print axioms GoldbachB13Mid.row_replacement_le
#print axioms GoldbachB13Mid.row_replacement_saving
#print axioms GoldbachB13Mid.weighted_replacement_saving
