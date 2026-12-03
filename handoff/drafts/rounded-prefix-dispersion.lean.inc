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
    (alpha : ℕ → ℂ) {B T : ℝ} (hB : 0 ≤ B) (hAlpha : ∀ w ∈ W, ‖alpha w‖ ≤ B)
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
    (by unfold K; positivity) hLocal

end GoldbachB13Mid

end

end
