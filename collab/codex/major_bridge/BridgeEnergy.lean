import BridgeMass

/-! The right-hand error, before pairing with a left sequence. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

open DyadicMixedB4OffWaveMoment

def E (n : ℕ) (t : ℝ) := (wideArcs n).indicator (Bwave n) t + H n * R n t

def block (n : ℕ) := 56 * (height n : ℝ) * logBudget n ^ 2

def energyBound (n : ℕ) :=
  4 * (cutoffB n : ℝ) * cutoffH n / (n:ℝ) * block n ^ 2 +
    logBudget n ^ 4 * (128 * ((U n : ℝ)^2 * logBudget n ^ 2 +
      (rad n)⁻¹ * (1 + Real.log (U n : ℝ)) ^ 3))

theorem E_meas (n : ℕ) : Measurable (E n) :=
  ((continuous_window n _).measurable.indicator (wide_meas n)).add
    (measurable_const.mul (continuous_window n _).measurable)

theorem E_correlation {n : ℕ} (hn : 1 < n) :
    (∫ t in (0:ℝ)..1, F n t * E n t) = majInt n - H n * centre n := by
  have hb : Continuous (Bwave n) := continuous_window n _
  have hr : Continuous (R n) := continuous_window n _
  have hm : IntervalIntegrable ((wideArcs n).indicator (fun x => F n x * Bwave n x)) volume 0 1 :=
    indicator_intervalIntegrable ((continuous_F n).mul hb) (wide_meas n)
  have hs : IntervalIntegrable (fun t => F n t * R n t) volume 0 1 :=
    ((continuous_F n).mul hr).intervalIntegrable 0 1
  have he (t : ℝ) : F n t * E n t =
      (wideArcs n).indicator (fun x => F n x * Bwave n x) t + H n * (F n t * R n t) := by
    unfold E
    by_cases ht : t ∈ wideArcs n
    · simp only [Set.indicator_of_mem ht]
      ring
    · simp only [Set.indicator_of_notMem ht]
      ring
  simp_rw [he]
  rw [intervalIntegral.integral_add hm (hs.const_mul (H n)),
    intervalIntegral.integral_const_mul, full_short hn, mul_neg, ← sub_eq_add_neg]
  rfl

theorem majorant_energy {n : ℕ} (hn : 1 < n)
    {f j : ℝ → ℝ} (hf : Measurable f) (hf0 : ∀ t, 0 ≤ f t)
    (hmajor : ∀ t ∈ Set.Icc (0:ℝ) 1, t ∈ wideArcs n → f t ≤ block n)
    (hjint : IntervalIntegrable j volume 0 1) (hpos : ∀ t, 0 ≤ j t)
    (hoff : ∀ t ∉ wideArcs n, f t^2 ≤ j t)
    (hj : (∫ t in (0:ℝ)..1, j t) ≤
       logBudget n ^ 4 * (128 * ((U n : ℝ)^2 * logBudget n ^ 2 +
         (rad n)⁻¹ * (1 + Real.log (U n : ℝ)) ^ 3))) :
    IntervalIntegrable (fun t => f t^2) volume 0 1 ∧
    (∫ t in (0:ℝ)..1, f t^2) ≤ energyBound n := by
  let w := (wideArcs n).indicator (fun _ => (block n)^2)
  have hwint : IntervalIntegrable w volume 0 1 := by
    rw [intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one]
    exact (integrableOn_const (by rw [Real.volume_Ioc]; exact ENNReal.ofReal_ne_top)).indicator (wide_meas n)
  have hboth : IntervalIntegrable (fun t => w t + j t) volume 0 1 := hwint.add hjint
  have hh (t : ℝ) (ht : t ∈ Set.Icc (0:ℝ) 1) : f t^2 ≤ w t + j t := by
    unfold w
    by_cases hm : t ∈ wideArcs n
    · rw [Set.indicator_of_mem hm]
      exact (pow_le_pow_left₀ (hf0 t) (hmajor t ht hm) 2).trans (le_add_of_nonneg_right (hpos t))
    · rw [Set.indicator_of_notMem hm,zero_add]
      exact hoff t hm
  have he : IntervalIntegrable (fun t => f t^2) volume 0 1 := by
    apply hboth.mono_fun' (hf.pow_const (2:ℕ)).aestronglyMeasurable
    rw [Set.uIoc_of_le zero_le_one]
    filter_upwards [ae_restrict_mem measurableSet_Ioc] with t ht
    rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)]
    exact hh t (Set.Ioc_subset_Icc_self ht)
  refine ⟨he,(intervalIntegral.integral_mono_on zero_le_one he hboth hh).trans ?_⟩
  rw [intervalIntegral.integral_add hwint hjint]
  unfold energyBound
  refine add_le_add ?_ hj
  unfold w
  rw [intervalIntegral.integral_of_le zero_le_one,setIntegral_indicator (wide_meas n),
    setIntegral_const,smul_eq_mul]
  exact mul_le_mul_of_nonneg_right (arc_length n hn) (sq_nonneg _)

theorem E_energy {n : ℕ} (hn : 1 < n)
    (hw : 2 * height n * cutoffH n ≤ n) (hc : (U n : ℝ) * n * rad n ≤ cutoffH n) :
    IntervalIntegrable (fun t => ‖E n t‖^2) volume 0 1 ∧
    (∫ t in (0:ℝ)..1, ‖E n t‖^2) ≤ energyBound n := by
  refine majorant_energy hn (E_meas n).norm (fun _ => norm_nonneg _) ?_
    ((short_integrable n).const_mul (‖H n‖^2)) (fun _ => by positivity) ?_ ?_
  · intro t ht hm
    unfold E
    rw [Set.indicator_of_mem hm]
    exact major_point hn hw ht hm
  · intro t hm
    unfold E
    rw [Set.indicator_of_notMem hm,zero_add,shortOff_eq hn hc hm,norm_mul,mul_pow]
  · rw [intervalIntegral.integral_const_mul]
    have hH : ‖H n‖^2 ≤ logBudget n ^ 4 := by
      simpa only [← pow_mul] using pow_le_pow_left₀ (norm_nonneg _) (H_bound hn) 2
    exact mul_le_mul hH (short_mass hn)
      (intervalIntegral.integral_nonneg zero_le_one (fun _ _ => sq_nonneg _)) (by positivity)

#print axioms E_correlation
#print axioms E_energy
end GoldbachCollab.MajorBridge
end
