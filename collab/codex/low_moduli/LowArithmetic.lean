import LowRamanujan

/-! The outstanding hypothesis is a real sum with only divisibility and
size restrictions. This file no longer uses a choice of residue in that sum. -/

noncomputable section
open Finset ArithmeticFunction B13BoundedStepProductSavingProof
open scoped Classical ArithmeticFunction.Moebius
namespace GoldbachB13Mid
namespace Low

def realLeft (n a : ℕ) : ℝ :=
  ∑ d ∈ a.divisors with floorPow n (1/16 : ℝ) < d, (μ d : ℝ)

def realItem (i : Item) : ℝ := -(μ i.2 : ℝ) * vonMangoldt i.1

def realRemote (n g w : ℕ) : ℝ :=
  if w ≤ n - floorPow n (1593/1600 : ℝ) - 1 ∧ n.gcd w ≤ floorPow n (1/4096 : ℝ) then
    ∑ a ∈ w.divisors with a ∈ leftDivisors n ∧ g ∣ a ∧ Squarefree (w/a),
      realLeft n a * typeIIFixedConvolutionCoefficient n (w/a)
  else 0

def realLabel {n : ℕ} (u : Zone n) (h x : ℕ) (i : Item) (c : ℕ) : ℝ :=
  ∑ a ∈ tailLabels n h x i, if cLo u i a < c ∧ c ≤ cHi n a x then
    realItem i * realLeft n a else 0

def earlyReal {n : ℕ} (u : Zone n) (g D : ℕ) : ℝ :=
  ∑ w ∈ early u, realRemote n g w *
    ∑ j ∈ Icc 1 ((n-1)/w), ∑ i ∈ shortGroup u g,
      (if gate n i w then realItem i else 0) * arithmeticKernel n D w i j

def middleReal {n : ℕ} (u : Zone n) (g : ℕ) : ℝ :=
  ∑ w ∈ middle u, realRemote n g w *
    ∑ j ∈ Icc 1 ((n-1)/w), ∑ i ∈ shortGroup u g,
      (if highFarStripProductCap n < w * itemStep i then realItem i else 0) *
        arithmeticKernel n u.V j i w

def lateReal {n : ℕ} (u : Zone n) (h : ℕ) : ℝ :=
  ∑ c ∈ cGroup n h, typeIIFixedConvolutionCoefficient n c * ∑ x ∈ Icc 1 ((n-1)/c),
    ∑ i ∈ u.items, realLabel u h x i c * arithmeticKernel n u.V x i c

def arithmeticSum {n : ℕ} (u : Zone n) (D : ℕ) : ℝ :=
  ∑ g ∈ n.divisors, (earlyReal u g D + middleReal u g + lateReal u g)

theorem ofReal_left (n a : ℕ) : (realLeft n a : ℂ) = leftDivisorWeight n a := by
  simp [realLeft, leftDivisorWeight]

theorem ofReal_item (i : Item) : (realItem i : ℂ) = itemCoefficient i := by
  simp [realItem, itemCoefficient]

theorem ofReal_remote (n g w : ℕ) : (realRemote n g w : ℂ) = longPrimeShiftRemoteWeight n g w := by
  unfold realRemote longPrimeShiftRemoteWeight
  split <;> simp only [Complex.ofReal_sum, Complex.ofReal_mul, ofReal_left, Complex.ofReal_zero]

theorem ofReal_label {n : ℕ} (u : Zone n) (h x : ℕ) (i : Item) (c : ℕ) :
    (realLabel u h x i c : ℂ) = labelSum u h x i c := by
  rw [realLabel, labelSum, Complex.ofReal_sum]
  refine sum_congr rfl fun a _ => ?_
  split <;> simp only [Complex.ofReal_mul, ofReal_item, ofReal_left, Complex.ofReal_zero]

theorem early_real {n : ℕ} (hn : 1 ≤ n) (u : Zone n) (g D : ℕ) :
    earlyPhase u g (highWave n D) = (earlyReal u g D : ℂ) := by
  rw [earlyReal, Complex.ofReal_sum]
  refine sum_congr rfl fun w hw => ?_
  rw [Complex.ofReal_mul, ofReal_remote, Complex.ofReal_sum]
  refine congrArg (_ * ·) (sum_congr rfl fun j hj => ?_)
  have hwj := (Nat.le_div_iff_mul_le (mem_Icc.mp (mem_filter.mp hw).1).1).mp (mem_Icc.mp hj).2
  rw [Nat.mul_comm j w] at hwj
  rw [Complex.ofReal_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [Complex.ofReal_mul, highWave_arithmetic hn (hwj.trans (Nat.sub_le ..)) (short_group_sub u g hi)]
  unfold earlyWeight
  split <;> simp only [ofReal_item, Complex.ofReal_zero]

theorem middle_real {n : ℕ} (hn : 1 ≤ n) (u : Zone n) (g : ℕ) :
    middlePhase u g (highWave n u.V) = (middleReal u g : ℂ) := by
  rw [middleReal, Complex.ofReal_sum]
  refine sum_congr rfl fun w hw => ?_
  rw [Complex.ofReal_mul, ofReal_remote, Complex.ofReal_sum]
  refine congrArg (_ * ·) (sum_congr rfl fun j hj => ?_)
  have hjw := (Nat.le_div_iff_mul_le (mem_Icc.mp (mem_filter.mp hw).1).1).mp (mem_Icc.mp hj).2
  rw [Complex.ofReal_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [Complex.ofReal_mul, highWave_arithmetic hn (hjw.trans (Nat.sub_le ..)) (short_group_sub u g hi)]
  unfold midWeight
  split <;> simp only [ofReal_item, Complex.ofReal_zero]

theorem late_real {n : ℕ} (hn : 1 ≤ n) (u : Zone n) (g : ℕ) :
    latePhase u g (highWave n u.V) = (lateReal u g : ℂ) := by
  rw [lateReal, Complex.ofReal_sum]
  refine sum_congr rfl fun c hc => ?_
  rw [Complex.ofReal_mul, Complex.ofReal_sum]
  refine congrArg (_ * ·) (sum_congr rfl fun x hx => ?_)
  have hc0 := (mem_Icc.mp (c_range hn (mem_filter.mp hc).1).1).1
  have hxc := (Nat.le_div_iff_mul_le hc0).mp (mem_Icc.mp hx).2
  rw [Complex.ofReal_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [Complex.ofReal_mul, ofReal_label, highWave_arithmetic hn (hxc.trans (Nat.sub_le ..)) (u.sub hi)]

theorem spectral_arithmetic {n : ℕ} (hn : 1 ≤ n) (u : Zone n) (D : ℕ) :
    spectralSum u D = (arithmeticSum u D : ℂ) := by
  rw [arithmeticSum, Complex.ofReal_sum]
  refine sum_congr rfl fun g _ => ?_
  rw [spectralGroup, early_real hn, middle_real hn, late_real hn, Complex.ofReal_add, Complex.ofReal_add]

end Low

def arithmeticRows (n : ℕ) : ℝ :=
  if hn : 1 ≤ n then Low.arithmeticSum (Low.highZone hn) (modeCap n) else 0

theorem highFrequencyRows_eq_real (n : ℕ) : highFrequencyRows n = (arithmeticRows n : ℂ) := by
  by_cases hn : 1 ≤ n
  · rw [highFrequencyRows, arithmeticRows, dite_eq_left hn, dite_eq_left hn, Low.spectral_arithmetic hn]
  · simp [highFrequencyRows, arithmeticRows, hn]

theorem wideRemainingRows_small_iff_arithmetic :
    eventually_small_real_part_on_even longPrimeShiftWideRemainingRows ↔
      ∀ e : ℝ, 0 < e → ∃ N : ℕ, ∀ n ≥ N, Even n → |arithmeticRows n| ≤ e * (n : ℝ) := by
  rw [wideRemainingRows_small_iff_highFrequency]
  simp only [eventually_small_real_part_on_even, highFrequencyRows_eq_real, Complex.ofReal_re]

theorem receipt_of_arithmetic_bound (hGRH : Goldbach.GRH)
    (h : ∀ e : ℝ, 0 < e → ∃ N : ℕ, ∀ n ≥ N, Even n → |arithmeticRows n| ≤ e * (n : ℝ)) :
    receiptStatement :=
  receipt_of_wide_remaining_large_prime_shift_bound hGRH
    (wideRemainingRows_small_iff_arithmetic.mpr h)

end GoldbachB13Mid
end

#print axioms GoldbachB13Mid.Low.spectral_arithmetic
#print axioms GoldbachB13Mid.highFrequencyRows_eq_real
#print axioms GoldbachB13Mid.wideRemainingRows_small_iff_arithmetic
#print axioms GoldbachB13Mid.receipt_of_arithmetic_bound
