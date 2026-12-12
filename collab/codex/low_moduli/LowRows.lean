import LowWindows
import LowGrowth

/-!
The omitted primes dividing w still have the negative 1/b term.
We keep the complex kernel and bound that correction before taking real parts.
-/

noncomputable section
open Finset Filter
open scoped Classical
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail

namespace GoldbachB13Mid
namespace Low

theorem item_norm {n : ℕ} {i : ℕ × ℕ} (hn : 1 ≤ n) (hi : i ∈ largeStepItems n) :
    ‖itemCoefficient i‖ ≤ logBudget n := by
  have hp := (largeStepItem_data hi).1
  have hb : i.1 ≤ n := hp.2.1.trans (Nat.floor_le_of_le
    (Real.rpow_le_self_of_one_le (by exact_mod_cast hn) (by norm_num : (1 / 2 : ℝ) ≤ 1)))
  unfold itemCoefficient
  rw [norm_mul, norm_neg]
  have hΛ : ‖(ArithmeticFunction.vonMangoldt i.1 : ℂ)‖ ≤ logBudget n := by
    rw [Complex.norm_real, Real.norm_eq_abs,
      abs_of_nonneg ArithmeticFunction.vonMangoldt_nonneg]
    exact ArithmeticFunction.vonMangoldt_le_log.trans
      (DyadicMixedB4TailScale.log_le_logBudget hp.2.2.1.pos hb)
  exact (mul_le_mul (DyadicMixedB4MoebiusGauss.norm_moebiusComplex_le_one i.2)
    hΛ (norm_nonneg _) zero_le_one).trans_eq (one_mul _)

theorem dividing_point {n w j : ℕ} (hn : 1 ≤ n) (hw : 0 < w) (hwN : w ≤ n)
    (hN : w*j < n) {s : Finset (ℕ × ℕ)} (hs : s ⊆ largeStepItems n)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ x ≤ n, (x.divisors.card : ℝ) ≤ T) :
    ‖∑ i ∈ s.filter (fun i => i.1 ∣ w),
      itemCoefficient i * primeDivisorReciprocalKernel i.1 i.2 (n-w*j)‖ ≤
      T^2 * logBudget n * (n : ℝ)^(-(111 / 256 : ℝ)) := by
  let V := s.filter (fun i => i.1 ∣ w)
  let D := V.filter (fun i => i.2 ∣ n-w*j)
  let X := (n : ℝ)^(-(111 / 256 : ℝ))
  have hnP : (0 : ℝ) < n := by exact_mod_cast hn
  have hL := zero_le_one.trans (one_le_logBudget n)
  have hSub : D ⊆ w.divisors ×ˢ (n-w*j).divisors := by
    intro i hi
    obtain ⟨hiV, hd⟩ := mem_filter.mp hi
    exact mem_product.mpr ⟨Nat.mem_divisors.mpr ⟨(mem_filter.mp hiV).2, hw.ne'⟩,
      Nat.mem_divisors.mpr ⟨hd, (Nat.sub_pos_of_lt hN).ne'⟩⟩
  have hCard : (D.card : ℝ) ≤ T^2 := by
    calc
      _ ≤ ((w.divisors ×ˢ (n-w*j).divisors).card : ℝ) := by exact_mod_cast card_le_card hSub
      _ = (w.divisors.card : ℝ) * ((n-w*j).divisors.card : ℝ) := by rw [card_product, Nat.cast_mul]
      _ ≤ _ := by
        rw [pow_two]
        exact mul_le_mul (hDiv w hwN) (hDiv _ (Nat.sub_le ..)) (Nat.cast_nonneg _) hT
  have hNeg (i : ℕ × ℕ) (hi : i ∈ V) : ¬ i.1 ∣ n-w*j := by
    obtain ⟨hiS, hiW⟩ := mem_filter.mp hi
    have hPrime := (largeStepItem_data (hs hiS)).1.2.2.2
    intro hiD
    exact hPrime (by simpa only [Nat.sub_add_cancel hN.le] using
      (Nat.dvd_add hiD (dvd_mul_of_dvd_left hiW j)))
  have hSum : (∑ i ∈ V, itemCoefficient i * primeDivisorReciprocalKernel i.1 i.2 (n-w*j)) =
      ∑ i ∈ D, itemCoefficient i * (-(i.1 : ℂ)⁻¹) := by
    conv_rhs => dsimp only [D]; rw [sum_filter]
    refine sum_congr rfl fun i hi => ?_
    by_cases hd : i.2 ∣ n-w*j <;> simp [primeDivisorReciprocalKernel, hd, hNeg i hi]
  rw [hSum]
  calc
    _ ≤ ∑ _i ∈ D, logBudget n * X := by
      refine (norm_sum_le ..).trans (sum_le_sum fun i hi => ?_)
      have hiS := (mem_filter.mp (mem_filter.mp hi).1).1
      have hiR := (low_pow_lt (largeStepItem_data (hs hiS)).1.1).le
      have hiInv : (i.1 : ℝ)⁻¹ ≤ X := by
        dsimp only [X]
        rw [Real.rpow_neg hnP.le]
        exact inv_anti₀ (Real.rpow_pos_of_pos hnP _) hiR
      rw [norm_mul, norm_neg, norm_inv, Complex.norm_natCast]
      exact mul_le_mul (item_norm hn (hs hiS)) hiInv (by positivity) hL
    _ = (D.card : ℝ) * (logBudget n * X) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ T^2 * (logBudget n * X) := mul_le_mul_of_nonneg_right hCard (by unfold X; positivity)
    _ = _ := by rw [mul_assoc]

theorem dividing_prefix {n w J : ℕ} (hn : 1 ≤ n) (hw : 0 < w) (hwN : w ≤ n)
    (hN : w*J < n) {s : Finset (ℕ × ℕ)} (hs : s ⊆ largeStepItems n)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ x ≤ n, (x.divisors.card : ℝ) ≤ T) :
    ‖longPrimeShiftFixedPrefixRow n J (s.filter (fun i => i.1 ∣ w)) w‖ ≤
      (J : ℝ) * (T^2 * logBudget n * (n : ℝ)^(-(111 / 256 : ℝ))) := by
  unfold longPrimeShiftFixedPrefixRow
  simp_rw [mul_sum]
  rw [sum_comm]
  calc
    _ ≤ ∑ _j ∈ Icc 1 J, T^2 * logBudget n * (n : ℝ)^(-(111 / 256 : ℝ)) := by
      refine (norm_sum_le ..).trans (sum_le_sum fun j hj => ?_)
      exact dividing_point hn hw hwN ((Nat.mul_le_mul_left _ (mem_Icc.mp hj).2).trans_lt hN)
        hs hT hDiv
    _ = _ := by rw [sum_const, nsmul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel]

/-- Uniform in the product set, even if it varies with the gcd group. -/
theorem dividing_total {n : ℕ} (hn : 1 ≤ n) {W : Finset ℕ} (hW : W ⊆ Icc 1 n)
    {s : Finset (ℕ × ℕ)} (hs : s ⊆ largeStepItems n) (g : ℕ)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ x ≤ n, (x.divisors.card : ℝ) ≤ T) :
    ‖∑ w ∈ W, longPrimeShiftRemoteWeight n g w *
      longPrimeShiftFixedPrefixRow n (longPrimeShiftFrozenIndex n w)
        (s.filter (fun i => i.1 ∣ w)) w‖ ≤
      (n : ℝ)^(145 / 256 : ℝ) * T^5 * (logBudget n)^3 := by
  let J := longPrimeShiftFrozenIndex n
  let P := floorPow n (1 / 8192 : ℝ)
  let X := (n : ℝ)^(-(111 / 256 : ℝ))
  let L := logBudget n
  let K := (T^3 * L) * (T^2 * L * X)
  have hL : 0 ≤ L := zero_le_one.trans (one_le_logBudget n)
  have hK : 0 ≤ K := by unfold K X; positivity
  have hnP : (0 : ℝ) < n := by exact_mod_cast hn
  have hJ (w : ℕ) (hw : w ∈ W) : w * J w < n := by
    have hw0 := (mem_Icc.mp (hW hw)).1
    have h : J w ≤ (n-1)/w := Nat.div_le_div_left
      (longPrimeShiftRoundedBlockEnd_spec P w).1 hw0
    rw [Nat.mul_comm]
    exact ((Nat.le_div_iff_mul_le hw0).mp h).trans_lt (by omega)
  have hMass : (∑ w ∈ W, (J w : ℝ)) ≤ (n : ℝ) * L := by
    calc
      _ ≤ ∑ w ∈ W, (n : ℝ) * (w : ℝ)⁻¹ := by
        refine sum_le_sum fun w hw => ?_
        have hw0 : 0 < w := (mem_Icc.mp (hW hw)).1
        have hwR : (0 : ℝ) < w := by exact_mod_cast hw0
        rw [← div_eq_mul_inv]
        apply (le_div_iff₀ hwR).mpr
        rw [mul_comm]
        exact_mod_cast (hJ w hw).le
      _ ≤ _ := by
        rw [← mul_sum]
        refine mul_le_mul_of_nonneg_left
          ((sum_le_sum_of_subset_of_nonneg hW fun _ _ _ => by positivity).trans ?_) (Nat.cast_nonneg _)
        exact (sum_inv_Icc_le n).trans (add_le_add le_rfl
          (Real.log_le_log hnP (by linarith : (n : ℝ) ≤ n + 2)))
  have hPow : (n : ℝ) * X = (n : ℝ)^(145 / 256 : ℝ) := by
    unfold X
    conv_lhs => lhs; rw [← Real.rpow_one (n : ℝ)]
    rw [← Real.rpow_add hnP]
    norm_num
  calc
    _ ≤ ∑ w ∈ W, (J w : ℝ) * K := by
      refine (norm_sum_le ..).trans (sum_le_sum fun w hw => ?_)
      obtain ⟨hw0, hwN⟩ := mem_Icc.mp (hW hw)
      rw [norm_mul]
      exact (mul_le_mul (norm_longPrimeShiftRemoteWeight_le hw0 hwN g hT hDiv)
        (dividing_prefix hn hw0 hwN (hJ w hw) hs hT hDiv) (norm_nonneg _)
        (by change 0 ≤ T^3 * L; positivity)).trans_eq (by unfold K L X; ring)
    _ = (∑ w ∈ W, (J w : ℝ)) * K := (sum_mul ..).symm
    _ ≤ ((n : ℝ) * L) * K := mul_le_mul_of_nonneg_right hMass hK
    _ = ((n : ℝ) * X) * T^5 * L^3 := by unfold K; ring
    _ = _ := by rw [hPow]

/-- Recover the precise coprimality mask after grouping by gcd(d,n). -/
theorem frozen_eq {n : ℕ} (hn : 1 ≤ n) :
    longPrimeShiftSieveFrozenRows n =
      ∑ g ∈ n.divisors, ((∑ w ∈ longPrimeShiftSieveProductWindow n,
        longPrimeShiftRemoteWeight n g w * longPrimeShiftFixedPrefixRow n
          (longPrimeShiftFrozenIndex n w) (longPrimeShiftRemoteGcdItems n g) w) -
        ∑ w ∈ longPrimeShiftSieveProductWindow n, longPrimeShiftRemoteWeight n g w *
          longPrimeShiftFixedPrefixRow n (longPrimeShiftFrozenIndex n w)
            ((longPrimeShiftRemoteGcdItems n g).filter (fun i => i.1 ∣ w)) w) := by
  let S := longPrimeShiftRemoteItems n
  let W := longPrimeShiftSieveProductWindow n
  let K (i : ℕ × ℕ) (w : ℕ) := ∑ j ∈ Icc 1 (longPrimeShiftFrozenIndex n w),
    primeDivisorReciprocalKernel i.1 i.2 (n-w*j)
  let α := longPrimeShiftRemoteWeight n
  let F (i : ℕ × ℕ) := itemCoefficient i *
    ∑ w ∈ W, α (i.2.gcd n) w * (if i.1 ∣ w then 0 else K i w)
  have hMap (i : ℕ × ℕ) (_hi : i ∈ S) : i.2.gcd n ∈ n.divisors :=
    Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_right _ _, by omega⟩
  have hStart : longPrimeShiftSieveFrozenRows n = ∑ i ∈ S, F i := by
    rw [longPrimeShiftSieveFrozenRows_eq_weighted hn]
    have hI (J : ℕ) : Ioc 0 J = Icc 1 J := by ext j; simp only [mem_Ioc, mem_Icc]; omega
    simp only [hI, S, W, F, α, K]
  rw [hStart, ← sum_fiberwise_of_maps_to hMap F]
  refine sum_congr rfl fun g _ => ?_
  let U := longPrimeShiftRemoteGcdItems n g
  change (∑ i ∈ U, F i) = _
  calc
    _ = ∑ i ∈ U, ∑ w ∈ W,
        α g w * (itemCoefficient i * (if i.1 ∣ w then 0 else K i w)) := by
      refine sum_congr rfl fun i hi => ?_
      have hEq : i.2.gcd n = g := (mem_filter.mp hi).2
      simp only [F, hEq, mul_sum]
      exact sum_congr rfl fun _ _ => mul_left_comm ..
    _ = _ := by
      rw [sum_comm, ← sum_sub_distrib]
      refine sum_congr rfl fun w _ => ?_
      rw [← mul_sum, ← mul_sub]
      apply congrArg (α g w * ·)
      change (∑ i ∈ U, itemCoefficient i * (if i.1 ∣ w then 0 else K i w)) =
        (∑ i ∈ U, itemCoefficient i * K i w) -
          ∑ i ∈ U.filter (fun i => i.1 ∣ w), itemCoefficient i * K i w
      rw [sum_filter, ← sum_sub_distrib]
      refine sum_congr rfl fun i _ => ?_
      by_cases h : i.1 ∣ w <;> simp [h]

theorem image_bound {n : ℕ} (hn : 2 ≤ n) {W : Finset ℕ} (hW : W ⊆ Icc 1 n) :
    ((W.image (longPrimeShiftRoundedBlockEnd (floorPow n (1/8192 : ℝ)))).card : ℝ) ≤
      15 * logBudget n * (n : ℝ)^(1/8192 : ℝ) := by
  let P := floorPow n (1/8192 : ℝ)
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast (show 1 ≤ n by omega)
  have hP : 0 < P := Nat.le_floor (Real.one_le_rpow hnR (by norm_num))
  have hP1 : (1 : ℝ) ≤ P := by exact_mod_cast hP
  have hP2 : 2*(P : ℝ)+1 ≤ 3 * (n : ℝ)^(1/8192 : ℝ) := by
    have hP3 : (P : ℝ) ≤ (n : ℝ)^(1/8192 : ℝ) := Nat.floor_le (by positivity)
    linarith
  have hL := zero_le_one.trans (one_le_logBudget n)
  have hW' : W ⊆ Icc 0 n := hW.trans (Icc_subset_Icc_left (Nat.zero_le 1))
  calc
    _ ≤ (((Nat.log 2 n + 1) * (2*P+1) : ℕ) : ℝ) := by
      exact_mod_cast card_image_longPrimeShiftRoundedBlockEnd_le hP hW'
    _ ≤ (5 * logBudget n) * (3 * (n : ℝ)^(1/8192 : ℝ)) := by
      push_cast
      exact mul_le_mul (DyadicMixedB4TailScale.natLog_succ_le hn le_rfl) hP2
        (by positivity) (by positivity)
    _ = _ := by ring

/-- Squaring costs 1/8192 from the image count, while the interval
and modulus costs save 1/1024 and 1/512, respectively. -/
theorem main_bound {n : ℕ} (hn : 2 ≤ n) (g : ℕ)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ x ≤ n, (x.divisors.card : ℝ) ≤ T) :
    ‖∑ w ∈ longPrimeShiftSieveProductWindow n, longPrimeShiftRemoteWeight n g w *
      longPrimeShiftFixedPrefixRow n (longPrimeShiftFrozenIndex n w)
        (longPrimeShiftRemoteGcdItems n g) w‖ ≤
      9 * (n : ℝ)^(16377/16384 : ℝ) * T^4 * (logBudget n)^5 := by
  let R := longPrimeShiftRemoteLower n
  let V := longPrimeShiftRemoteModulusCap n
  let P := floorPow n (1/8192 : ℝ)
  let W := longPrimeShiftSieveProductWindow n
  let L := logBudget n
  let s := longPrimeShiftRemoteGcdItems n g
  let α := longPrimeShiftRemoteWeight n g
  let Z := W.image (longPrimeShiftRoundedBlockEnd P)
  let X := (n : ℝ)^(16377/16384 : ℝ)
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hnP := zero_lt_one.trans_le hnR
  have hL : 0 ≤ L := zero_le_one.trans (one_le_logBudget n)
  have hR : R ≤ n := Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num))
  have hW : W ⊆ Icc 1 R := by
    intro w hw
    exact mem_Icc.mpr ⟨(Nat.zero_le _).trans_lt (mem_Ioc.mp hw).1, (mem_Ioc.mp hw).2⟩
  have hW' := hW.trans (Icc_subset_Icc_right hR)
  have hs0 : s ⊆ longPrimeShiftRemoteItems n := filter_subset ..
  have hs := hs0.trans (longPrimeShiftRemoteItems_subset_largeStep n)
  have hα (w : ℕ) (hw : w ∈ W) : ‖α w‖ ≤ T^3 * L :=
    norm_longPrimeShiftRemoteWeight_le (mem_Icc.mp (hW' hw)).1 (mem_Icc.mp (hW' hw)).2 g hT hDiv
  have hSieve := norm_longPrimeShiftRoundedPrefixDispersion_sq_le (P := P) (V := V)
    hn1 hR hW hs (fun _ hi => (mem_filter.mp (hs0 hi)).2)
    (fun _ hw _ hi => longPrimeShiftSieve_frozenIndex_lt_prime hn1 (hs0 hi) hw)
    α (by positivity : 0 ≤ T^3 * L) hα hDiv
  have hRV : Real.pi * (R : ℝ) + (V : ℝ)^2 ≤ 5 * (n : ℝ)^(1023/1024 : ℝ) := by
    have h₁ : (R : ℝ) ≤ (n : ℝ)^(1023/1024 : ℝ) := Nat.floor_le (by positivity)
    have h₂ : (V : ℝ) ≤ (n : ℝ)^(511/1024 : ℝ) := Nat.floor_le (by positivity)
    have h₃ : (V : ℝ)^2 ≤ (n : ℝ)^(1023/1024 : ℝ) := by
      refine (pow_le_pow_left₀ (Nat.cast_nonneg V) h₂ 2).trans ?_
      rw [pow_two, ← Real.rpow_add hnP]
      exact Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)
    have h₄ := mul_le_mul Real.pi_le_four h₁ (Nat.cast_nonneg _) (by norm_num)
    linarith only [h₃, h₄]
  have hPow : (n : ℝ)^(1/8192 : ℝ) * (n : ℝ)^(1023/1024 : ℝ) * (n : ℝ) = X^2 := by
    unfold X
    rw [pow_two, ← Real.rpow_add hnP, ← Real.rpow_add hnP]
    conv_lhs => rhs; rw [← Real.rpow_one (n : ℝ)]
    rw [← Real.rpow_add hnP]
    norm_num
  have hX : 0 ≤ X := by unfold X; positivity
  apply le_of_sq_le_sq _ (by change 0 ≤ 9 * X * T^4 * L^5; positivity)
  refine hSieve.trans ?_
  change (Z.card : ℝ) *
    ((Real.pi * (R : ℝ) + (V : ℝ)^2) * (T^3*L)^2 * T^2 * L^6 * (n : ℝ) * L) ≤
    (9 * X * T^4 * L^5)^2
  calc
    _ ≤ (15 * L * (n : ℝ)^(1/8192 : ℝ)) *
          ((5 * (n : ℝ)^(1023/1024 : ℝ)) * (T^3*L)^2 * T^2 * L^6 * (n : ℝ) * L) := by
      have hZ : (Z.card : ℝ) ≤ 15 * L * (n : ℝ)^(1/8192 : ℝ) := image_bound hn hW'
      gcongr
    _ = 75 * ((n : ℝ)^(1/8192 : ℝ) * (n : ℝ)^(1023/1024 : ℝ) * (n : ℝ)) *
        T^8 * L^10 := by ring
    _ ≤ 81 * X^2 * T^8 * L^10 := by rw [hPow]; gcongr; norm_num
    _ = _ := by ring

theorem frozen_bound {n : ℕ} (hn : 2 ≤ n)
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ x ≤ n, (x.divisors.card : ℝ) ≤ T) :
    ‖longPrimeShiftSieveFrozenRows n‖ ≤
      10 * (n : ℝ)^(16377/16384 : ℝ) * T^6 * (logBudget n)^5 := by
  let W := longPrimeShiftSieveProductWindow n
  let L := logBudget n
  let X := (n : ℝ)^(16377/16384 : ℝ)
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hL : 1 ≤ L := one_le_logBudget n
  have hT0 := zero_le_one.trans hT
  have hL0 := zero_le_one.trans hL
  have hX : 0 ≤ X := by unfold X; positivity
  have hW : W ⊆ Icc 1 n := by
    intro w hw
    exact mem_Icc.mpr ⟨(Nat.zero_le _).trans_lt (mem_Ioc.mp hw).1,
      (mem_Ioc.mp hw).2.trans (Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num)))⟩
  rw [frozen_eq hn1]
  calc
    _ ≤ ∑ _g ∈ n.divisors, 10 * X * T^5 * L^5 := by
      refine (norm_sum_le ..).trans (sum_le_sum fun g _ => ?_)
      have hs : longPrimeShiftRemoteGcdItems n g ⊆ largeStepItems n :=
        (filter_subset ..).trans (longPrimeShiftRemoteItems_subset_largeStep n)
      refine (norm_sub_le ..).trans ((add_le_add (main_bound hn g hT0 hDiv)
        (dividing_total hn1 hW hs g hT0 hDiv)).trans ?_)
      calc
        _ ≤ 9 * X * T^5 * L^5 + X * T^5 * L^5 := by
          have hY : (n : ℝ)^(145/256 : ℝ) ≤ X :=
            Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)
          change 9 * X * T^4 * L^5 + (n : ℝ)^(145/256 : ℝ) * T^5 * L^3 ≤ _
          gcongr <;> norm_num
        _ = _ := by ring
    _ = (n.divisors.card : ℝ) * (10 * X * T^5 * L^5) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ T * (10 * X * T^5 * L^5) := mul_le_mul_of_nonneg_right (hDiv n le_rfl) (by positivity)
    _ = _ := by unfold X L; ring

theorem frozen_saving (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N, ‖longPrimeShiftSieveFrozenRows n‖ ≤ e * (n : ℝ) := by
  obtain ⟨D, hD, hDiv⟩ := divisor_envelope_for_power 262144 (by norm_num)
  have hGrowth : ∀ᶠ n : ℕ in atTop,
      10 * (n : ℝ)^(16377 / 16384 : ℝ) * (D * (n : ℝ)^(1 / 262144 : ℝ))^6 *
        (logBudget n)^5 ≤ e * (n : ℝ) :=
    eventually_power_log_budget_at_exponent (show (0 : ℝ) < 1/262144 by norm_num)
      (show (16377/16384 : ℝ) + (1/262144 : ℝ) * ((6+5 : ℕ) : ℝ) < 1 by norm_num)
      hD (by norm_num) he
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop (2 : ℕ), hGrowth] with n hn hG
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast (show 1 ≤ n by omega)
  have hT := one_le_mul_of_one_le_of_one_le hD (Real.one_le_rpow hnR
    (by norm_num : (0 : ℝ) ≤ 1/262144))
  exact (frozen_bound hn hT (hDiv n)).trans hG

end Low

/-- All sufficiently large integers, in complex norm. No GRH input. -/
theorem longPrimeShiftSieveRows_norm_saving (e : ℝ) (he : 0 < e) :
    ∃ N : ℕ, ∀ n ≥ N, ‖longPrimeShiftSieveRows n‖ ≤ e * (n : ℝ) := by
  obtain ⟨N₁, h₁⟩ := longPrimeShift_rounded_prefix_saving (e/2) (by positivity)
  obtain ⟨N₂, h₂⟩ := Low.frozen_saving (e/2) (by positivity)
  refine ⟨max N₁ N₂, fun n hn => ?_⟩
  have h₃ : ‖longPrimeShiftSieveRows n - longPrimeShiftSieveFrozenRows n‖ ≤
      e/2 * (n : ℝ) :=
    h₁ n (by omega) _ (longPrimeShiftRemoteItems_subset_largeStep n)
      (fun _ a c => a*c ∈ longPrimeShiftSieveProductWindow n)
  calc
    _ = ‖longPrimeShiftSieveRows n - longPrimeShiftSieveFrozenRows n +
        longPrimeShiftSieveFrozenRows n‖ := by rw [sub_add_cancel]
    _ ≤ _ := (norm_add_le ..).trans ((add_le_add h₃ (h₂ n (by omega))).trans_eq (by ring))

theorem longPrimeShiftSieveRows_saving :
    eventually_small_real_part_on_even longPrimeShiftSieveRows := by
  intro e he
  obtain ⟨N, hN⟩ := longPrimeShiftSieveRows_norm_saving e he
  exact ⟨N, fun n hn _ => (Complex.abs_re_le_norm _).trans (hN n hn)⟩

end GoldbachB13Mid

end

#print axioms GoldbachB13Mid.Low.dividing_total
#print axioms GoldbachB13Mid.Low.frozen_bound
#print axioms GoldbachB13Mid.longPrimeShiftSieveRows_norm_saving
#print axioms GoldbachB13Mid.longPrimeShiftSieveRows_saving
