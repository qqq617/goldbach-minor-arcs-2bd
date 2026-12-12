import BridgePoint

/-! Exact decomposition on the right into the original prime rows. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge


def rowWeight (n b m : ℕ) : ℝ := -(ArithmeticFunction.vonMangoldt b) *
  (∑ d ∈ Icc 1 (U n), if b*d ∣ m then muReal d else 0)

def rowWave (n b : ℕ) := windowWave n (rowWeight n b)

def rowMinor (n b : ℕ) : ℂ :=
  ∫ t in (0:ℝ)..1, (wideArcs n)ᶜ.indicator (fun x => F n x * rowWave n b x) t

def rowMajor (n b : ℕ) : ℂ :=
  ∫ t in (0:ℝ)..1, (wideArcs n).indicator (fun x => F n x * rowWave n b x) t

def rowTotal (n b : ℕ) : ℂ :=
  ∑ m ∈ trim n, (∑ a ∈ left n m, original n m a) *
    (if b ∣ n-m then (ArithmeticFunction.vonMangoldt b : ℂ) * muPrefix n ((n-m)/b) else 0)

def rowCentre (n b : ℕ) : ℂ :=
  (ArithmeticFunction.vonMangoldt b : ℂ) * (b:ℂ)⁻¹ * centre n

theorem rowWave_steps (n : ℕ) {b : ℕ} (hb : 0 < b) (t : ℝ) :
    rowWave n b t = ∑ d ∈ Icc 1 (U n), rightCoefficient b d * D n (b*d) t := by
  unfold rowWave windowWave rowWeight
  simp only [Complex.ofReal_mul,Complex.ofReal_sum,Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine sum_congr rfl fun d hd => ?_
  rw [D_eq (Nat.mul_pos hb (mem_Icc.mp hd).1), windowProgression, Finset.mul_sum, Finset.sum_filter]
  refine sum_congr rfl fun m _ => ?_
  by_cases hv : b*d ∣ m <;> simp [hv,rightCoefficient]

theorem rowWave_sum {n : ℕ} (hn : 1 < n) (t : ℝ) :
    (∑ b ∈ middlePrimes n, rowWave n b t) = Bwave n t := by
  rw [Bwave,receiptRightWeight_eq,windowWave_middle_eq hn,progressionWave]
  refine sum_congr rfl fun b hb => ?_
  have hp := (mem_middlePrimes.mp hb).2.2.1.pos
  rw [rowWave_steps n hp]
  refine sum_congr (show Icc 1 (U n) = Icc 1 (floorPow n (1/16)) from rfl) fun d hd => ?_
  rw [D_eq (Nat.mul_pos hp (mem_Icc.mp hd).1)]

theorem row_full {n : ℕ} (hn : 1 < n) (b : ℕ) :
    (∫ t in (0:ℝ)..1, F n t * rowWave n b t) = rowTotal n b := by
  rw [rowWave,full_period,rowTotal]
  refine sum_congr rfl fun m hm => ?_
  rw [left_cast hn hm,rowWeight,Complex.ofReal_mul,Complex.ofReal_neg,
    neg_mul (ArithmeticFunction.vonMangoldt b : ℂ),neg_mul_neg]
  by_cases hb : b ∣ n-m
  · rw [ite_eq_left hb,← coeff_cast,pref,Finset.sum_filter]
    simp_rw [Nat.dvd_div_iff_mul_dvd hb]
  · rw [ite_eq_right hb,Finset.sum_eq_zero (fun d _ => ite_eq_right (fun h =>
        hb ((dvd_mul_right b d).trans h)))]
    simp

theorem row_cont (n b : ℕ) : Continuous (fun t => F n t * rowWave n b t) :=
  (continuous_F n).mul (continuous_window n _)

theorem row_split_arc {n : ℕ} (hn : 1 < n) (b : ℕ) :
    rowMinor n b + rowMajor n b = rowTotal n b := by
  rw [rowMinor,rowMajor,← intervalIntegral.integral_add
    (indicator_intervalIntegrable (row_cont n b) (wide_meas n).compl)
    (indicator_intervalIntegrable (row_cont n b) (wide_meas n)),← row_full hn b]
  apply intervalIntegral.integral_congr
  intro t _
  by_cases ht : t ∈ wideArcs n <;> simp [ht]

theorem rowMinor_sum {n : ℕ} (hn : 1 < n) :
    (∑ b ∈ middlePrimes n, rowMinor n b) = originalIntegral n := by
  unfold rowMinor originalIntegral
  rw [← intervalIntegral.integral_finsetSum (f:=fun b =>
    (wideArcs n)ᶜ.indicator (fun t => F n t * rowWave n b t))
    (fun b _ => indicator_intervalIntegrable (row_cont n b) (wide_meas n).compl)]
  apply intervalIntegral.integral_congr
  intro t _
  by_cases ht : t ∈ (wideArcs n)ᶜ
  · simp only [Set.indicator_of_mem ht,← Finset.mul_sum,rowWave_sum hn,phase_shift,Bwave]
    ring
  · simp [Set.indicator_of_notMem ht]

theorem rowTotal_sum (n : ℕ) : (∑ b ∈ middlePrimes n, rowTotal n b) = aggregate original n := by
  unfold rowTotal
  rw [Finset.sum_comm]
  refine sum_congr (show trim n = Ioo (edge n) (n-edge n) from rfl) fun m _ => ?_
  rw [← Finset.mul_sum]
  rfl

#print axioms row_split_arc
#print axioms rowMinor_sum
#print axioms rowTotal_sum

end GoldbachCollab.MajorBridge
end
