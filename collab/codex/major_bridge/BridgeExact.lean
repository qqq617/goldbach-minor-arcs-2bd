import BridgeBase
import A19ExactSplit

/-! Full-period identification, retaining both frozen tasks verbatim in the base modules. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition

noncomputable section
namespace GoldbachCollab.MajorBridge

def pref (n m : ℕ) : ℝ := ∑ d ∈ Icc 1 (U n) with d ∣ m, muReal d

def H (n : ℕ) : ℂ := ∑ b ∈ middlePrimes n,
  (ArithmeticFunction.vonMangoldt b : ℂ) * (b : ℂ)⁻¹

def centre (n : ℕ) : ℂ :=
  ∑ m ∈ trim n, (∑ a ∈ left n m, original n m a) * muPrefix n (n - m)

def F (n : ℕ) := shiftedPolynomial n (maskedCoefficient n (leftWeight n))
def R (n : ℕ) := windowWave n (pref n)
def Bwave (n : ℕ) := windowWave n (receiptRightWeight n)
def majInt (n : ℕ) : ℂ :=
  ∫ t in (0 : ℝ)..1, (wideArcs n).indicator (fun x => F n x * Bwave n x) t

theorem coeff_cast (n m : ℕ) : (pref n m : ℂ) = muPrefix n m := by
  simp [pref, muReal, muPrefix]

theorem left_cast {n m : ℕ} (hn : 1 < n) (hm : m ∈ trim n) :
    (leftWeight n m : ℂ) = -(∑ a ∈ left n m, original n m a) := by
  have hmN : m ≤ n := (mem_Ioo.mp hm).2.le.trans (Nat.sub_le ..)
  have hU : 1 ≤ U n := (cutoffs hn.le).1
  unfold leftWeight
  rw [Complex.ofReal_sum, ← sum_neg_distrib]
  have hc : (m.divisors.filter (fun a => floorPow n (1 / 16) < a ∧ a ≤ floorPow n (1 / 4) ∧
      max (floorPow n (1 / 16)) 0 < m / a ∧ m / a ≤ n)) = left n m := by
    ext a
    have h := (Nat.div_le_self m a).trans hmN
    simp [left, U, X, powerFloor, floorPow, h]
  rw [hc]
  refine sum_congr rfl fun a ha => ?_
  have ha1 : 1 < a := hU.trans_lt (mem_filter.mp ha).2.1
  have he : (a.divisors.filter (· ≤ floorPow n (1 / 16))) =
      (Icc 1 (U n)).filter (· ∣ a) := by
    ext d
    simp only [mem_filter, Nat.mem_divisors, mem_Icc]
    change (d ∣ a ∧ a ≠ 0) ∧ d ≤ U n ↔ (1 ≤ d ∧ d ≤ U n) ∧ d ∣ a
    exact ⟨fun h => ⟨⟨Nat.pos_of_dvd_of_pos h.1.1 (by omega),h.2⟩,h.1.1⟩,
      fun h => ⟨⟨h.2,by omega⟩,h.1.2⟩⟩
  rw [largeDivisorSum_eq_neg_small _ ha1, he, Complex.ofReal_mul, Complex.ofReal_neg]
  unfold original
  rw [← coeff_cast, pref, neg_mul]

theorem right_cast {n m : ℕ} (hn : 1 < n) (hm : m ∈ trim n) :
    (receiptRightWeight n (n-m) : ℂ) = -right n m := by
  have hm' : n-m ∈ trim n := by
    simp only [trim, mem_Ioo] at hm ⊢
    omega
  rw [receiptRightWeight_eq, middleRightWeight_eq_progressions hn hm', Complex.ofReal_sum]
  unfold right
  rw [← sum_neg_distrib]
  refine sum_congr (show middlePrimes n = primes n from rfl) fun b _ => ?_
  rw [Complex.ofReal_mul, Complex.ofReal_neg, neg_mul]
  by_cases hb : b ∣ n - m
  · rw [ite_eq_left hb, ← coeff_cast, pref, Finset.sum_filter]
    simp_rw [Nat.dvd_div_iff_mul_dvd hb]
    rfl
  · rw [ite_eq_right hb, Finset.sum_eq_zero (fun d _ => ite_eq_right (fun h =>
        hb ((dvd_mul_right b d).trans h)))]
    simp

theorem phase_shift (n : ℕ) (t : ℝ) :
    F n t = windowWave n (leftWeight n) t * GoldbachB13Mid.phase (-(n : ℝ) * t) := by
  rw [F, shiftedPolynomial_eq, plainPolynomial_masked_eq]
  rfl

theorem continuous_window (n : ℕ) (w : ℕ → ℝ) : Continuous (windowWave n w) := by
  unfold windowWave GoldbachB13Mid.phase
  fun_prop

theorem continuous_F (n : ℕ) : Continuous (F n) := shiftedPolynomial_continuous ..

theorem wide_meas (n : ℕ) : MeasurableSet (wideArcs n) :=
  wide_measurable n (cutoffB n) (cutoffH n)

theorem full_period (n : ℕ) (w : ℕ → ℝ) :
    (∫ t in (0 : ℝ)..1, F n t * windowWave n w t) =
      ∑ m ∈ trim n, (leftWeight n m : ℂ) * (w (n-m) : ℂ) := by
  let f (m k : ℕ) (t : ℝ) :=
    ((leftWeight n m : ℂ) * (w k : ℂ)) * mode ((m : ℤ) + k - n) t
  have hi (m k : ℕ) : IntervalIntegrable (f m k) volume 0 1 := by
    apply Continuous.intervalIntegrable
    unfold f mode
    fun_prop
  have he (t : ℝ) : F n t * windowWave n w t =
      ∑ m ∈ trim n, ∑ k ∈ trim n, f m k t := by
    rw [phase_shift, windowWave, windowWave, Finset.sum_mul, Finset.sum_mul]
    refine sum_congr rfl fun m _ => ?_
    rw [Finset.mul_sum]
    refine sum_congr rfl fun k _ => ?_
    unfold f
    rw [mode_eq_B13_phase]
    change ((leftWeight n m : ℂ) * DyadicMixedB4Geometric.phase ((m : ℝ) * t) *
      DyadicMixedB4Geometric.phase (-(n : ℝ) * t)) *
      ((w k : ℂ) * DyadicMixedB4Geometric.phase ((k : ℝ) * t)) = _
    rw [show (((m : ℤ) + k - n : ℤ) : ℝ) * t =
       (m : ℝ)*t + (-(n : ℝ)*t) + (k : ℝ)*t by push_cast; ring,
       phase_add, phase_add]
    ring
  simp_rw [he]
  have hj (m : ℕ) : IntervalIntegrable (fun t => ∑ k ∈ trim n, f m k t) volume 0 1 := by
    apply Continuous.intervalIntegrable
    unfold f mode
    fun_prop
  rw [intervalIntegral.integral_finsetSum (s := trim n) (f := fun m t => ∑ k ∈ trim n, f m k t)
    (fun m _ => hj m)]
  refine sum_congr rfl fun m hm => ?_
  rw [intervalIntegral.integral_finsetSum (f := f m) (s := trim n) (fun k _ => hi m k)]
  have hm' : n-m ∈ trim n := by
    simp only [trim, mem_Ioo] at hm ⊢
    omega
  have hmn : m ≤ n := (mem_Ioo.mp hm).2.le.trans (Nat.sub_le ..)
  rw [Finset.sum_eq_single_of_mem (n-m) hm']
  · unfold f
    rw [intervalIntegral.integral_const_mul, mode_integral, ite_eq_left (by omega), mul_one]
  · intro k _ hk
    unfold f
    rw [intervalIntegral.integral_const_mul, mode_integral, ite_eq_right (by omega), mul_zero]

theorem full_eq_a19f {n : ℕ} (hn : 1 < n) :
    (∫ t in (0 : ℝ)..1, F n t * Bwave n t) = aggregate original n := by
  rw [Bwave, full_period]
  refine sum_congr rfl fun m hm => ?_
  rw [left_cast hn hm, right_cast hn hm, neg_mul_neg]

theorem full_short {n : ℕ} (hn : 1 < n) :
    (∫ t in (0 : ℝ)..1, F n t * R n t) = -centre n := by
  rw [R, full_period, centre, ← sum_neg_distrib]
  refine sum_congr rfl fun m hm => ?_
  rw [left_cast hn hm, coeff_cast, neg_mul]

theorem exact_arc_split {n : ℕ} (hn : 1 < n) :
    originalIntegral n + majInt n = aggregate original n := by
  let f (t : ℝ) := F n t * Bwave n t
  have hc : Continuous f := (continuous_F n).mul (continuous_window n _)
  have he : originalIntegral n =
      ∫ t in (0 : ℝ)..1, (wideArcs n)ᶜ.indicator f t := by
    have : f = fun x => windowWave n (leftWeight n) x *
        windowWave n (receiptRightWeight n) x * GoldbachB13Mid.phase (-(n : ℝ) * x) := by
      funext x
      unfold f Bwave
      rw [phase_shift]
      ring
    rw [this]
    rfl
  rw [he, majInt, ← intervalIntegral.integral_add
    (indicator_intervalIntegrable hc (wide_meas n).compl)
    (indicator_intervalIntegrable hc (wide_meas n))]
  convert full_eq_a19f hn using 1
  apply intervalIntegral.integral_congr
  intro t _
  simp only [f]
  by_cases ht : t ∈ wideArcs n <;> simp [ht]

#print axioms exact_arc_split
#print axioms full_short

end GoldbachCollab.MajorBridge
end
