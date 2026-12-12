import LowShortBound
import LowReduction

/-! Transfer the long-prefix bound to the original short-product rows. -/

noncomputable section
open Finset Filter B13BoundedStepProductSavingProof
open B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail
open scoped Classical

namespace GoldbachB13Mid

namespace Low

/-- The row subset is completely arbitrary within largeStepItems.
The tail threshold is allowed to move upward from the splitting point. -/
structure Zone (n : ℕ) where
  V : ℕ
  items : Finset Item
  edge : ℕ
  minV : longPrimeShiftRemoteModulusCap n ≤ V
  maxV : V ≤ floorPow n (1/2 : ℝ)
  sub : items ⊆ largeStepItems n
  above : floorPow n (11/12 : ℝ) ≤ edge

/-- An extra condition needed only when identifying the full kernel with
a truncated wave. The sieve for the truncated wave does not need it. -/
def Bounded {n : ℕ} (u : Zone n) : Prop := ∀ i ∈ u.items, itemStep i ≤ u.V

def shortKeep (n : ℕ) (i : Item) (a c : ℕ) : Prop :=
  longPrimeShiftLargeProduct n i a c ∧ a*c ≤ floorPow n (11/12 : ℝ)

def shortItems {n : ℕ} (u : Zone n) := u.items.filter
  (fun i => i.2.gcd n ≤ floorPow n (1/4096 : ℝ))

def shortProducts (n : ℕ) := Icc 1 (floorPow n (11/12 : ℝ))

def shortPrime {n : ℕ} (u : Zone n) := longPrimeShiftReciprocalWindowRows n
  u.items (shortKeep n) 0 (n-1)

theorem short_sub {n : ℕ} (u : Zone n) : shortItems u ⊆ largeStepItems n :=
  (filter_subset ..).trans u.sub

theorem n_cap (n : ℕ) : n ≤ highFarStripProductCap n :=
  (by omega : n ≤ 2*n).trans (twice_le_high_far_strip_cap n)

theorem short_cut {n w : ℕ} (hn : 1 ≤ n) (u : Zone n) {i : Item} (hi : i ∈ shortItems u)
    (hv : itemStep i ≤ u.V ∨ n/u.V < w)
    (h : highFarStripProductCap n < w * itemStep i) :
    fixedTypeIIProductCutoff n i < w := by
  have hs := short_sub u hi
  have hG : n.gcd (itemStep i) ≤ floorPow n (1/4096 : ℝ) := by
    rw [itemStep_gcd_eq_gcd_right hs]
    exact (mem_filter.mp hi).2
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hProd := (n_cap n).trans_lt h
  have hCo : floorPow n (8191/8192 : ℝ) ≤ n :=
    Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num))
  refine max_lt (typeIIFactorCutoff_lt_of_supercritical_product hn
    (largeStepItem_positive hs) hG (hCo.trans_lt hProd)) ?_
  have hb : (i.1 : ℝ) ≤ (n : ℝ)^(1/2 : ℝ) := low_le_pow (largeStepItem_data hs).1.2.1
  have hProdV : i.1 * u.V ≤ n := by
    have hm := mul_le_mul hb (low_le_pow u.maxV) (Nat.cast_nonneg _) (by positivity)
    rw [← Real.rpow_add (zero_lt_one.trans_le hnR)] at hm
    exact_mod_cast hm.trans (Real.rpow_le_self_of_one_le hnR (by norm_num))
  rcases hv with hv|hv
  · have hB := (Nat.mul_le_mul_left i.1 hv).trans hProdV
    exact (Nat.div_le_self ..).trans_lt (Nat.lt_of_mul_lt_mul_right (hB.trans_lt hProd))
  · have hu : 0 < u.V := lt_of_lt_of_le (show 0 < longPrimeShiftRemoteModulusCap n from
      Nat.le_floor (Real.one_le_rpow hnR (by norm_num))) u.minV
    exact (Nat.div_le_self ..).trans_lt (((Nat.le_div_iff_mul_le hu).mpr hProdV).trans_lt hv)

def gate (n : ℕ) (i : Item) (w : ℕ) : Prop :=
  highFarStripProductCap n < w * itemStep i ∧ fixedTypeIIProductCutoff n i < w

theorem short_keep_iff {n : ℕ} {i : Item}
    {a c : ℕ} (ha : a ∈ leftDivisors n) (hc : c ∈ longPrimeShiftCompatibleCofactors n i a) :
    shortKeep n i a c ↔
      a*c ∈ (shortProducts n).filter (gate n i) := by
  have ha0 := (Nat.zero_le _).trans_lt (mem_Ioc.mp ha).1
  have hc0 := (Nat.zero_le _).trans_lt (mem_Ioc.mp (mem_filter.mp hc).1).1
  have hcut := (Nat.div_lt_iff_lt_mul ha0).mp (mem_Ioc.mp (mem_filter.mp hc).1).1
  rw [Nat.mul_comm c a] at hcut
  exact ⟨fun h => mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.mul_pos ha0 hc0, h.2⟩, h.1, hcut⟩,
    fun h => ⟨(mem_filter.mp h).2.1, (mem_Icc.mp (mem_filter.mp h).1).2⟩⟩

theorem short_prime_restrict {n : ℕ} (hn : 1 ≤ n) (u : Zone n) :
    shortPrime u =
      longPrimeShiftReciprocalWindowRows n (shortItems u) (shortKeep n) 0 (n-1) := by
  have hSub : shortItems u ⊆ u.items := filter_subset ..
  unfold shortPrime longPrimeShiftReciprocalWindowRows
  refine (sum_subset hSub ?_).symm
  intro i hi hNot
  have hZero (a : ℕ) (ha : i.2.gcd n ∣ a) :
      (longPrimeShiftCompatibleCofactors n i a).filter (shortKeep n i a) = ∅ := by
    apply eq_empty_iff_forall_notMem.mpr
    intro c hc
    obtain ⟨hc, _⟩ := mem_filter.mp hc
    exact hNot (mem_filter.mpr ⟨hi, item_gcd_cap_of_compatible_cofactor hn ha hc⟩)
  refine mul_eq_zero_of_right _ (sum_eq_zero fun a ha => ?_)
  rw [hZero a (mem_filter.mp ha).2, sum_empty, mul_zero]

def shortGroup {n : ℕ} (u : Zone n) (g : ℕ) := (shortItems u).filter (fun i => i.2.gcd n = g)

def gatedPoint (n : ℕ) (s : Finset Item) (w j : ℕ) : ℂ :=
  ∑ i ∈ s, if gate n i w then itemCoefficient i *
    (if i.1 ∣ w then 0 else primeDivisorReciprocalKernel i.1 i.2 (n-w*j)) else 0

def groupOn {n : ℕ} (u : Zone n) (g : ℕ) (W : Finset ℕ) : ℂ :=
  ∑ w ∈ W, longPrimeShiftRemoteWeight n g w *
    ∑ j ∈ Icc 1 ((n-1)/w), gatedPoint n (shortGroup u g) w j

def groupSum {n : ℕ} (u : Zone n) (g : ℕ) : ℂ := groupOn u g (shortProducts n)

theorem group_actual {n : ℕ} (hn : 1 ≤ n) (u : Zone n) (g : ℕ) {W : Finset ℕ}
    (hV : ∀ w ∈ W, Bounded u ∨ n/u.V < w) :
    groupOn u g W = ∑ w ∈ W, longPrimeShiftRemoteWeight n g w *
      ∑ j ∈ Icc 1 ((n-1)/w), actualPoint n (highFarStripProductCap n) (shortGroup u g) w j := by
  refine sum_congr rfl fun w hw => congrArg (_ * ·) (sum_congr rfl fun j _ => ?_)
  refine sum_congr rfl fun i hi => ?_
  have hv : itemStep i ≤ u.V ∨ n/u.V < w :=
    (hV w hw).imp_left fun h => h i (mem_filter.mp (mem_filter.mp hi).1).1
  have hEq : gate n i w ↔ highFarStripProductCap n < w * itemStep i :=
    ⟨And.left, fun h => ⟨h, short_cut hn u (mem_filter.mp hi).1 hv h⟩⟩
  simp only [hEq]

set_option maxHeartbeats 2800000 in
theorem short_reindex {n : ℕ} (hn : 1 ≤ n) (u : Zone n) :
    shortPrime u = ∑ g ∈ n.divisors, groupSum u g := by
  let W := shortProducts n
  let A := longPrimeShiftRemoteWeight n
  let J (w : ℕ) := Icc 1 ((n-1)/w)
  let F (i : Item) (w : ℕ) := ∑ j ∈ J w, primeDivisorReciprocalKernel i.1 i.2 (n-w*j)
  let P := gate n
  let H (i : Item) (w j : ℕ) := if P i w then itemCoefficient i *
    (if i.1 ∣ w then 0 else primeDivisorReciprocalKernel i.1 i.2 (n-w*j)) else 0
  let Y (i : Item) := ∑ w ∈ W, A (i.2.gcd n) w * ∑ j ∈ J w, H i w j
  have hI (m : ℕ) : Ioc 0 m = Icc 1 m := by ext j; simp only [mem_Ioc, mem_Icc]; omega
  have hStart : shortPrime u = ∑ i ∈ shortItems u, Y i := by
    rw [short_prime_restrict hn u]
    unfold longPrimeShiftReciprocalWindowRows
    refine sum_congr rfl fun i _ => ?_
    let Wi := W.filter (P i)
    have hw₀ (w : ℕ) (hw : w ∈ Wi) : 0 < w := (mem_Icc.mp (mem_filter.mp hw).1).1
    have hCut (w : ℕ) (hw : w ∈ Wi) := (mem_filter.mp hw).2.2
    have hRe := longPrimeShift_weighted_inner_eq_of_product_region i Wi hw₀ hCut (F i)
    refine Eq.trans (congrArg (itemCoefficient i * ·) (Eq.trans ?_ hRe)) ?_
    · refine sum_congr rfl fun a ha => congrArg (leftDivisorWeight n a * ·) ?_
      refine sum_congr ?_ fun c _ => ?_
      · ext c
        simp only [mem_filter]
        refine and_congr_right fun hc => ?_
        exact (short_keep_iff (mem_filter.mp ha).1 hc).trans (by
          simp only [Wi, W, P, mem_filter])
      · simp only [Nat.zero_div, hI, F, J]
    · unfold Wi Y
      rw [sum_filter, mul_sum]
      refine sum_congr rfl fun w _ => ?_
      by_cases hp : gate n i w
      · by_cases hb : i.1 ∣ w
        · simp [hp, H, P, hb]
        · simp only [hp, H, P, hb, ↓reduceIte, F, A, ← mul_sum]
          ring
      · simp [hp, H, P]
  have hMap (i : Item) (_hi : i ∈ shortItems u) : i.2.gcd n ∈ n.divisors :=
    Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_right .., by omega⟩
  rw [hStart, ← sum_fiberwise_of_maps_to hMap Y]
  refine sum_congr rfl fun g _ => ?_
  calc
    _ = ∑ i ∈ shortGroup u g, ∑ w ∈ W, A g w * ∑ j ∈ J w, H i w j := by
      refine sum_congr rfl fun i hi => ?_
      have hEq : i.2.gcd n = g := (mem_filter.mp hi).2
      simp only [Y, hEq]
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl fun w _ => ?_
      rw [← mul_sum, sum_comm]
      rfl

end Low
end GoldbachB13Mid
end

#print axioms GoldbachB13Mid.Low.short_reindex
