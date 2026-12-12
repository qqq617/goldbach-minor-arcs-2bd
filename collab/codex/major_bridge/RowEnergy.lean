import RowMass
import BridgeConclude

/-! A bound for the sum of the absolute values of the centred defects. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

open DyadicMixedB4Geometric

def rowGap (n b d : ℕ) (t : ℝ) : ℂ :=
  (wideArcs n).indicator (D n (b*d)) t - (b:ℂ)⁻¹ * D n d t

def envelope (n : ℕ) (t : ℝ) : ℝ :=
  ∑ p ∈ rows n, logBudget n * ‖rowGap n p.1 p.2 t‖

theorem envelope_nonneg (n : ℕ) (t : ℝ) : 0 ≤ envelope n t :=
  sum_nonneg fun _ _ => mul_nonneg (zero_le_one.trans (one_le_logBudget n)) (norm_nonneg _)

theorem envelope_meas (n : ℕ) : Measurable (envelope n) :=
  Finset.measurable_sum _ fun p _ => measurable_const.mul
    ((((D_cont n (p.1*p.2)).measurable.indicator (wide_meas n)).sub
      (measurable_const.mul (D_cont n p.2).measurable)).norm)

theorem envelope_off {n : ℕ} (hn : 1 < n)
    (hc : (U n : ℝ) * n * rad n ≤ cutoffH n) {t : ℝ} (ht : t ∉ wideArcs n) :
    envelope n t ≤ logBudget n ^ 2 * absOff n t := by
  apply le_trans _ (mul_le_mul_of_nonneg_right (prime_recip_le hn) (absOff_nonneg n t))
  rw [envelope,rows,Finset.sum_product,Finset.sum_mul]
  apply le_of_eq
  refine sum_congr rfl fun b _ => ?_
  rw [absOff,Finset.mul_sum]
  refine sum_congr rfl fun d hd => ?_
  have hout : t ∈ (gridNear (rad n) d)ᶜ := fun h => ht (grid_inside hn hd hc h)
  rw [rowGap,Set.indicator_of_notMem ht,zero_sub,norm_neg,norm_mul,norm_inv,Complex.norm_natCast,
    offWave,Set.indicator_of_mem hout,mul_assoc]
  rfl

theorem envelope_energy {n : ℕ} (hn : 1 < n) (hw : 2 * height n * cutoffH n ≤ n) :
    IntervalIntegrable (fun t => envelope n t ^ 2) volume 0 1 ∧
    (∫ t in (0:ℝ)..1, envelope n t ^ 2) ≤ energyBound n := by
  refine majorant_energy hn (envelope_meas n) (envelope_nonneg n) ?_
    ((absOff_integrable n).const_mul (logBudget n ^ 4)) (fun _ => by positivity) ?_ ?_
  · intro t ht hm
    simpa only [envelope,rowGap,Set.indicator_of_mem hm,block]
      using major_abs_point hn hw ht hm
  · intro t ht
    apply (pow_le_pow_left₀ (envelope_nonneg n t) (envelope_off hn (width_lower hn) ht) 2).trans
    rw [mul_pow,← pow_mul]
  · rw [intervalIntegral.integral_const_mul]
    exact mul_le_mul_of_nonneg_left (absOff_mass hn) (by positivity)

theorem absolute_energy :
    ∀ᶠ n : ℕ in atTop, (∫ t in (0:ℝ)..1, envelope n t ^ 2) ≤
      52000000 * (n:ℝ)^(19/24:ℝ) * logBudget n ^ 7 := by
  filter_upwards [eventually_ge_atTop 2, width_eventually] with n hn hw
  exact (envelope_energy hn hw).2.trans (energy_power hn)

def cost (n : ℕ) (t : ℝ) := ‖F n t‖ * envelope n t

theorem absolute_cost :
    ∀ᶠ n : ℕ in atTop, IntervalIntegrable (cost n) volume 0 1 ∧
      (∫ t in (0:ℝ)..1, cost n t) ≤ (n:ℝ)^(9/10:ℝ) := by
  filter_upwards [eventually_ge_atTop 2, width_eventually,energy_scale] with n hn hw h
  obtain ⟨s,hs,hb⟩ := h
  obtain ⟨hi,he⟩ := envelope_energy hn hw
  have hf := (((continuous_F n).norm.pow 2).intervalIntegrable (μ:=volume) 0 1).const_mul s
  have hg := hi.const_mul s⁻¹
  have hk := (hf.add hg).const_mul (1/2:ℝ)
  have hj : IntervalIntegrable (cost n) volume 0 1 := by
    apply hk.mono_fun' (((continuous_F n).measurable.norm.mul (envelope_meas n)).aestronglyMeasurable)
    filter_upwards with t
    rw [Real.norm_eq_abs,Pi.mul_apply,abs_of_nonneg (mul_nonneg (norm_nonneg _) (envelope_nonneg n t))]
    exact scaled_young hs
  refine ⟨hj,(intervalIntegral.integral_mono_on zero_le_one hj hk (fun _ _ => scaled_young hs)).trans ?_⟩
  rw [intervalIntegral.integral_const_mul,intervalIntegral.integral_add hf hg,
    intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul]
  exact (mul_le_mul_of_nonneg_left (add_le_add le_rfl
    (mul_le_mul_of_nonneg_left he (by positivity))) (by norm_num)).trans hb

#print axioms absolute_energy
#print axioms absolute_cost


end GoldbachCollab.MajorBridge
end
