import LowShortRows

/-! Arbitrary modulus subsets, with a movable cap, up to the 11/12 product cutoff. -/

noncomputable section
open Finset Filter B13BoundedStepProductSavingProof
open B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail
open scoped Classical

namespace GoldbachB13Mid
namespace Low

theorem geometry {n : ℕ} (hn : 1 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ)) :
    floorPow n (11/12 : ℝ) ≤ (floorPow n (111/256 : ℝ) + 1) * longPrimeShiftRemoteModulusCap n := by
  let V := longPrimeShiftRemoteModulusCap n
  let B := floorPow n (111/256 : ℝ) + 1
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hnP := zero_lt_one.trans_le hnR
  have hB : (n : ℝ)^(111/256 : ℝ) ≤ B := (low_pow_lt (Nat.lt_succ_self _)).le
  have hV0 : 0 < V := Nat.le_floor (Real.one_le_rpow hnR (by norm_num))
  have hV1 : (1 : ℝ) ≤ V := by exact_mod_cast hV0
  have hV : (n : ℝ)^(511/1024 : ℝ) ≤ 2 * V := by
    have hF : (n : ℝ)^(511/1024 : ℝ) < (V : ℝ) + 1 := Nat.lt_floor_add_one _
    linarith
  have h : 2 * (floorPow n (11/12 : ℝ) : ℝ) ≤ 2 * ((B : ℝ)*V) := by
    calc
      _ ≤ (n : ℝ)^(1/1024 : ℝ) * (n : ℝ)^(11/12 : ℝ) :=
        mul_le_mul hScale (Nat.floor_le (by positivity)) (Nat.cast_nonneg _) (by positivity)
      _ ≤ (n : ℝ)^(111/256 : ℝ) * (n : ℝ)^(511/1024 : ℝ) := by
        rw [← Real.rpow_add hnP, ← Real.rpow_add hnP]
        exact Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)
      _ ≤ (B : ℝ) * (2 * V) := mul_le_mul hB hV (by positivity) (Nat.cast_nonneg _)
      _ = _ := by ring
  exact_mod_cast (mul_le_mul_iff_right₀ (by norm_num : (0:ℝ) < 2)).mp h

theorem sqrt_scale {n V : ℕ} (hn : 1 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hV : longPrimeShiftRemoteModulusCap n ≤ V) :
    (n : ℝ)^(145/256 : ℝ) ≤ Real.sqrt n * V := by
  let v := longPrimeShiftRemoteModulusCap n
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hnP := zero_lt_one.trans_le hnR
  have hv0 : 0 < v := Nat.le_floor (Real.one_le_rpow hnR (by norm_num))
  have hv1 : (1 : ℝ) ≤ v := by exact_mod_cast hv0
  have hv : (n : ℝ)^(511/1024 : ℝ) ≤ 2 * (V : ℝ) := by
    have hF : (n : ℝ)^(511/1024 : ℝ) < (v : ℝ) + 1 := Nat.lt_floor_add_one _
    have h' : (v : ℝ) ≤ V := by exact_mod_cast hV
    linarith
  rw [Real.sqrt_eq_rpow]
  apply (mul_le_mul_iff_right₀ (by norm_num : (0:ℝ)<2)).mp
  rw [mul_left_comm 2]
  refine (mul_le_mul_of_nonneg_right hScale (by positivity)).trans ?_
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hv (by positivity))
  rw [← Real.rpow_add hnP, ← Real.rpow_add hnP]
  exact Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)

theorem group_bound {n : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (u : Zone n) (hCap : Bounded u) {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) (g : ℕ) :
    ‖groupSum u g‖ ≤ 51 * (Real.sqrt n * u.V) * T^5 * (logBudget n)^6 := by
  let R := floorPow n (11/12 : ℝ)
  let B := floorPow n (111/256 : ℝ) + 1
  let V := u.V
  let W := shortProducts n
  let s := shortGroup u g
  let α := longPrimeShiftRemoteWeight n g
  let L := logBudget n
  let X := (Real.sqrt n * u.V)
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hT0 := zero_le_one.trans hT
  have hL : 1 ≤ L := one_le_logBudget n
  have hL0 := zero_le_one.trans hL
  have hRn : R ≤ n := Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num))
  have hVn : V ≤ n := u.maxV.trans (Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num)))
  have hv : 0 < V := lt_of_lt_of_le (show 0 < longPrimeShiftRemoteModulusCap n from
    Nat.le_floor (Real.one_le_rpow hnR (by norm_num))) u.minV
  have hW : W ⊆ Icc 1 R := Finset.Subset.refl _
  have hW' := hW.trans (Icc_subset_Icc_right hRn)
  have hs : s ⊆ largeStepItems n := (filter_subset ..).trans (short_sub u)
  have hV (i : Item) (hi : i ∈ s) : itemStep i ≤ V :=
    hCap i (mem_filter.mp (mem_filter.mp hi).1).1
  have hb (i : Item) (hi : i ∈ s) : B ≤ i.1 := (largeStepItem_data (hs hi)).1.1
  have hα (w : ℕ) (hw : w ∈ W) : ‖α w‖ ≤ T^3 * L :=
    norm_longPrimeShiftRemoteWeight_le (mem_Icc.mp (hW' hw)).1 (mem_Icc.mp (hW' hw)).2 g hT0 hDiv
  have hm := model_bound hn (n_cap n) hRn hVn (Nat.succ_pos _) hv ((geometry hn1 hScale).trans (Nat.mul_le_mul_left _ u.minV))
    hs hb hT hDiv hW (fun _ _ => Or.inr hV) α hα
  have he := total_error (K := highFarStripProductCap n) hn1 hs hV hT0 hDiv hW' α hα
  have hY : (n : ℝ)^(145/256 : ℝ) ≤ X := sqrt_scale hn1 hScale u.minV
  have hX : 0 ≤ X := by unfold X; positivity
  unfold groupSum
  rw [group_actual hn1 u g (fun _ _ => Or.inl hCap)]
  refine (norm_le_norm_sub_add _ _).trans ((add_le_add he hm).trans ?_)
  change (n : ℝ)^(145/256 : ℝ) * T^5 * L^3 + 50 * Real.sqrt n * V * T^5 * L^6 ≤ 51 * X * T^5 * L^6
  rw [mul_assoc 50 (Real.sqrt n)]
  calc
    _ ≤ X*T^5*L^6 + 50*X*T^5*L^6 := by gcongr; norm_num
    _ = _ := by unfold X; ring

theorem prime_bound {n : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (u : Zone n) (hCap : Bounded u) {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖shortPrime u‖ ≤ 51 * (Real.sqrt n * u.V) * T^6 * (logBudget n)^6 := by
  have hT0 := zero_le_one.trans hT
  rw [short_reindex (by omega) u]
  refine (norm_sum_le ..).trans ((sum_le_sum fun g _ => group_bound hn hScale u hCap hT hDiv g).trans ?_)
  rw [sum_const, nsmul_eq_mul]
  refine (mul_le_mul_of_nonneg_right (hDiv n le_rfl) (by positivity)).trans_eq ?_
  ring

end Low
end GoldbachB13Mid
end
#print axioms GoldbachB13Mid.Low.prime_bound
