import BridgeMass

/-! Absolute values are taken separately at every short step, before integration. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

open DyadicMixedB4Geometric DyadicMixedB4OffWaveMoment

def absOff (n : ℕ) (t : ℝ) :=
  ∑ d ∈ Icc 1 (U n), ‖offWave (rad n) d (lo n/d) (hi n/d) t‖

theorem absOff_nonneg (n : ℕ) (t : ℝ) : 0 ≤ absOff n t :=
  sum_nonneg fun _ _ => norm_nonneg _

theorem absOff_integrable (n : ℕ) :
    IntervalIntegrable (fun t => absOff n t ^ 2) volume 0 1 := by
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one]
  have hm : Measurable (absOff n) :=
    Finset.measurable_sum _ fun d _ => (offWave_measurable _ _ _ _).norm
  apply Integrable.of_bound (hm.pow_const (2:ℕ)).aestronglyMeasurable
    ((∑ d ∈ Icc 1 (U n), ((hi n/d : ℕ):ℝ)) ^ 2)
  filter_upwards with t
  rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)]
  exact pow_le_pow_left₀ (absOff_nonneg n t)
    (sum_le_sum fun d _ => norm_offWave_le _ d _ _ t) 2

/-- Keep the pairwise majorization from B13 before any use of the triangle inequality. -/
theorem absOff_mass {n : ℕ} (hn : 1 < n) :
    (∫ t in (0:ℝ)..1, absOff n t ^ 2) ≤
      128 * (((U n : ℝ)^2 * (logBudget n)^2) + (rad n)⁻¹ * (1 + Real.log (U n : ℝ))^3) := by
  have hn0 : 0 < n := by omega
  obtain ⟨h1,h2,h3,h4⟩ := smallU hn
  have hU := h2.trans (h3.trans h4)
  have hr : 0 < rad n := by unfold rad; positivity
  let S := Icc 1 (U n)
  let P (d e : ℕ) := (gridNear (rad n) (d.gcd e))ᶜ.indicator
    (fun t => ‖D n d t * D n e t‖)
  have hp (d e : ℕ) : IntervalIntegrable (P d e) volume 0 1 := by
    rw [intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one]
    exact ((((D_cont n d).mul (D_cont n e)).norm.continuousOn.integrableOn_Icc).mono_set
      Set.Ioc_subset_Icc_self).indicator (gridNear_measurable _ _).compl
  have hd (d : ℕ) : IntervalIntegrable (fun t => ∑ e ∈ S, P d e t) volume 0 1 := by
    convert IntervalIntegrable.sum S (fun e _ => hp d e) using 1
    funext t
    simp only [Finset.sum_apply]
  have ht : IntervalIntegrable (fun t => ∑ d ∈ S, ∑ e ∈ S, P d e t) volume 0 1 := by
    convert IntervalIntegrable.sum S (fun d _ => hd d) using 1
    funext t
    simp only [Finset.sum_apply]
  have hi' (d : ℕ) : hi n / d ≤ n / d := Nat.div_le_div_right (by unfold hi; omega)
  calc
    _ ≤ ∫ t in (0:ℝ)..1, ∑ d ∈ S, ∑ e ∈ S, P d e t := by
      apply intervalIntegral.integral_mono_on zero_le_one (absOff_integrable n) ht
      intro t _
      rw [absOff, sq, sum_mul_sum]
      refine sum_le_sum fun d hd => sum_le_sum fun e he => ?_
      rw [← norm_mul]
      exact norm_offWave_mul_le (rad n) (mem_Icc.mp hd).1 (mem_Icc.mp he).1 _ _ _ _ t
    _ = ∑ d ∈ S, ∑ e ∈ S, ∫ t in (0:ℝ)..1, P d e t := by
      rw [intervalIntegral.integral_finsetSum (fun d _ => hd d)]
      exact sum_congr rfl fun d _ => intervalIntegral.integral_finsetSum (fun e _ => hp d e)
    _ ≤ ∑ d ∈ S, ∑ e ∈ S, 128 * (logBudget n ^ 2 +
          (rad n)⁻¹ * ((d.gcd e : ℝ) / ((d:ℝ)*e))) := by
      refine sum_le_sum fun d hd => sum_le_sum fun e he => ?_
      obtain ⟨hd1,hd2⟩ := mem_Icc.mp hd
      obtain ⟨he1,he2⟩ := mem_Icc.mp he
      apply (awayBound n d e _ _ _ _ (rad n) hr hd1 he1 (hd2.trans hU) (he2.trans hU)
        (hi' d) (hi' e)).trans
      exact le_of_eq (by unfold logBudget; ring)
    _ ≤ _ := by
      have hS : S.card = U n := by simp [S]
      simp only [← mul_sum, sum_add_distrib, sum_const, hS, nsmul_eq_mul]
      rw [show (U n:ℝ) * ((U n:ℝ) * logBudget n ^ 2) =
        (U n:ℝ)^2 * logBudget n ^ 2 by ring]
      exact mul_le_mul_of_nonneg_left (add_le_add_right (mul_le_mul_of_nonneg_left
        (DyadicMixedB4GcdHarmonic.gcd_reciprocal_sum_le (U n) h1) (by positivity)) _) (by norm_num)

#print axioms absOff_mass

end GoldbachCollab.MajorBridge
end
