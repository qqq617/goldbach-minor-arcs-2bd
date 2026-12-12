import LowBase

/-!
Product reindexing, strict cutoffs, and the rounded large sieve.
Adapted from handoff/drafts/low-sieve-slice.lean.txt and
handoff/drafts/rounded-prefix-dispersion.lean.inc.
LowBase is the conditional receipt plus the archived prime-product frequencies.
-/

namespace GoldbachB13Mid

theorem low_le_pow {n k : ℕ} {s : ℝ} (h : k ≤ floorPow n s) :
    (k : ℝ) ≤ (n : ℝ) ^ s :=
  (show (k : ℝ) ≤ (floorPow n s : ℝ) from by exact_mod_cast h).trans
    (Nat.floor_le (by positivity : 0 ≤ (n : ℝ) ^ s))

theorem low_pow_lt {n k : ℕ} {s : ℝ} (h : floorPow n s < k) :
    (n : ℝ) ^ s < (k : ℝ) := by
  calc
    (n : ℝ) ^ s < (floorPow n s : ℝ) + 1 := Nat.lt_floor_add_one _
    _ ≤ (k : ℝ) := by exact_mod_cast Nat.succ_le_of_lt h

end GoldbachB13Mid

section

open Finset
open scoped Classical

noncomputable section

namespace GoldbachB13Mid

set_option maxHeartbeats 2900000 in
theorem longPrimeShift_weighted_inner_eq_of_product_region {n : ℕ} (i : ℕ × ℕ) (W : Finset ℕ)
    (hPos : ∀ w ∈ W, 0 < w) (hCut : ∀ w ∈ W, fixedTypeIIProductCutoff n i < w) (F : ℕ → ℂ) :
    (∑ a ∈ (leftDivisors n).filter (fun a => i.2.gcd n ∣ a), leftDivisorWeight n a *
        ∑ c ∈ (longPrimeShiftCompatibleCofactors n i a).filter (fun c => a*c ∈ W),
          (typeIIFixedConvolutionCoefficient n c : ℂ) * F (a * c)) =
      ∑ w ∈ W,
        longPrimeShiftRemoteWeight n (i.2.gcd n) w * (if i.1 ∣ w then 0 else F w) := by
  let g := i.2.gcd n
  let K := n - floorPow n (1593 / 1600 : ℝ) - 1
  let A := (leftDivisors n).filter (fun a => g ∣ a)
  let C (a : ℕ) := (longPrimeShiftCompatibleCofactors n i a).filter (fun c => a*c ∈ W)
  let Q (a w : ℕ) := a ∣ w ∧ Squarefree (w / a)
  let P (w : ℕ) := w ≤ K ∧ n.gcd w ≤ floorPow n (1 / 4096 : ℝ)
  let Y (a : ℕ) := W.filter (fun w => Q a w ∧ P w ∧ ¬i.1 ∣ w)
  have hAC (a : ℕ) (ha : a ∈ A) : 0 < a :=
    (Nat.zero_le _).trans_lt (mem_Ioc.mp (mem_filter.mp ha).1).1
  have hMem (a : ℕ) (ha : a ∈ A) (c : ℕ) : c ∈ C a ↔ a * c ∈ Y a := by
    have ha0 := hAC a ha
    have hCancel : a * c / a = c := Nat.mul_div_cancel_left c ha0
    constructor
    · intro hc
      obtain ⟨hc, hw⟩ := mem_filter.mp hc
      obtain ⟨hc, hSF, hG, hP⟩ := mem_filter.mp hc
      have hCap : a * c ≤ K := by
        simpa only [Nat.mul_comm c a] using (Nat.le_div_iff_mul_le ha0).mp (mem_Ioc.mp hc).2
      exact mem_filter.mpr ⟨hw, ⟨dvd_mul_right a c, hCancel.symm ▸ hSF⟩, ⟨hCap, hG⟩, hP⟩
    · intro hc
      obtain ⟨hw, ⟨_, hSF⟩, ⟨hCap, hG⟩, hP⟩ := mem_filter.mp hc
      have hLower : fixedTypeIIProductCutoff n i / a < c := (Nat.div_lt_iff_lt_mul ha0).mpr
        (by simpa only [Nat.mul_comm c a] using hCut _ hw)
      have hUpper : c ≤ K / a := (Nat.le_div_iff_mul_le ha0).mpr
        (by simpa only [Nat.mul_comm c a] using hCap)
      exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_Ioc.mpr ⟨hLower, hUpper⟩,
        hCancel ▸ hSF, hG, hP⟩, hw⟩
  have hReindex (a : ℕ) (ha : a ∈ A) :
      (∑ c ∈ C a, (typeIIFixedConvolutionCoefficient n c : ℂ) * F (a * c)) =
        ∑ w ∈ Y a, (typeIIFixedConvolutionCoefficient n (w / a) : ℂ) * F w := by
    have ha0 := hAC a ha
    refine sum_bij (fun c _ => a * c) (fun c hc => (hMem a ha c).mp hc)
      (fun c _ d _ h => Nat.eq_of_mul_eq_mul_left ha0 h) ?_ ?_
    · intro w hw
      have hd : a ∣ w := (mem_filter.mp hw).2.1.1
      have hm : a * (w / a) = w := Nat.mul_div_cancel' hd
      exact ⟨w / a, (hMem a ha (w / a)).mpr (hm.symm ▸ hw), hm⟩
    · intro c _
      rw [Nat.mul_div_cancel_left c ha0]
  have hWeight (w : ℕ) (hw : w ∈ W) :
      A.filter (fun a => Q a w) =
        w.divisors.filter (fun a => a ∈ leftDivisors n ∧ g ∣ a ∧ Squarefree (w / a)) := by
    have hw0 : w ≠ 0 := (hPos w hw).ne'
    ext a
    simp only [A, Q, mem_filter, Nat.mem_divisors]
    tauto
  change (∑ a ∈ A, leftDivisorWeight n a * ∑ c ∈ C a,
    (typeIIFixedConvolutionCoefficient n c : ℂ) * F (a * c)) =
      ∑ w ∈ W, longPrimeShiftRemoteWeight n g w * (if i.1 ∣ w then 0 else F w)
  calc
    _ = ∑ a ∈ A, leftDivisorWeight n a * ∑ w ∈ Y a,
        (typeIIFixedConvolutionCoefficient n (w / a) : ℂ) * F w :=
      sum_congr rfl fun a ha => congrArg (leftDivisorWeight n a * ·) (hReindex a ha)
    _ = ∑ w ∈ W, ∑ a ∈ A, if Q a w ∧ P w ∧ ¬i.1 ∣ w then
        leftDivisorWeight n a * (typeIIFixedConvolutionCoefficient n (w / a) : ℂ) * F w else 0 := by
      simp_rw [Y, sum_filter, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun w _ => sum_congr rfl fun a _ => ?_
      by_cases h : Q a w ∧ P w ∧ ¬i.1 ∣ w <;> simp [h, mul_assoc]
    _ = _ := by
      refine sum_congr rfl fun w hw => ?_
      by_cases hPW : P w
      · by_cases hb : i.1 ∣ w
        · simp [hb]
        · have hGate (a : ℕ) : (Q a w ∧ P w ∧ ¬i.1 ∣ w) ↔ Q a w := by simp [hPW, hb]
          simp only [hGate, ite_eq_right hb, ← sum_filter]
          rw [← sum_mul, hWeight w hw, longPrimeShiftRemoteWeight, ite_eq_left hPW]
      · have hBad : ¬(w ≤ K ∧ n.gcd w ≤ floorPow n (1 / 4096 : ℝ)) := hPW
        rw [longPrimeShiftRemoteWeight, ite_eq_right hBad]
        simp [hPW]

end GoldbachB13Mid

end

end

section

open Finset B13BoundedStepProductSavingProof
open scoped Classical

noncomputable section

namespace GoldbachB13Mid

def longPrimeShiftSieveProductWindow (n : ℕ) : Finset ℕ :=
  Ioc (floorPow n (145 / 256 : ℝ)) (longPrimeShiftRemoteLower n)

def longPrimeShiftSieveRows (n : ℕ) : ℂ :=
  longPrimeShiftReciprocalWindowRows n (longPrimeShiftRemoteItems n)
    (fun _ a c => a*c ∈ longPrimeShiftSieveProductWindow n) 0 (n-1)

private theorem longPrimeShiftSieve_wv_lb {n w : ℕ} (hn : 1 ≤ n) {i : ℕ × ℕ}
    (hi : i ∈ longPrimeShiftRemoteItems n) (hw : w ∈ longPrimeShiftSieveProductWindow n) :
    (n : ℝ)^(545 / 512 : ℝ) < (w : ℝ) * (itemStep i : ℝ) := by
  have hnP : (0 : ℝ) < n := by exact_mod_cast hn
  have hwR : (n : ℝ)^(145 / 256 : ℝ) < (w : ℝ) := low_pow_lt (mem_Ioc.mp hw).1
  have hvR : (n : ℝ)^(255 / 512 : ℝ) < (itemStep i : ℝ) :=
    low_pow_lt (mem_filter.mp (mem_filter.mp hi).1).2
  calc
    _ = (n : ℝ)^(145 / 256 : ℝ) * (n : ℝ)^(255 / 512 : ℝ) := by rw [← Real.rpow_add hnP]; norm_num
    _ < _ := mul_lt_mul'' hwR hvR (by positivity) (by positivity)

theorem longPrimeShiftSieve_cutoff_lt {n w : ℕ} (hn : 1 ≤ n) {i : ℕ × ℕ}
    (hi : i ∈ longPrimeShiftRemoteItems n) (hw : w ∈ longPrimeShiftSieveProductWindow n) :
    fixedTypeIIProductCutoff n i < w := by
  let v := itemStep i
  let g := n.gcd v
  let q := v/g
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hnP := zero_lt_one.trans_le hnR
  have hs := longPrimeShiftRemoteItems_subset_largeStep n hi
  have hData := largeStepItem_data hs
  have hg : g = i.2.gcd n := by
    change n.gcd (i.2*i.1) = i.2.gcd n
    rw [Nat.gcd_mul_left_right_of_gcd_eq_one
      ((hData.1.2.2.1.coprime_iff_not_dvd.mpr hData.1.2.2.2).symm.gcd_eq_one), Nat.gcd_comm]
  have hgCap : g ≤ floorPow n (1 / 64 : ℝ) := by
    rw [hg]
    exact (mem_filter.mp (mem_filter.mp (mem_filter.mp hi).1).1).2
  have hv : 0 < v := largeStepItem_positive hs
  have hgD : g ∣ v := Nat.gcd_dvd_right ..
  have hgP : 0 < g := Nat.gcd_pos_of_pos_right _ hv
  have hqP : 0 < q := Nat.div_pos (Nat.le_of_dvd hv hgD) hgP
  have hgR : (0 : ℝ) < g := by exact_mod_cast hgP
  have hEq : (q : ℝ) * (g : ℝ) = (v : ℝ) := by exact_mod_cast Nat.div_mul_cancel hgD
  have hWide := longPrimeShiftSieve_wv_lb hn hi hw
  have hLg : (floorPow n (127 / 128 : ℝ) : ℝ) * (g : ℝ) < (w : ℝ) * v := by
    calc
      _ ≤ (n : ℝ)^(127 / 128 : ℝ) * (n : ℝ)^(1 / 64 : ℝ) := by
        gcongr
        · exact Nat.floor_le (by positivity)
        · exact low_le_pow hgCap
      _ ≤ (n : ℝ)^(545 / 512 : ℝ) := by
        rw [← Real.rpow_add hnP]
        exact Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)
      _ < _ := hWide
  have hFirst : floorPow n (127 / 128 : ℝ) / q < w := by
    apply (Nat.div_lt_iff_lt_mul hqP).mpr
    have h := (mul_lt_mul_iff_left₀ hgR).mp (show
      (floorPow n (127 / 128 : ℝ) : ℝ) * (g : ℝ) < ((w : ℝ) * (q : ℝ)) * (g : ℝ) by
      rwa [mul_assoc, hEq])
    exact_mod_cast h
  have hSecond : i.1 / floorPow n (7 / 128 : ℝ) < w :=
    ((Nat.div_le_self ..).trans (hData.1.2.1.trans
      (floorPow_mono hn (by norm_num : (1 / 2 : ℝ) ≤ 145 / 256)))).trans_lt (mem_Ioc.mp hw).1
  exact max_lt hFirst hSecond

theorem longPrimeShiftSieve_product_gt {n w : ℕ} (hn : 1 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1 / 1024 : ℝ)) {i : ℕ × ℕ}
    (hi : i ∈ longPrimeShiftRemoteItems n) (hw : w ∈ longPrimeShiftSieveProductWindow n) :
    highFarStripProductCap n < w * itemStep i := by
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hnP := zero_lt_one.trans_le hnR
  have h : ((highFarStripProductCap n : ℕ) : ℝ) ≤ (n : ℝ)^(545 / 512 : ℝ) := by
    change ((2 * ⌊(n : ℝ)^(4097/4096 : ℝ)⌋₊ : ℕ) : ℝ) ≤ _
    rw [Nat.cast_mul, Nat.cast_ofNat]
    calc
      _ ≤ (n : ℝ)^(1 / 1024 : ℝ) * (n : ℝ)^(4097 / 4096 : ℝ) := by
        exact mul_le_mul hScale (Nat.floor_le (by positivity)) (Nat.cast_nonneg _) (by positivity)
      _ ≤ _ := by
        rw [← Real.rpow_add hnP]
        exact Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)
  exact_mod_cast h.trans_lt (longPrimeShiftSieve_wv_lb hn hi hw)

theorem longPrimeShiftSieve_frozenIndex_lt_prime {n w : ℕ} (hn : 1 ≤ n)
    {i : ℕ × ℕ} (hi : i ∈ longPrimeShiftRemoteItems n) (hw : w ∈ longPrimeShiftSieveProductWindow n) :
    longPrimeShiftFrozenIndex n w < i.1 := by
  let U := longPrimeShiftRoundedBlockEnd (floorPow n (1 / 8192 : ℝ)) w
  have hwR : (n : ℝ)^(145 / 256 : ℝ) < (w : ℝ) := low_pow_lt (mem_Ioc.mp hw).1
  have hbR : (n : ℝ)^(111 / 256 : ℝ) < (i.1 : ℝ) :=
    low_pow_lt (largeStepItem_data (longPrimeShiftRemoteItems_subset_largeStep n hi)).1.1
  have hnP : (0 : ℝ) < n := by exact_mod_cast hn
  have hW : (n : ℝ) < (i.1 : ℝ) * (w : ℝ) := by
    calc
      _ = (n : ℝ)^(111 / 256 : ℝ) * (n : ℝ)^(145 / 256 : ℝ) := by
        rw [← Real.rpow_add hnP, show (111 / 256 : ℝ) + 145 / 256 = 1 by norm_num, Real.rpow_one]
      _ < _ := mul_lt_mul'' hbR hwR (by positivity) (by positivity)
  have hU : w ≤ U := (longPrimeShiftRoundedBlockEnd_spec ..).1
  have hU0 : 0 < U := ((Nat.zero_le _).trans_lt (mem_Ioc.mp hw).1).trans_le hU
  change (n-1)/U < i.1
  apply (Nat.div_lt_iff_lt_mul hU0).mpr
  exact ((Nat.sub_lt (by omega : 0 < n) (by decide : 0 < 1)).trans
    (by exact_mod_cast hW : n < i.1*w)).trans_le (Nat.mul_le_mul_left _ hU)

def longPrimeShiftSieveFrozenRows (n : ℕ) : ℂ :=
  longPrimeShiftReciprocalPrefixRows n (longPrimeShiftRemoteItems n)
    (fun _ a c => a*c ∈ longPrimeShiftSieveProductWindow n) (longPrimeShiftFrozenIndex n)

set_option maxHeartbeats 2400000 in
theorem longPrimeShiftSieveFrozenRows_eq_weighted {n : ℕ} (hn : 1 ≤ n) :
    longPrimeShiftSieveFrozenRows n =
      ∑ i ∈ longPrimeShiftRemoteItems n, itemCoefficient i *
        ∑ w ∈ longPrimeShiftSieveProductWindow n, longPrimeShiftRemoteWeight n (i.2.gcd n) w *
          (if i.1 ∣ w then 0 else ∑ j ∈ Ioc 0 (longPrimeShiftFrozenIndex n w),
            primeDivisorReciprocalKernel i.1 i.2 (n-w*j)) := by
  unfold longPrimeShiftSieveFrozenRows
  have hJ (w : ℕ) (hw : 0 < w) : longPrimeShiftFrozenIndex n w ≤ (n-1)/w :=
    Nat.div_le_div_left (longPrimeShiftRoundedBlockEnd_spec ..).1 hw
  rw [longPrimeShiftReciprocalPrefixRows_eq_direct _ _ _ _ hJ]
  refine sum_congr rfl fun i hi => congrArg (itemCoefficient i * ·) ?_
  have hReindex := longPrimeShift_weighted_inner_eq_of_product_region i (longPrimeShiftSieveProductWindow n)
    (fun w hw => (Nat.zero_le _).trans_lt (mem_Ioc.mp hw).1)
    (fun w hw => longPrimeShiftSieve_cutoff_lt hn hi hw)
    (fun w => ∑ j ∈ Ioc 0 (longPrimeShiftFrozenIndex n w),
      primeDivisorReciprocalKernel i.1 i.2 (n-w*j))
  -- The direct formula and the product filter can use different decidability instances.
  refine Eq.trans ?_ hReindex
  refine sum_congr rfl fun a _ => congrArg (leftDivisorWeight n a * ·) ?_
  refine sum_congr ?_ fun _ _ => rfl
  ext c
  simp only [mem_filter]

end GoldbachB13Mid

end

end
section

open Finset
open scoped Classical

namespace GoldbachB13Mid

set_option maxHeartbeats 2700000 in
theorem sum_roundedPrefixMass_le {n P : ℕ} (hn : 1 ≤ n)
    {W : Finset ℕ} (hW : W ⊆ Icc 1 n) :
    (∑ u ∈ W.image (longPrimeShiftRoundedBlockEnd P),
      (((n-1)/u : ℕ) : ℝ) *
        ((W.filter (fun w => longPrimeShiftRoundedBlockEnd P w = u)).card : ℝ)) ≤
      (n : ℝ) * B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.logBudget n := by
  let U := longPrimeShiftRoundedBlockEnd P
  let Z := W.image U
  let J (u : ℕ) := (n-1)/u
  have hnP : (0 : ℝ) < (n : ℝ) := by exact_mod_cast hn
  have hMap (w : ℕ) (hw : w ∈ W) : U w ∈ Z := mem_image.mpr ⟨w, hw, rfl⟩
  change (∑ u ∈ Z, (J u : ℝ) * ((W.filter (fun w => U w = u)).card : ℝ)) ≤ _
  calc
    _ = ∑ u ∈ Z, ∑ w ∈ W.filter (fun w => U w = u), (J (U w) : ℝ) := by
      refine sum_congr rfl fun u _ => ?_
      have h := sum_congr (rfl : W.filter (fun w => U w = u) = _) (fun w hw =>
        congrArg (fun u => (J u : ℝ)) ((mem_filter.mp hw).2))
      rw [h, sum_const, nsmul_eq_mul, mul_comm]
    _ = ∑ w ∈ W, (J (U w) : ℝ) := sum_fiberwise_of_maps_to hMap _
    _ ≤ ∑ w ∈ W, (n : ℝ) * (w : ℝ)⁻¹ := by
      refine sum_le_sum fun w hw => ?_
      have hw0 : 0 < w := (mem_Icc.mp (hW hw)).1
      have hwR : (0 : ℝ) < w := by exact_mod_cast hw0
      have hJU : J (U w) * w ≤ n :=
        (Nat.mul_le_mul_left _ (longPrimeShiftRoundedBlockEnd_spec P w).1).trans
          ((Nat.div_mul_le_self (n-1) (U w)).trans (Nat.sub_le ..))
      rw [← div_eq_mul_inv]
      exact (le_div_iff₀ hwR).mpr (by exact_mod_cast hJU)
    _ ≤ _ := by
      rw [← mul_sum]
      refine mul_le_mul_of_nonneg_left
        ((sum_le_sum_of_subset_of_nonneg hW fun _ _ _ => by positivity).trans ?_) (Nat.cast_nonneg _)
      exact (sum_inv_Icc_le n).trans
        (add_le_add le_rfl (Real.log_le_log hnP (by linarith : (n : ℝ) ≤ n + 2)))

theorem norm_sum_roundedPrefixWindows_sq_le {n P : ℕ} (hn : 1 ≤ n)
    {W : Finset ℕ} (hW : W ⊆ Icc 1 n) (F : ℕ → ℂ) {A : ℝ} (hA : 0 ≤ A)
    (h : ∀ u ∈ W.image (longPrimeShiftRoundedBlockEnd P), ‖F u‖^2 ≤
      A * (↑((n-1)/u : ℕ) : ℝ) * ((W.filter (fun w => longPrimeShiftRoundedBlockEnd P w = u)).card : ℝ)) :
    ‖∑ u ∈ W.image (longPrimeShiftRoundedBlockEnd P), F u‖^2 ≤
      ((W.image (longPrimeShiftRoundedBlockEnd P)).card : ℝ) *
        (A * (n : ℝ) * B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.logBudget n) := by
  let Z := W.image (longPrimeShiftRoundedBlockEnd P)
  have hTriangle := norm_sum_le Z F
  have hCS := sum_mul_sq_le_sq_mul_sq Z (fun _ => (1 : ℝ)) (fun u => ‖F u‖)
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at hCS
  have hNorm : (∑ u ∈ Z, ‖F u‖^2) ≤
      A * (n : ℝ) * B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.logBudget n := by
    calc
      _ ≤ ∑ u ∈ Z, A * (↑((n-1)/u : ℕ) : ℝ) *
            ((W.filter (fun w => longPrimeShiftRoundedBlockEnd P w = u)).card : ℝ) := sum_le_sum h
      _ = A * ∑ u ∈ Z, (↑((n-1)/u : ℕ) : ℝ) *
            ((W.filter (fun w => longPrimeShiftRoundedBlockEnd P w = u)).card : ℝ) := by
        rw [mul_sum]
        exact sum_congr rfl fun _ _ => mul_assoc ..
      _ ≤ _ := by
        rw [mul_assoc]
        exact mul_le_mul_of_nonneg_left (sum_roundedPrefixMass_le hn hW) hA
  exact (pow_le_pow_left₀ (norm_nonneg _) hTriangle 2).trans
    (hCS.trans (mul_le_mul_of_nonneg_left hNorm (Nat.cast_nonneg _)))

end GoldbachB13Mid

end

section

open Finset
open scoped Classical

noncomputable section

namespace GoldbachB13Mid

def longPrimeShiftFixedPrefixRow (n J : ℕ) (s : Finset (ℕ × ℕ)) (w : ℕ) : ℂ :=
  ∑ i ∈ s, itemCoefficient i * ∑ j ∈ Icc 1 J, primeDivisorReciprocalKernel i.1 i.2 (n-w*j)

set_option maxHeartbeats 4800000 in
theorem norm_longPrimeShiftRoundedPrefixDispersion_sq_le {n P R V : ℕ} (hn : 1 ≤ n) (hR : R ≤ n)
    {W : Finset ℕ} (hW : W ⊆ Icc 1 R) {s : Finset (ℕ × ℕ)} (hs : s ⊆ largeStepItems n)
    (hV : ∀ i ∈ s, itemStep i ≤ V)
    (hJ : ∀ w ∈ W, ∀ i ∈ s, (n-1)/longPrimeShiftRoundedBlockEnd P w < i.1)
    (alpha : ℕ → ℂ) {B T : ℝ} (_hB : 0 ≤ B) (hAlpha : ∀ w ∈ W, ‖alpha w‖ ≤ B)
    (hT : ∀ j ≤ n, (j.divisors.card : ℝ) ≤ T) :
    ‖∑ w ∈ W, alpha w * longPrimeShiftFixedPrefixRow n
      ((n-1)/longPrimeShiftRoundedBlockEnd P w) s w‖^2 ≤
      ((W.image (longPrimeShiftRoundedBlockEnd P)).card : ℝ) *
        ((Real.pi * (R : ℝ) + (V : ℝ)^2) * B^2 * T^2 *
          (B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.logBudget n)^6 * (n : ℝ) *
          B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.logBudget n) := by
  let L := B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.logBudget n
  let U := longPrimeShiftRoundedBlockEnd P
  let Z := W.image U
  let J (u : ℕ) := (n-1)/u
  let A (u : ℕ) := W.filter (fun w => U w = u)
  let z (u w : ℕ) := if w ∈ A u then alpha w else 0
  let F (u : ℕ) := ∑ w ∈ A u, alpha w * longPrimeShiftFixedPrefixRow n (J u) s w
  let K := (Real.pi * (R : ℝ) + (V : ℝ)^2) * B^2 * T^2 * L^6
  let I := Ico 1 (1+R)
  have hL : 0 ≤ L := zero_le_one.trans (B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.one_le_logBudget n)
  have hi (u : ℕ) : A u ⊆ I := by
    intro w hw
    have hData := mem_Icc.mp (hW (mem_filter.mp hw).1)
    exact mem_Ico.mpr ⟨hData.1, by omega⟩
  have hZ (u : ℕ) : F u = ∑ w ∈ I, z u w * longPrimeShiftFixedPrefixRow n (J u) s w := by
    refine (sum_congr rfl fun w hw => ?_).trans
      (sum_subset (hi u) fun w _ hw => by simp only [z, ite_eq_right hw, zero_mul])
    simp [z, hw]
  have hSq (u : ℕ) : (∑ w ∈ I, ‖z u w‖^2) ≤ ((A u).card : ℝ)*B^2 := by
    rw [← sum_subset (hi u) (fun w _ hw => by simp [z, hw])]
    calc
      _ ≤ ∑ _w ∈ A u, B^2 := by
        refine sum_le_sum fun w hw => ?_
        simp only [z, ite_eq_left hw]
        exact pow_le_pow_left₀ (norm_nonneg _) (hAlpha w (mem_filter.mp hw).1) 2
      _ = _ := by rw [sum_const, nsmul_eq_mul]
  have hWnd (u w : ℕ) (hw : z u w ≠ 0) : w*J u ≤ n := by
    have hwA : w ∈ A u := by by_contra h; exact hw (ite_eq_right h)
    have hWU : w ≤ u := (mem_filter.mp hwA).2 ▸ (longPrimeShiftRoundedBlockEnd_spec P w).1
    have hJu : u*J u ≤ n := by
      rw [Nat.mul_comm]
      exact (Nat.div_mul_le_self (n-1) u).trans (Nat.sub_le ..)
    exact (Nat.mul_le_mul_right _ hWU).trans hJu
  have hLocal (u : ℕ) (hu : u ∈ Z) :
      ‖F u‖^2 ≤ K * (J u : ℝ) * ((A u).card : ℝ) := by
    obtain ⟨v, hv, he⟩ := mem_image.mp hu
    have hp (i : ℕ × ℕ) (hi : i ∈ s) : J u < i.1 := by
      rw [← he]
      exact hJ v hv i hi
    have hDiv (j : ℕ) (hj : j ∈ Icc 1 (J u)) : (j.divisors.card : ℝ) ≤ T :=
      hT j ((mem_Icc.mp hj).2.trans ((Nat.div_le_self ..).trans (Nat.sub_le ..)))
    have h := norm_longPrimeShiftPrefixDispersion_sq_le (M := 1) (N := R)
      hn hs hV hp (z u) (fun w _ hw => hWnd u w hw) hDiv
    rw [hZ u]
    calc
      _ ≤ ((J u : ℝ)*T^2*L^6) *
          ((Real.pi * (R : ℝ) + (V : ℝ)^2) * ∑ w ∈ I, ‖z u w‖^2) := h
      _ ≤ ((J u : ℝ)*T^2*L^6) * ((Real.pi * (R : ℝ) + (V : ℝ)^2) * (((A u).card : ℝ)*B^2)) := by
        gcongr
        exact hSq u
      _ = _ := by unfold K; ring
  have hMap (w : ℕ) (hw : w ∈ W) : U w ∈ Z := mem_image.mpr ⟨w, hw, rfl⟩
  have hEq :
      (∑ w ∈ W, alpha w * longPrimeShiftFixedPrefixRow n (J (U w)) s w) = ∑ u ∈ Z, F u := by
    rw [← sum_fiberwise_of_maps_to hMap (fun w => alpha w * longPrimeShiftFixedPrefixRow n (J (U w)) s w)]
    refine sum_congr rfl fun u _ => sum_congr rfl fun w hw => ?_
    rw [(mem_filter.mp hw).2]
  change ‖∑ w ∈ W, alpha w * longPrimeShiftFixedPrefixRow n (J (U w)) s w‖^2 ≤ _
  rw [hEq]
  exact norm_sum_roundedPrefixWindows_sq_le hn (hW.trans (Icc_subset_Icc_right hR)) F
    (by positivity) hLocal

end GoldbachB13Mid

end

end

#print axioms GoldbachB13Mid.longPrimeShiftSieveFrozenRows_eq_weighted
#print axioms GoldbachB13Mid.norm_longPrimeShiftRoundedPrefixDispersion_sq_le
