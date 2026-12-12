import BridgePoint

/-! Mass of the original closed arcs and a majorant for the short polynomial off them. -/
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

def rad (n : ℕ) : ℝ := ((n : ℝ)^(3/4 : ℝ))⁻¹
def shortOff (n : ℕ) (x : ℝ) : ℂ :=
  ∑ d ∈ Icc 1 (U n), (muReal d : ℂ) * offWave (rad n) d (lo n/d) (hi n/d) x

theorem arc_length (n : ℕ) (hn : 1 < n) :
    volume.real (Set.Ioc (0 : ℝ) 1 ∩ wideArcs n) ≤
      4 * cutoffB n * cutoffH n / (n : ℝ) := by
  let J := Set.Ioc (0:ℝ) 1
  let r := fun q : ℕ => (cutoffH n : ℝ) / (q * (n:ℝ))
  let cell (q a : ℕ) := J ∩ Set.Icc ((a:ℝ)/q - r q) ((a:ℝ)/q + r q)
  let group (q : ℕ) := ⋃ a ∈ range (q+1), cell q a
  have hsub : J ∩ wideArcs n ⊆ ⋃ q ∈ Icc 1 (cutoffB n), group q := by
    rintro t ⟨ht, q,a,hq,hQ,ha,_,h⟩
    change |t - (a:ℝ)/q| ≤ r q at h
    obtain ⟨hl,hr⟩ := abs_le.mp h
    exact Set.mem_biUnion (mem_Icc.mpr ⟨hq,hQ⟩)
      (Set.mem_biUnion (mem_range.mpr (Nat.lt_succ_of_le ha))
        ⟨ht,show (a:ℝ)/q-r q ≤ t by linarith,show t ≤ (a:ℝ)/q+r q by linarith⟩)
  have hfin : (⋃ q ∈ Icc 1 (cutoffB n), group q) ⊆ J := by
    intro x hx
    obtain ⟨q,_,hx⟩ := Set.mem_iUnion₂.mp hx
    obtain ⟨a,_,hx⟩ := Set.mem_iUnion₂.mp hx
    exact hx.1
  calc
    _ ≤ volume.real (⋃ q ∈ Icc 1 (cutoffB n), group q) :=
      measureReal_mono hsub (measure_ne_top_of_subset hfin (by unfold J; rw [Real.volume_Ioc]; exact ENNReal.ofReal_ne_top))
    _ ≤ ∑ q ∈ Icc 1 (cutoffB n), volume.real (group q) := measureReal_biUnion_finset_le _ _
    _ ≤ ∑ _ ∈ Icc 1 (cutoffB n), 4 * (cutoffH n : ℝ) / (n : ℝ) := by
      refine sum_le_sum fun q hq => ?_
      have h1 : (1:ℝ) ≤ q := by exact_mod_cast (mem_Icc.mp hq).1
      have hp : (0:ℝ) < q := by linarith
      have hn' : (0:ℝ) < n := by exact_mod_cast (show 0 < n by omega)
      have hr : 0 ≤ r q := by dsimp [r]; positivity
      calc
        _ ≤ ∑ a ∈ range (q+1), volume.real (cell q a) := measureReal_biUnion_finset_le _ _
        _ ≤ ∑ _ ∈ range (q+1), 2 * r q := by
          refine sum_le_sum fun a _ => ?_
          apply (measureReal_mono (Set.inter_subset_right (s := J)) (by rw [Real.volume_Icc]; exact ENNReal.ofReal_ne_top)).trans
          rw [Real.volume_real_Icc_of_le (by linarith)]
          linarith
        _ ≤ _ := by
          rw [sum_const, card_range, nsmul_eq_mul]
          push_cast
          apply (mul_le_mul_of_nonneg_right (show (q:ℝ)+1 ≤ 2*q by linarith)
            (by positivity : 0 ≤ 2*r q)).trans
          unfold r
          field_simp
          linarith
    _ = _ := by simp; ring

theorem grid_inside {n d : ℕ} (hn : 1 < n) (hd : d ∈ Icc 1 (U n))
    (hwidth : (U n : ℝ) * n * rad n ≤ cutoffH n) :
    gridNear (rad n) d ⊆ wideArcs n := by
  rintro t ⟨k,hk,ht⟩
  have hd' : 0 < d := (mem_Icc.mp hd).1
  let g := k.gcd d
  let q := d/g
  let a := k/g
  have hg : 0 < g := Nat.gcd_pos_of_pos_right k hd'
  have hgd : g ∣ d := Nat.gcd_dvd_right k d
  have hq : 0 < q := Nat.div_pos (Nat.le_of_dvd hd' hgd) hg
  have hD : g*q=d := Nat.mul_div_cancel' hgd
  have hK : g*a=k := Nat.mul_div_cancel' (Nat.gcd_dvd_left k d)
  have hc : (a:ℝ)/q=(k:ℝ)/d := by
    apply (div_eq_div_iff (by exact_mod_cast hq.ne') (by exact_mod_cast hd'.ne')).mpr
    rw [← (show (g:ℝ)*q=d by exact_mod_cast hD), ← (show (g:ℝ)*a=k by exact_mod_cast hK)]
    ring
  have hu : q ≤ U n := (Nat.div_le_self d g).trans (mem_Icc.mp hd).2
  refine ⟨q,a,hq,hu.trans (smallU hn).2.1,Nat.div_le_div_right hk,
    Nat.coprime_div_gcd_div_gcd hg,?_⟩
  rw [hc]
  apply ht.trans
  change rad n ≤ (cutoffH n:ℝ)/(q*(n:ℝ))
  have hn' : 0 < n := by omega
  rw [le_div_iff₀ (by positivity), mul_comm]
  apply le_trans _ hwidth
  have hrad : 0 ≤ rad n := by unfold rad; positivity
  gcongr

theorem shortOff_eq {n : ℕ} (hn : 1 < n) (hwidth : (U n : ℝ) * n * rad n ≤ cutoffH n)
    {x : ℝ} (hx : x ∉ wideArcs n) : shortOff n x = R n x := by
  rw [R_steps]
  refine sum_congr rfl fun d hd => ?_
  have h : x ∈ (gridNear (rad n) d)ᶜ := fun h => hx (grid_inside hn hd hwidth h)
  rw [offWave,Set.indicator_of_mem h]
  rfl

theorem short_integrable (n : ℕ) :
    IntervalIntegrable (fun t => ‖shortOff n t‖ ^ 2) volume 0 1 :=
  intervalIntegrable_offWave_norm_sq (Icc 1 (U n)) (rad n) id
    (fun d => lo n/d) (fun d => hi n/d) (fun d => (muReal d : ℂ))

theorem short_mass {n : ℕ} (hn : 1 < n) :
    (∫ t in (0:ℝ)..1, ‖shortOff n t‖^2) ≤
      128 * (((U n : ℝ)^2 * (logBudget n)^2) + (rad n)⁻¹ * (1 + Real.log (U n : ℝ))^3) := by
  have hn0 : 0 < n := by omega
  obtain ⟨h1,hu,hc,hN⟩ := smallU hn
  have hrad : 0 < rad n := by unfold rad; positivity
  have hh := offWave_mass_le_weighted (Icc 1 (U n)) n (U n) (rad n) 1 h1
    (hu.trans (hc.trans hN)) hrad zero_le_one id (fun d => lo n/d) (fun d => hi n/d)
    (fun d => (muReal d : ℂ)) (fun _ h => mem_Icc.mp h)
    (fun d _ => Nat.div_le_div_right (show hi n ≤ n by unfold hi; omega))
    (fun d hd => by simpa [Finset.sum_filter,hd] using mu_le d)
  simpa only [one_pow,mul_one,shortOff,id_eq,logBudget] using hh

#print axioms arc_length
#print axioms short_mass
end GoldbachCollab.MajorBridge
end
