import LowCompletion

/-! Sharp hyperbolic summation and the two missing negative centers. -/

noncomputable section
open Finset
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical

namespace GoldbachB13Mid.Low

def actualPoint (n K : ℕ) (s : Finset Item) (w j : ℕ) : ℂ :=
  ∑ i ∈ s, if K < w * itemStep i then itemCoefficient i *
    (if i.1 ∣ w then 0 else primeDivisorReciprocalKernel i.1 i.2 (n-w*j)) else 0

theorem model_bound {n V K R B : ℕ} (hn : 2 ≤ n) (hnK : n ≤ K) (hRn : R ≤ n) (hVn : V ≤ n)
    (hB : 0 < B) (hv : 0 < V) (hR : R ≤ B*V)
    {s : Finset Item} (hs : s ⊆ largeStepItems n)
    (hb : ∀ i ∈ s, B ≤ i.1)
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    {W : Finset ℕ} (hW : W ⊆ Icc 1 R)
    (hV : ∀ w ∈ W, (n-1)/w ≤ V ∨ ∀ i ∈ s, itemStep i ≤ V)
    (α : ℕ → ℂ) (hα : ∀ w ∈ W, ‖α w‖ ≤ T^3 * logBudget n) :
    ‖∑ w ∈ W, α w * ∑ j ∈ Icc 1 ((n-1)/w), modelPoint n V K s w j‖ ≤
      50 * Real.sqrt n * V * T^5 * (logBudget n)^6 := by
  let F (w : ℕ) := α w * ∑ j ∈ Icc 1 ((n-1)/w), modelPoint n V K s w j
  let I := Icc 0 (Nat.log 2 R)
  let Wk (k : ℕ) := W.filter (fun w => Nat.log 2 w = k)
  let C := 10 * Real.sqrt n * V * T^5 * (logBudget n)^5
  have hL := zero_le_one.trans (one_le_logBudget n)
  have hT0 := zero_le_one.trans hT
  have hC : 0 ≤ C := by unfold C; positivity
  have hMap (w : ℕ) (hw : w ∈ W) : Nat.log 2 w ∈ I :=
    mem_Icc.mpr ⟨Nat.zero_le _, Nat.log_mono_right (mem_Icc.mp (hW hw)).2⟩
  have hLocal (k : ℕ) : ‖∑ w ∈ Wk k, F w‖ ≤ C := by
    let D := 2^k
    let J := min V ((n-1)/D)
    have hkW : Wk k ⊆ W := filter_subset ..
    have hLo (w : ℕ) (hw : w ∈ Wk k) : D ≤ w := by
      have hw0 : 0 < w := (mem_Icc.mp (hW (hkW hw))).1
      have h := Nat.pow_log_le_self 2 hw0.ne'
      rwa [(mem_filter.mp hw).2] at h
    have hSub : Wk k ⊆ Ico D (D*2) := by
      intro w hw
      have h := Nat.lt_pow_succ_log_self (b := 2) (by decide : 1 < 2) w
      rw [(mem_filter.mp hw).2, pow_succ] at h
      exact mem_Ico.mpr ⟨hLo w hw, h⟩
    have hCard : (Wk k).card ≤ D := by
      refine (card_le_card hSub).trans ?_
      rw [Nat.card_Ico]
      omega
    have hMass : J * (Wk k).card ≤ n := (Nat.mul_le_mul (min_le_right ..) hCard).trans
      ((Nat.div_mul_le_self (n-1) D).trans (Nat.sub_le ..))
    have hEq (w : ℕ) (hw : w ∈ Wk k) :
        F w = α w * ∑ j ∈ Icc 1 J, cutPoint n V K s w j := by
      have hw0 : 0 < w := (mem_Icc.mp (hW (hkW hw))).1
      have hd : 0 < D := by unfold D; positivity
      have hJ : min V ((n-1)/w) ≤ J := min_le_min le_rfl (Nat.div_le_div_left (hLo w hw) hd)
      rw [cut_eq_model hw0 hnK hJ hs (hV w (hkW hw))]
    rw [sum_congr rfl hEq]
    exact completed_block (by omega) hRn hVn (min_le_left ..) hB hv hR hs hb hT hDiv
      (hkW.trans hW) hMass α (fun w hw => hα w (hkW hw))
  change ‖∑ w ∈ W, F w‖ ≤ _
  rw [← sum_fiberwise_of_maps_to hMap F]
  refine (norm_sum_le ..).trans ((sum_le_sum fun k _ => hLocal k).trans ?_)
  rw [sum_const, nsmul_eq_mul, show I.card = Nat.log 2 R + 1 by simp [I, Nat.card_Icc],
    Nat.cast_add, Nat.cast_one]
  exact (mul_le_mul_of_nonneg_right (DyadicMixedB4TailScale.natLog_succ_le hn hRn)
    hC).trans_eq (by unfold C; ring)

/-- The error vanishes unless b divides w*j and d divides n-w*j.
This one test also covers simultaneous divisibility of w and j. -/
theorem weighted_point_error {n V w j : ℕ} (hwj : 0 < w*j) (hN : w*j < n)
    {s : Finset Item} (hs : s ⊆ largeStepItems n) (hV : ∀ i ∈ s, itemStep i ≤ V)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    (β : Item → ℂ) {A : ℝ} (hA : 0 ≤ A) (hβ : ∀ i ∈ s, ‖β i‖ ≤ A) :
    ‖(∑ i ∈ s, β i * (if i.1 ∣ w then 0 else primeDivisorReciprocalKernel i.1 i.2 (n-w*j))) -
      (∑ i ∈ s, β i * wave n V j i w)‖ ≤ T^2 * (A * (n : ℝ)^(-(111/256 : ℝ))) := by
  let X := (n : ℝ)^(-(111/256 : ℝ))
  let D := s.filter (fun i => i.1 ∣ w*j ∧ i.2 ∣ n-w*j)
  let K₀ (i : Item) := primeDivisorReciprocalKernel i.1 i.2 (n-w*j)
  let F (i : Item) := β i * (if i.1 ∣ w then 0 else K₀ i) - β i * wave n V j i w
  have hn : 1 ≤ n := by omega
  have hSub : D ⊆ (w*j).divisors ×ˢ (n-w*j).divisors := by
    intro i hi
    obtain ⟨_, h₁, h₂⟩ := mem_filter.mp hi
    exact mem_product.mpr ⟨Nat.mem_divisors.mpr ⟨h₁, hwj.ne'⟩,
      Nat.mem_divisors.mpr ⟨h₂, (Nat.sub_pos_of_lt hN).ne'⟩⟩
  have hCard : (D.card : ℝ) ≤ T^2 := by
    refine (show (D.card : ℝ) ≤ (((w*j).divisors ×ˢ (n-w*j).divisors).card : ℝ) by
      exact_mod_cast card_le_card hSub).trans ?_
    rw [card_product, Nat.cast_mul, pow_two]
    exact mul_le_mul (hDiv _ hN.le) (hDiv _ (Nat.sub_le ..)) (Nat.cast_nonneg _) hT
  have hZero (i : Item) (hi : i ∈ s) (hD : i ∉ D) : F i = 0 := by
    unfold F K₀
    rw [wave_exact (hs hi) hn (hV i hi) hN.le]
    by_cases hd : i.2 ∣ n-w*j
    · have h₀ : ¬i.1 ∣ w*j := fun h => hD (mem_filter.mpr ⟨hi, h, hd⟩)
      have h₁ : ¬i.1 ∣ w := fun h => h₀ (dvd_mul_of_dvd_left h j)
      have h₂ : ¬i.1 ∣ j := fun h => h₀ (dvd_mul_of_dvd_right h w)
      simp [h₁, h₂]
    · simp [primeDivisorReciprocalKernel, hd]
  have hEach (i : Item) (hi : i ∈ D) : ‖F i‖ ≤ A * X := by
    obtain ⟨hi, hb, hd⟩ := mem_filter.mp hi
    have hNo : ¬i.1 ∣ n-w*j := by
      intro h
      exact (largeStepItem_data (hs hi)).1.2.2.2
        (by simpa only [Nat.sub_add_cancel hN.le] using Nat.dvd_add h hb)
    have hnP : (0 : ℝ) < n := by exact_mod_cast hn
    have hInv : (i.1 : ℝ)⁻¹ ≤ X := by
      unfold X
      rw [Real.rpow_neg hnP.le]
      exact inv_anti₀ (Real.rpow_pos_of_pos hnP _) (low_pow_lt (largeStepItem_data (hs hi)).1.1).le
    have hBd := mul_le_mul (hβ i hi) hInv (inv_nonneg.mpr (Nat.cast_nonneg _)) hA
    have h0 : 0 ≤ A * X := by unfold X; positivity
    unfold F K₀
    rw [wave_exact (hs hi) hn (hV i hi) hN.le]
    by_cases h₁ : i.1 ∣ w <;> by_cases h₂ : i.1 ∣ j <;>
      simp [h₁, h₂, primeDivisorReciprocalKernel, hd, hNo, hBd, h0]
  rw [← sum_sub_distrib, ← sum_subset (filter_subset _ _) hZero]
  refine (norm_sum_le ..).trans ((sum_le_sum hEach).trans ?_)
  rw [sum_const, nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right hCard (by positivity)

theorem sum_point_error {n : ℕ} (hn : 1 ≤ n)
    {W : Finset ℕ} (hW : W ⊆ Icc 1 n) (α : ℕ → ℂ)
    {Z A T : ℝ} (hZ : 0 ≤ Z) (hA : 0 ≤ A) (hα : ∀ w ∈ W, ‖α w‖ ≤ Z)
    (F G : ℕ → ℕ → ℂ)
    (hFG : ∀ w ∈ W, ∀ j : ℕ, 0 < j → w*j < n →
      ‖F w j - G w j‖ ≤ T^2 * (A * (n : ℝ)^(-(111/256 : ℝ)))) :
    ‖(∑ w ∈ W, α w * ∑ j ∈ Icc 1 ((n-1)/w), F w j) -
      (∑ w ∈ W, α w * ∑ j ∈ Icc 1 ((n-1)/w), G w j)‖ ≤
      (n : ℝ)^(145/256 : ℝ) * T^2 * Z * A * logBudget n := by
  let L := logBudget n
  let X := (n : ℝ)^(-(111/256 : ℝ))
  let C := T^2 * (A * X)
  have hL : 0 ≤ L := zero_le_one.trans (one_le_logBudget n)
  have hC : 0 ≤ C := by unfold C X; positivity
  have hnP : (0 : ℝ) < n := by exact_mod_cast hn
  have hPow : (n : ℝ) * X = (n : ℝ)^(145/256 : ℝ) := by
    unfold X
    conv_lhs => lhs; rw [← Real.rpow_one (n : ℝ)]
    rw [← Real.rpow_add hnP]
    norm_num
  have hMass : (∑ w ∈ W, (w : ℝ)⁻¹) ≤ L :=
    ((sum_le_sum_of_subset_of_nonneg hW fun _ _ _ => by positivity).trans (sum_inv_Icc_le n)).trans
      (add_le_add le_rfl (Real.log_le_log hnP (by linarith : (n : ℝ) ≤ n + 2)))
  rw [← sum_sub_distrib]
  calc
    _ ≤ ∑ w ∈ W, (w : ℝ)⁻¹ * ((n : ℝ) * (Z) * C) := by
      refine (norm_sum_le ..).trans (sum_le_sum fun w hw => ?_)
      have hw0 : 0 < w := (mem_Icc.mp (hW hw)).1
      have hwR : (0 : ℝ) < w := by exact_mod_cast hw0
      let J := (n-1)/w
      have hJ : (J : ℝ) ≤ (n : ℝ) * (w : ℝ)⁻¹ := by
        rw [← div_eq_mul_inv]
        exact (le_div_iff₀ hwR).mpr (by exact_mod_cast (Nat.div_mul_le_self (n-1) w).trans (Nat.sub_le ..))
      rw [← mul_sub, norm_mul, ← sum_sub_distrib]
      have hPoint (j : ℕ) (hj : j ∈ Icc 1 J) :
          ‖F w j - G w j‖ ≤ C := by
        have hN : w*j < n := by
          rw [Nat.mul_comm]
          exact ((Nat.le_div_iff_mul_le hw0).mp (mem_Icc.mp hj).2).trans_lt (by omega)
        exact hFG w hw j (mem_Icc.mp hj).1 hN
      have hSum := (sum_le_sum hPoint).trans_eq (show (∑ _j ∈ Icc 1 J, C) = (J : ℝ) * C by
        rw [sum_const, nsmul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel])
      refine (mul_le_mul (hα w hw) ((norm_sum_le ..).trans
        (hSum.trans (mul_le_mul_of_nonneg_right hJ hC))) (norm_nonneg _)
        (by change 0 ≤ Z; positivity)).trans_eq ?_
      ring
    _ ≤ L * ((n : ℝ) * (Z) * C) := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right hMass (by positivity)
    _ = (n : ℝ) * X * T^2 * Z * A * L := by unfold C; ring
    _ = _ := by rw [hPow]

theorem total_error {n V K : ℕ} (hn : 1 ≤ n)
    {s : Finset Item} (hs : s ⊆ largeStepItems n) (hV : ∀ i ∈ s, itemStep i ≤ V)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    {W : Finset ℕ} (hW : W ⊆ Icc 1 n)
    (α : ℕ → ℂ) (hα : ∀ w ∈ W, ‖α w‖ ≤ T^3 * logBudget n) :
    ‖(∑ w ∈ W, α w * ∑ j ∈ Icc 1 ((n-1)/w), actualPoint n K s w j) -
      (∑ w ∈ W, α w * ∑ j ∈ Icc 1 ((n-1)/w), modelPoint n V K s w j)‖ ≤
      (n : ℝ)^(145/256 : ℝ) * T^5 * (logBudget n)^3 := by
  have hL := zero_le_one.trans (one_le_logBudget n)
  refine (sum_point_error (T := T) hn hW α (by positivity : 0 ≤ T^3 * logBudget n)
    hL hα (actualPoint n K s) (modelPoint n V K s) ?_).trans_eq (by ring)
  intro w hw j hj hN
  let β (i : Item) := if K < w * itemStep i then itemCoefficient i else 0
  have hβ (i : Item) (hi : i ∈ s) : ‖β i‖ ≤ logBudget n := by
    unfold β
    split
    · exact item_norm hn (hs hi)
    · simpa only [norm_zero] using hL
  have h := weighted_point_error (Nat.mul_pos (mem_Icc.mp (hW hw)).1 hj) hN hs hV hT hDiv β hL hβ
  simpa only [β, ite_mul, zero_mul, actualPoint, modelPoint] using h

end GoldbachB13Mid.Low
end
#print axioms GoldbachB13Mid.Low.model_bound
#print axioms GoldbachB13Mid.Low.weighted_point_error
#print axioms GoldbachB13Mid.Low.total_error
