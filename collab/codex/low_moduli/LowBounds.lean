import LowAbsolute
import LowScales

/-! Quantitative and asymptotic versions of the rowwise bound. -/

noncomputable section
open Finset Filter
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid

def lowItemsAt (n V : ℕ) : Finset (ℕ × ℕ) :=
  (longPrimeShiftWideItems n).filter fun i => itemStep i ≤ V

def rowMass (n V : ℕ) : ℝ := ∑ i ∈ lowItemsAt n V, ‖remainingOn n {i}‖

theorem rowMass_mono (n : ℕ) {Q V : ℕ} (h : Q ≤ V) : rowMass n Q ≤ rowMass n V := by
  apply sum_le_sum_of_subset_of_nonneg
  · exact fun _ hi => mem_filter.mpr ⟨(mem_filter.mp hi).1, (mem_filter.mp hi).2.trans h⟩
  · exact fun _ _ _ => norm_nonneg _

theorem norm_remainingOn_le_mass {n V : ℕ} {s : Finset (ℕ × ℕ)} (hs : s ⊆ lowItemsAt n V) :
    ‖remainingOn n s‖ ≤ rowMass n V := by
  rw [← remainingOn_singletons]
  exact (norm_sum_le ..).trans (sum_le_sum_of_subset_of_nonneg hs fun _ _ _ => norm_nonneg _)

namespace Low

theorem row_mass_bound {n V : ℕ} (hn : 2 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hMin : longPrimeShiftRemoteModulusCap n ≤ V) (hMax : V ≤ floorPow n (1/2 : ℝ))
    {X : ℝ} (hX : (n : ℝ)^(209/256 : ℝ) ≤ X) (hv : Real.sqrt n * V ≤ X) :
    rowMass n V ≤ 736 * X * divisorMaximum n ^ 6 * logBudget n ^ 6 := by
  have hT := max_one n
  have hL := one_le_logBudget n
  have hT0 := zero_le_one.trans hT
  have hL0 := zero_le_one.trans hL
  have hX0 := (Real.rpow_nonneg (Nat.cast_nonneg _) _).trans hX
  have h := sum_norm_remainingOn_le hn hScale hMin hMax hT (max_div n)
    (show lowItemsAt n V ⊆ longPrimeShiftWideItems n from filter_subset ..)
    (fun _ hi => (mem_filter.mp hi).2)
  refine h.trans ?_
  calc
    _ ≤ 4 * (10 * X * divisorMaximum n ^ 6 * logBudget n ^ 6 +
        174 * X * divisorMaximum n ^ 6 * logBudget n ^ 6) := by gcongr <;> norm_num
    _ = _ := by ring

theorem sqrt_times_pow {n V : ℕ} (hn : 1 ≤ n) {η : ℝ}
    (hV : V ≤ floorPow n (1/2-η)) : Real.sqrt n * V ≤ (n : ℝ)^(1-η) := by
  have hp : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  rw [Real.sqrt_eq_rpow]
  refine (mul_le_mul_of_nonneg_left (low_le_pow hV) (by positivity)).trans_eq ?_
  rw [← Real.rpow_add hp, show (1/2 : ℝ) + (1/2-η) = 1-η by ring]

end Low

/-- Every fixed power below the square root has a power saving. The bound holds
on all large integers and takes norms before summing over the outer rows. -/
theorem rowMass_power_saving {δ : ℝ} (hδ : 0 < δ) :
    ∃ N : ℕ, ∀ n ≥ N, rowMass n (floorPow n (1/2-δ)) ≤
      (n : ℝ)^(1 - min δ (1/1024) / 2) := by
  let η := min δ (1/1024)
  have hη : 0 < η := lt_min hδ (by norm_num)
  have hη' : η ≤ 1/1024 := min_le_right ..
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop (2 : ℕ),
    B13BoundedStepProductSavingProof.eventually_large_high_product_scale,
    Low.loss_small (half_pos hη) 736 (by norm_num)] with n hn hScale hL
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hp := zero_lt_one.trans_le hnR
  have hMin : longPrimeShiftRemoteModulusCap n ≤ floorPow n (1/2-η) :=
    floorPow_mono hn1 (by linarith)
  have hMax : floorPow n (1/2-η) ≤ floorPow n (1/2) :=
    floorPow_mono hn1 (by linarith)
  have hX : (n : ℝ)^(209/256 : ℝ) ≤ (n : ℝ)^(1-η) :=
    Real.rpow_le_rpow_of_exponent_le hnR (by linarith)
  have hV := Low.sqrt_times_pow (V := floorPow n (1/2-η)) hn1 (η := η) le_rfl
  refine (rowMass_mono n (floorPow_mono hn1 (sub_le_sub_left (min_le_left δ (1/1024)) (1/2)))).trans
    ((Low.row_mass_bound hn hScale hMin hMax hX hV).trans ?_)
  have h1 := one_le_logBudget n
  have h2 := zero_le_one.trans h1
  calc
    _ ≤ 736 * (n : ℝ)^(1-η) * divisorMaximum n ^ 6 * logBudget n ^ 7 := by gcongr; norm_num
    _ = (n : ℝ)^(1-η) * (736 * modulusLoss n) := by unfold modulusLoss; ring
    _ ≤ (n : ℝ)^(1-η) * (n : ℝ)^(η/2) := mul_le_mul_of_nonneg_left hL (by positivity)
    _ = (n : ℝ)^(1 - η/2) := by rw [← Real.rpow_add hp, show 1-η+η/2 = 1-η/2 by ring]

/-- A single moving modulus bound, effective given only the two explicit scale checks. -/
theorem rowMass_moving_le {n : ℕ} (hn : 2 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hl : modulusLoss n ≤ (n : ℝ)^(1/1024 : ℝ)) :
    rowMass n (movingCap n) ≤ 736 * (n : ℝ) / logBudget n := by
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hX : (n : ℝ)^(209/256 : ℝ) ≤ n / modulusLoss n := by
    have h := Low.power_div_loss hn1 hl 1
    rw [Real.rpow_one] at h
    exact (Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)).trans h
  have hv : Real.sqrt n * movingCap n ≤ n / modulusLoss n := by
    have h0 := zero_le_one.trans (Low.loss_one n)
    rw [Low.moving_eq hn1 hl]
    refine (mul_le_mul_of_nonneg_left (Nat.floor_le (by positivity)) (Real.sqrt_nonneg _)).trans_eq ?_
    rw [← mul_div_assoc, Real.mul_self_sqrt (Nat.cast_nonneg n)]
  refine (Low.row_mass_bound hn hScale (Low.old_le_moving n) (Low.moving_le_sqrt hn1) hX hv).trans_eq ?_
  have ht := zero_lt_one.trans_le (Low.max_one n)
  have hL := zero_lt_one.trans_le (one_le_logBudget n)
  unfold modulusLoss
  field_simp

theorem rowMass_moving_saving (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N, rowMass n (movingCap n) ≤ e * (n : ℝ) := by
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop (2 : ℕ),
    B13BoundedStepProductSavingProof.eventually_large_high_product_scale,
    Low.loss_small (by norm_num : (0 : ℝ) < 1/1024) 1 zero_le_one,
    Low.log_tends.eventually (eventually_ge_atTop (736/e))] with n hn hScale hl hL
  rw [one_mul] at hl
  refine (rowMass_moving_le hn hScale hl).trans ?_
  rw [mul_comm 736, mul_div_assoc, mul_comm e]
  exact mul_le_mul_of_nonneg_left ((div_le_iff₀ (zero_lt_one.trans_le (one_le_logBudget n))).mpr
    (by rw [mul_comm]; exact (div_le_iff₀ he).mp hL)) (Nat.cast_nonneg _)

end GoldbachB13Mid
end
#print axioms GoldbachB13Mid.rowMass_power_saving
#print axioms GoldbachB13Mid.rowMass_moving_le
#print axioms GoldbachB13Mid.rowMass_moving_saving
