import LowSpectral

/-! Finite error in replacing all three ranges by the high-denominator sums. -/

noncomputable section
open Finset Filter
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid.Low

theorem late_error {n : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (u : Zone n) (g : ℕ) {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖tailFull u g - latePhase u g (highWave n u.V)‖ ≤
      41 * (Real.sqrt n * u.V) * T^5 * (logBudget n)^6 := by
  let L := logBudget n
  let X := Real.sqrt n * u.V
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hT0 := zero_le_one.trans hT
  have hL := one_le_logBudget n
  have hL0 := zero_le_one.trans hL
  have hv : u.V ≤ n := u.maxV.trans (Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num)))
  have hm := predict_bound hn hScale u g hT hDiv
  have he := tail_correction u (fun _ hi => step_le_n hn1 (u.sub hi)) hn1 g hT0 hDiv
  have hY : (n : ℝ)^(145/256 : ℝ) ≤ X := sqrt_scale hn1 hScale u.minV
  have hX : 0 ≤ X := by unfold X; positivity
  have hDiff : tailFull u g - latePhase u g (highWave n u.V) =
      (tailFull u g - tailPredictAt u n g) + tailPredict u g := by
    simp only [latePhase, highWave_eq hv, mul_sub, sum_sub_distrib, tailPredict, tailPredictAt,
      tailModelAt]
    abel
  rw [hDiff]
  refine (norm_add_le ..).trans ((add_le_add he hm).trans ?_)
  change (n : ℝ)^(145/256 : ℝ) * T^5 * L^3 + 40 * Real.sqrt n * u.V * T^5 * L^6 ≤ 41 * X * T^5 * L^6
  rw [mul_assoc 40 (Real.sqrt n)]
  calc
    _ ≤ X*T^5*L^6 + 40*X*T^5*L^6 := by gcongr; norm_num
    _ = _ := by unfold X; ring

theorem group_split {n : ℕ} (u : Zone n) (g : ℕ) :
    groupSum u g = groupOn u g (early u) + groupOn u g (middle u) := by
  unfold groupSum groupOn early middle
  rw [sum_filter, sum_filter, ← sum_add_distrib]
  refine sum_congr rfl fun w _ => ?_
  by_cases h : w ≤ n/u.V
  · simp [h, not_lt.mpr h]
  · simp [h, lt_of_not_ge h]

theorem projection_group {n D : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hD : D ≤ n) (u : Zone n) (g : ℕ) {T X : ℝ} (hT : 1 ≤ T)
    (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    (hSmall : ((n/u.V : ℕ) : ℝ) * D ≤ X) (hMid : Real.sqrt n * u.V ≤ X) :
    ‖(groupSum u g + tailFull u g) - spectralGroup u D g‖ ≤
      93 * X * T^5 * logBudget n ^ 6 := by
  have h1 := early_error (by omega) hD u g hT hDiv
  have h2 := middle_error hn hScale u g hT hDiv
  have h3 := late_error hn hScale u g hT hDiv
  have hL := one_le_logBudget n
  have hL0 := zero_le_one.trans hL
  have hT0 := zero_le_one.trans hT
  have hX : 0 ≤ X := (by positivity : 0 ≤ Real.sqrt n * u.V).trans hMid
  rw [group_split, spectralGroup, add_sub_add_comm, add_sub_add_comm]
  refine (norm_add_le ..).trans ((add_le_add ((norm_add_le ..).trans (add_le_add h1 h2)) h3).trans ?_)
  calc
    _ ≤ X * T^5 * logBudget n ^ 6 + 51 * X * T^5 * logBudget n ^ 6 +
        41 * X * T^5 * logBudget n ^ 6 := by gcongr <;> norm_num
    _ = _ := by ring

theorem projection_bound {n D : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hD : D ≤ n) (u : Zone n) {T X : ℝ} (hT : 1 ≤ T)
    (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    (hSmall : ((n/u.V : ℕ) : ℝ) * D ≤ X) (hMid : Real.sqrt n * u.V ≤ X) :
    ‖shortPrime u + tailPrime u - spectralSum u D‖ ≤ 93 * X * T^6 * logBudget n ^ 6 := by
  have hX : 0 ≤ X := (by positivity : 0 ≤ Real.sqrt n * u.V).trans hMid
  have hT0 := zero_le_one.trans hT
  rw [short_reindex (by omega) u, tail_reindex (by omega) u, spectralSum, ← sum_add_distrib,
    ← sum_sub_distrib]
  refine (norm_sum_le ..).trans ((sum_le_sum fun g _ =>
    projection_group hn hScale hD u g hT hDiv hSmall hMid).trans ?_)
  rw [sum_const, nsmul_eq_mul]
  exact (mul_le_mul_of_nonneg_right (hDiv _ le_rfl) (by positivity)).trans_eq (by ring)

theorem remaining_high_eq {n : ℕ} (u : Zone n)
    (hHigh : ∀ i ∈ u.items, longPrimeShiftRemoteModulusCap n < itemStep i) :
    remainingOn n u.items = allPrime u := by
  unfold remainingOn allPrime longPrimeShiftReciprocalWindowRows
  refine sum_congr rfl fun i hi => congrArg (_ * ·) (sum_congr rfl fun a _ => ?_)
  apply congrArg (leftDivisorWeight n a * ·)
  refine sum_congr ?_ fun _ _ => rfl
  ext c
  simp only [mem_filter]
  refine and_congr_right fun hc => ?_
  exact ⟨fun h => h.1.1, fun h => ⟨⟨h, fun h₀ => (hHigh i hi).not_ge h₀.1⟩,
    (largeStepItem_data (u.sub hi)).1.2.2.1.coprime_iff_not_dvd.mpr (mem_filter.mp hc).2.2.2⟩⟩

end GoldbachB13Mid.Low
end
#print axioms GoldbachB13Mid.Low.late_error
#print axioms GoldbachB13Mid.Low.projection_bound
#print axioms GoldbachB13Mid.Low.remaining_high_eq
