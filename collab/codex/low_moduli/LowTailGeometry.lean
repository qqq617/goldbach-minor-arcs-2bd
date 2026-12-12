import LowCombined

/-!
Arithmetic support of the remaining low-modulus rows.
The coefficient estimates here are local versions of the private lemmas
in Task2BDMidIntegratedReceipt, lines 2492, 4589 and 17236–17271.
-/

noncomputable section
open Finset
open B13BoundedStepProductSavingProof (highFarStripProductCap)
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid

namespace Low

def tailKeep {n : ℕ} (u : Zone n) (i : Item) (a c : ℕ) : Prop :=
  longPrimeShiftLargeProduct n i a c ∧ u.edge < a*c

def tailPrime {n : ℕ} (u : Zone n) : ℂ :=
  longPrimeShiftReciprocalWindowRows n u.items (tailKeep u) 0 (n-1)

def cSet (n : ℕ) : Finset ℕ :=
  (Ioc (floorPow n (2/3 : ℝ)) (floorPow n (15/16 : ℝ))).filter Squarefree

def cGroup (n h : ℕ) : Finset ℕ := (cSet n).filter (fun c => n.gcd c = h)

def tailLabels (n h x : ℕ) (i : Item) : Finset ℕ :=
  x.divisors.filter (fun a => a ∈ leftDivisors n ∧ i.2.gcd n ∣ a ∧
    h * (n / h).gcd a ≤ floorPow n (1/4096 : ℝ))

def cLo {n : ℕ} (u : Zone n) (i : Item) (a : ℕ) : ℕ :=
  max (max (fixedTypeIIProductCutoff n i / a) (u.edge / a))
    ((highFarStripProductCap n / itemStep i) / a)

def cHi (n a x : ℕ) : ℕ :=
  min ((n - floorPow n (1593/1600 : ℝ) - 1) / a) ((n-1)/x)

def cWeight (n c : ℕ) : ℂ := typeIIFixedConvolutionCoefficient n c

open ArithmeticFunction
open scoped ArithmeticFunction.Moebius

theorem left_norm (n a : ℕ) :
    ‖leftDivisorWeight n a‖ ≤ (a.divisors.card : ℝ) := by
  unfold leftDivisorWeight
  refine (norm_sum_le _ _).trans ?_
  calc
    _ ≤ ∑ _c ∈ a.divisors with floorPow n (1 / 16 : ℝ) < _c, (1 : ℝ) :=
      sum_le_sum fun c _ => DyadicMixedB4MoebiusGauss.norm_moebiusComplex_le_one c
    _ = ((a.divisors.filter (fun c => floorPow n (1 / 16 : ℝ) < c)).card : ℝ) := by simp
    _ ≤ _ := by exact_mod_cast Finset.card_filter_le _ _

private theorem mangoldt_norm_le {n x : ℕ} (hx : x ≤ n) :
    ‖(ArithmeticFunction.vonMangoldt x : ℂ)‖ ≤ logBudget n := by
  by_cases h0 : x = 0
  · simp [h0, zero_le_one.trans (one_le_logBudget n)]
  rw [Complex.norm_real, Real.norm_eq_abs,
    abs_of_nonneg ArithmeticFunction.vonMangoldt_nonneg]
  have hpos : (0 : ℝ) < x := by exact_mod_cast Nat.pos_of_ne_zero h0
  have hle : (x : ℝ) ≤ n := by exact_mod_cast hx
  have hlog := Real.log_le_log hpos (show (x : ℝ) ≤ (n : ℝ) + 2 by linarith)
  exact ArithmeticFunction.vonMangoldt_le_log.trans (by unfold logBudget; linarith)

private theorem vaughanTail_apply (U j : ℕ) (f : ArithmeticFunction ℝ) :
    vaughanTail U f j = if U < j then f j else 0 := by
  change f j - (if j ≤ U then f j else 0) = _
  by_cases h : U < j
  · simp [h, not_le_of_gt h]
  · simp [h, le_of_not_gt h]

private theorem vaughanRectangularCoefficient_apply (R S c : ℕ) :
    vaughanRectangularCoefficient R S c =
      ∑ r ∈ c.divisors.filter (fun r => R < r ∧ S < c / r), (μ r : ℝ) * vonMangoldt (c / r) := by
  let m : ArithmeticFunction ℝ := ArithmeticFunction.moebius
  let f := vaughanTail R m
  let g := vaughanTail S vonMangoldt
  change (f * g) c = _
  rw [ArithmeticFunction.mul_apply, Nat.sum_divisorsAntidiagonal (fun r t => f r * g t), sum_filter]
  refine sum_congr rfl fun r _ => ?_
  dsimp only [f, g]
  rw [vaughanTail_apply, vaughanTail_apply]
  by_cases hR : R < r <;> by_cases hS : S < c / r <;> simp [hR, hS, m]

private theorem abs_vaughanRectangularCoefficient_le {n R S c : ℕ} (hc : c ≤ n)
    {T : ℝ} (hDiv : (c.divisors.card : ℝ) ≤ T) :
    |vaughanRectangularCoefficient R S c| ≤ T * logBudget n := by
  let A := c.divisors.filter (fun r => R < r ∧ S < c / r)
  let L := logBudget n
  have hL : 0 ≤ L := zero_le_one.trans (one_le_logBudget n)
  have hCard : (A.card : ℝ) ≤ (c.divisors.card : ℝ) := by
    exact_mod_cast card_le_card (filter_subset _ _)
  rw [vaughanRectangularCoefficient_apply]
  calc
    _ ≤ ∑ r ∈ A, |(μ r : ℝ) * vonMangoldt (c / r)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _r ∈ A, L := by
      refine sum_le_sum fun r _ => ?_
      have hμ : |(μ r : ℝ)| ≤ 1 := by
        simpa only [DyadicMixedB4MoebiusGauss.moebiusComplex, ← Complex.ofReal_intCast,
          Complex.norm_real, Real.norm_eq_abs] using DyadicMixedB4MoebiusGauss.norm_moebiusComplex_le_one r
      have hΛ : |vonMangoldt (c / r)| ≤ L := by
        simpa only [Complex.norm_real, Real.norm_eq_abs] using
          mangoldt_norm_le ((Nat.div_le_self _ _).trans hc)
      rw [abs_mul, ← one_mul L]
      exact mul_le_mul hμ hΛ (abs_nonneg _) zero_le_one
    _ = (A.card : ℝ) * L := by simp
    _ ≤ _ := mul_le_mul_of_nonneg_right (hCard.trans hDiv) hL

theorem norm_cWeight {n c : ℕ} (hc : c ≤ n) {T : ℝ} (hDiv : (c.divisors.card : ℝ) ≤ T) :
    ‖cWeight n c‖ ≤ T * logBudget n := by
  rw [cWeight, Complex.norm_real, Real.norm_eq_abs]
  exact abs_vaughanRectangularCoefficient_le hc hDiv

theorem c_geometry {n a c : ℕ} (hn : 1 ≤ n) (ha : a ∈ leftDivisors n)
    (hl : floorPow n (11/12 : ℝ) < a*c) (hu : a*c ≤ n) (hs : Squarefree c) :
    c ∈ cSet n := by
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hnP := zero_lt_one.trans_le hnR
  have hA : (a : ℝ) ≤ (n : ℝ)^(1/4 : ℝ) := low_le_pow (mem_Ioc.mp ha).2
  have ha' : (n : ℝ)^(1/16 : ℝ) < (a : ℝ) := low_pow_lt (mem_Ioc.mp ha).1
  refine mem_filter.mpr ⟨mem_Ioc.mpr ⟨?_, ?_⟩, hs⟩
  · by_contra! hc
    have hl' : (n : ℝ)^(11/12 : ℝ) < (↑(a*c : ℕ) : ℝ) := low_pow_lt hl
    rw [Nat.cast_mul] at hl'
    have h := mul_le_mul hA (low_le_pow hc) (Nat.cast_nonneg _) (by positivity)
    rw [← Real.rpow_add hnP] at h
    exact hl'.not_ge (h.trans (Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)))
  · by_contra! hc
    have h := mul_lt_mul'' ha' (low_pow_lt hc) (by positivity) (by positivity)
    rw [← Real.rpow_add hnP, show (1/16 : ℝ)+15/16 = 1 by norm_num, Real.rpow_one] at h
    exact h.not_ge (by exact_mod_cast hu)

theorem c_range {n c : ℕ} (hn : 1 ≤ n) (hc : c ∈ cSet n) :
    c ∈ Icc 1 n ∧ (n-1)/c ≤ floorPow n (111/256 : ℝ) := by
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hnP := zero_lt_one.trans_le hnR
  have hC := mem_Ioc.mp (mem_filter.mp hc).1
  have hc0 : 0 < c := (Nat.zero_le _).trans_lt hC.1
  refine ⟨mem_Icc.mpr ⟨hc0, hC.2.trans
    (Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num)))⟩, ?_⟩
  by_contra! h
  have hm := mul_lt_mul'' (low_pow_lt h) (low_pow_lt hC.1) (by positivity) (by positivity)
  rw [← Real.rpow_add hnP] at hm
  have hGe : (n : ℝ) ≤ (n : ℝ)^(111/256 + 2/3 : ℝ) := by
    simpa only [Real.rpow_one] using Real.rpow_le_rpow_of_exponent_le hnR
      (by norm_num : (1:ℝ) ≤ 111/256 + 2/3)
  exact (hGe.trans_lt hm).not_ge (by exact_mod_cast
    (Nat.div_mul_le_self (n-1) c).trans (Nat.sub_le ..))

theorem c_sieve_range {n : ℕ} (hn : 1 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ)) :
    (floorPow n (15/16 : ℝ) : ℝ) ≤ (longPrimeShiftRemoteModulusCap n : ℝ)^2 := by
  let V := longPrimeShiftRemoteModulusCap n
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hnP := zero_lt_one.trans_le hnR
  have hV0 : 0 < V := Nat.le_floor (Real.one_le_rpow hnR (by norm_num))
  have hV1 : (1 : ℝ) ≤ V := by exact_mod_cast hV0
  have hV : (n : ℝ)^(511/1024 : ℝ) ≤ 2 * V := by
    have hF : (n : ℝ)^(511/1024 : ℝ) < (V : ℝ) + 1 := Nat.lt_floor_add_one _
    linarith
  have h₁ : (n : ℝ)^(15/32 : ℝ) ≤ V := by
    apply (mul_le_mul_iff_right₀ (by norm_num : (0:ℝ)<2)).mp
    refine (mul_le_mul_of_nonneg_right hScale (by positivity : 0 ≤ (n : ℝ)^(15/32 : ℝ))).trans ?_
    rw [← Real.rpow_add hnP]
    exact (Real.rpow_le_rpow_of_exponent_le hnR (by norm_num)).trans hV
  refine le_trans ?_ (pow_le_pow_left₀ (by positivity) h₁ 2)
  rw [pow_two, ← Real.rpow_add hnP, show (15/32 : ℝ)+15/32 = 15/16 by norm_num]
  exact Nat.floor_le (by positivity)

theorem cLo_lt_iff {a c n : ℕ} (u : Zone n) {i : Item} (ha : 0 < a) (hi : 0 < itemStep i) :
    cLo u i a < c ↔ fixedTypeIIProductCutoff n i / a < c ∧
      u.edge < a*c ∧ longPrimeShiftLargeProduct n i a c := by
  unfold cLo longPrimeShiftLargeProduct
  simp only [max_lt_iff, Nat.div_lt_iff_lt_mul ha, Nat.div_lt_iff_lt_mul hi, Nat.mul_comm c a]
  tauto

theorem tail_labels_card {n h x : ℕ} (i : Item) :
    (tailLabels n h x i).card ≤ x.divisors.card := card_filter_le _ _

end Low
end GoldbachB13Mid
end
#print axioms GoldbachB13Mid.Low.c_geometry
#print axioms GoldbachB13Mid.Low.c_sieve_range
