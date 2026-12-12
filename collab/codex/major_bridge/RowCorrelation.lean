import RowExact
import RowEnergy

/-! Additive control of all right prime rows, without cancellation between them. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge


def rowIntegrand (n b : ℕ) (t : ℝ) :=
  (wideArcs n).indicator (fun x => F n x * rowWave n b x) t +
    ((ArithmeticFunction.vonMangoldt b : ℂ) * (b:ℂ)⁻¹) * (F n t * R n t)

theorem rowIntegrand_int (n b : ℕ) : IntervalIntegrable (rowIntegrand n b) volume 0 1 :=
  (indicator_intervalIntegrable (row_cont n b) (wide_meas n)).add
    ((((continuous_F n).mul (continuous_window n _)).intervalIntegrable 0 1).const_mul _)

theorem rowIntegrand_eq {n : ℕ} (hn : 1 < n) (b : ℕ) :
    (∫ t in (0:ℝ)..1, rowIntegrand n b t) = rowTotal n b - rowMinor n b - rowCentre n b := by
  have hr : Continuous (R n) := continuous_window n _
  have hs : IntervalIntegrable (fun t => F n t * R n t) volume 0 1 :=
    ((continuous_F n).mul hr).intervalIntegrable 0 1
  rw [← row_split_arc hn b,add_sub_cancel_left]
  unfold rowIntegrand rowCentre rowMajor
  rw [intervalIntegral.integral_add (indicator_intervalIntegrable (row_cont n b) (wide_meas n))
      (hs.const_mul ((ArithmeticFunction.vonMangoldt b : ℂ) * (b:ℂ)⁻¹)),
    intervalIntegral.integral_const_mul,full_short hn,mul_neg,sub_eq_add_neg]

theorem rowIntegrand_steps (n : ℕ) {b : ℕ} (hb : 0 < b) (t : ℝ) :
    rowIntegrand n b t =
      F n t * ∑ d ∈ Icc 1 (U n), rightCoefficient b d * rowGap n b d t := by
  have hh :
      (wideArcs n).indicator (fun x => F n x * rowWave n b x) t =
        F n t * ∑ d ∈ Icc 1 (U n), rightCoefficient b d * (wideArcs n).indicator (D n (b*d)) t := by
    by_cases ht : t ∈ wideArcs n
    · simp only [Set.indicator_of_mem ht,rowWave_steps n hb]
    · simp [Set.indicator_of_notMem ht]
  rw [rowIntegrand,hh,R_steps,mul_left_comm _ (F n t),← mul_add,Finset.mul_sum,← sum_add_distrib]
  refine congrArg (F n t * ·) (sum_congr rfl fun d _ => ?_)
  simp only [rowGap,rightCoefficient,Complex.ofReal_mul,Complex.ofReal_neg]
  ring

theorem rowIntegrand_bound {n : ℕ} (hn : 1 < n) (t : ℝ) :
    (∑ b ∈ middlePrimes n, ‖rowIntegrand n b t‖) ≤ cost n t := by
  rw [cost,envelope,rows,Finset.sum_product,Finset.mul_sum]
  refine sum_le_sum fun b hb => ?_
  rw [rowIntegrand_steps n (mem_middlePrimes.mp hb).2.2.1.pos,norm_mul]
  apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
  apply (norm_sum_le ..).trans
  refine sum_le_sum fun d hd => ?_
  rw [norm_mul]
  exact mul_le_mul_of_nonneg_right (coefficient_le hn (p:=(b,d)) (mem_product.mpr ⟨hb,hd⟩))
    (norm_nonneg _)

/-- Power saving after subtracting the individual centres. -/
theorem absolute_centred_rows :
    ∀ᶠ n : ℕ in atTop, (∑ b ∈ middlePrimes n,
      ‖rowTotal n b - rowMinor n b - rowCentre n b‖) ≤ (n:ℝ)^(9/10:ℝ) := by
  filter_upwards [eventually_ge_atTop 2,absolute_cost] with n hn hc
  have hi (b : ℕ) : IntervalIntegrable (fun t => ‖rowIntegrand n b t‖) volume 0 1 :=
    (rowIntegrand_int n b).norm
  have hs : IntervalIntegrable (fun t => ∑ b ∈ middlePrimes n, ‖rowIntegrand n b t‖) volume 0 1 := by
    convert IntervalIntegrable.sum (middlePrimes n) (fun b _ => hi b) using 1
    funext t
    simp only [Finset.sum_apply]
  calc
    _ ≤ ∑ b ∈ middlePrimes n, ∫ t in (0:ℝ)..1, ‖rowIntegrand n b t‖ := by
      refine sum_le_sum fun b _ => ?_
      rw [← rowIntegrand_eq hn b]
      exact intervalIntegral.norm_integral_le_integral_norm zero_le_one
    _ = ∫ t in (0:ℝ)..1, ∑ b ∈ middlePrimes n, ‖rowIntegrand n b t‖ :=
      (intervalIntegral.integral_finsetSum (fun b _ => hi b)).symm
    _ ≤ _ := (intervalIntegral.integral_mono_on zero_le_one hs hc.1
      (fun t _ => rowIntegrand_bound hn t)).trans hc.2

theorem rowCentre_sum (n : ℕ) :
    (∑ b ∈ middlePrimes n, ‖rowCentre n b‖) = ‖H n * centre n‖ := by
  let W (b : ℕ) := (ArithmeticFunction.vonMangoldt b) * (b:ℝ)⁻¹
  have hw (b : ℕ) : 0 ≤ W b :=
    mul_nonneg ArithmeticFunction.vonMangoldt_nonneg (by positivity)
  have he (b : ℕ) : (ArithmeticFunction.vonMangoldt b : ℂ) * (b:ℂ)⁻¹ = (W b : ℂ) := by
    simp only [W,Complex.ofReal_mul,Complex.ofReal_inv,Complex.ofReal_natCast]
  have hp : 0 ≤ ∑ b ∈ middlePrimes n, W b := sum_nonneg fun b _ => hw b
  unfold rowCentre H
  simp_rw [he,norm_mul,← Complex.ofReal_sum,Complex.norm_of_nonneg hp]
  rw [Finset.sum_mul]
  exact sum_congr rfl fun b _ => by rw [Complex.norm_of_nonneg (hw b)]

#print axioms absolute_centred_rows
#print axioms rowCentre_sum

end GoldbachCollab.MajorBridge
end
