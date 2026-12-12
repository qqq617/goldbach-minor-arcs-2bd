import SharpStrip
import FejerTwist

/-! Combine the regular, endpoint and tail estimates without any uniform cutoff in T. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

set_option maxRecDepth 8192

def loss (T C : ℝ) (n : ℕ) :=
  5*C*resolution J T * baseMass (1/T) n + 2*C *
    ((nearMass (T/2) (resolution J T) n + nearMass T (resolution J T) n) +
      resolution J T * baseMass (1/(2*T)) n)

theorem loss_sum {T C : ℝ} (hT : 8 ≤ T) (hc : 1 ≤ C)
    (he : Real.exp (-(T/8)) ≤ resolution J T) (m : ℕ) :
    (∑ n ∈ Icc 1 m, loss J T C n) ≤ 74*C*T*resolution J T := by
  have ht : 1 ≤ T := by linarith
  have hp := resolution_pos J ht
  have h1 : (∑ n ∈ Icc 1 m, baseMass (1/T) n) ≤ 6*T := by
    simpa only [one_div,div_inv_eq_mul] using
      total_mass (u:=1/T) (by positivity) (div_le_one_of_le₀ ht (by positivity)) m
  have h2 : (∑ n ∈ Icc 1 m, baseMass (1/(2*T)) n) ≤ 12*T := by
    exact (total_mass (u:=1/(2*T)) (by positivity)
      (div_le_one_of_le₀ (by linarith) (by positivity)) m).trans_eq (by field_simp; ring)
  have h3 := near_total J hT (le_refl (T/2)) he m
  have h4 := near_total J hT (show T/2 ≤ T by linarith) he m
  unfold loss
  simp only [sum_add_distrib,←mul_sum]
  apply (add_le_add (mul_le_mul_of_nonneg_left h1 (by positivity))
    (mul_le_mul_of_nonneg_left (add_le_add (add_le_add h3 h4)
      (mul_le_mul_of_nonneg_left h2 hp.le)) (by positivity))).trans
  have h5 := mul_le_mul_of_nonneg_right ht (show 0 ≤ C*resolution J T by positivity)
  linarith only [h5]

theorem outside_mass {T : ℝ} (hT : 8 ≤ T) (he : Real.exp (-(T/8)) ≤ resolution J T)
    {n : ℕ} (hn : 1 ≤ n)
    (h : ¬(Real.log n ≤ T^2/4 ∧ resolution J T < |Real.log n-T/2| ∧ resolution J T < |Real.log n-T|)) :
    baseMass (1/T) n ≤
    (nearMass (T/2) (resolution J T) n + nearMass T (resolution J T) n) +
    resolution J T * baseMass (1/(2*T)) n := by
  have ht : 1 ≤ T := by linarith
  have hp := resolution_pos J ht
  have h1 := base_inv (show 0 ≤ 1/T by positivity) hn
  by_cases hfar : Real.log n ≤ T^2/4
  · apply le_add_of_le_of_nonneg _ (mul_nonneg hp.le (base_nonneg ..))
    by_cases h2 : resolution J T < |Real.log n-T/2|
    · have h3 : |Real.log n-T| ≤ resolution J T := le_of_not_gt (fun hx => h ⟨hfar,h2,hx⟩)
      apply le_add_of_nonneg_of_le (near_nonneg ..)
      simpa only [nearMass,ite_eq_left h3] using h1
    · apply le_add_of_le_of_nonneg _ (near_nonneg ..)
      rw [nearMass,ite_eq_left (le_of_not_gt h2)]
      exact h1
  · exact le_add_of_nonneg_of_le (add_nonneg (near_nonneg ..) (near_nonneg ..))
      (base_far J ht he hn (le_of_not_ge hfar))

theorem sharp_point {T C : ℝ} (hT : 8 ≤ T) (he : Real.exp (-(T/8)) ≤ resolution J T)
    {k : ℕ} (hc : 1 ≤ C) (hf : OnWindow T (profile T k) C) {n : ℕ} (hn : 1 ≤ n) :
    |mob n * damping T k n * (interp (mesh J T) (T^2) (sharp T k) (Real.log n) -
      sharp T k (Real.log n))| ≤ loss J T C n := by
  have ht : 1 ≤ T := by linarith
  have hp := resolution_pos J ht
  have hc0 := zero_le_one.trans hc
  rw [abs_mul,abs_mul,abs_of_nonneg (damping_nonneg ht k hn)]
  have hwt : |mob n| * damping T k n ≤ baseMass (1/T) n :=
    (mul_le_of_le_one_left (damping_nonneg ht k hn) (mob_le n)).trans (damping_le ht k hn)
  have hall := sharp_cap hc hf
  by_cases h : Real.log n ≤ T^2/4 ∧ resolution J T < |Real.log n-T/2| ∧ resolution J T < |Real.log n-T|
  · have hnear := sharp_near hc hf hp h.2.1 h.2.2
    have hlog : 0 ≤ Real.log (n:ℝ) := Real.log_nonneg (by exact_mod_cast hn)
    have h1 := local_interp J hT hlog h.1 hc0 hall hnear
    unfold loss
    apply le_add_of_le_of_nonneg _ (mul_nonneg (by positivity) (add_nonneg
      (add_nonneg (near_nonneg ..) (near_nonneg ..)) (mul_nonneg hp.le (base_nonneg ..))))
    exact (mul_le_mul hwt h1 (abs_nonneg _) (base_nonneg ..)).trans_eq (mul_comm ..)
  · have h1 := interp_cap (mesh_bounds J ht).1 (T^2) (Real.log n) hall
    have h2 := (abs_sub ..).trans ((add_le_add h1 (hall (Real.log n))).trans_eq (two_mul C).symm)
    unfold loss
    apply le_add_of_nonneg_of_le (mul_nonneg (by positivity) (base_nonneg ..))
    rw [mul_comm]
    exact mul_le_mul h2 (hwt.trans (outside_mass J hT he hn h))
      (mul_nonneg (abs_nonneg _) (damping_nonneg ht k hn)) (by positivity)

theorem sharp_error {T C : ℝ} (hT : 8 ≤ T) (he : Real.exp (-(T/8)) ≤ resolution J T)
    {k : ℕ} (hc : 1 ≤ C) (hf : OnWindow T (profile T k) C) (m : ℕ) :
    |weightedCut T k m (interp (mesh J T) (T^2) (sharp T k)) -
      weightedCut T k m (sharp T k)| ≤ 74*C*T*resolution J T := by
  unfold weightedCut
  rw [←sum_sub_distrib]
  apply (abs_sum_le_sum_abs ..).trans
  apply le_trans _ (loss_sum J hT hc he m)
  refine sum_le_sum fun n hn => ?_
  rw [←mul_sub]
  exact sharp_point J hT he hc hf (mem_Icc.mp hn).1

theorem recovered_cut {k : ℕ} (hk : minOrder J ≤ k) (hK : k ≤ orderK J) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ᶠ T : ℝ in atTop, ∀ᶠ m : ℕ in atTop,
      |weightedCut T k m (sharp T k)| ≤ C*T*resolution J T := by
  obtain ⟨C,hc,hf⟩ := profile_bound k
  refine ⟨76*C,by positivity,?_⟩
  filter_upwards [eventually_ge_atTop (8:ℝ),exp_resolution J,synth_bound J hk hK] with T hT he hs
  have ht : 1 ≤ T := by linarith
  have hp := resolution_pos J ht
  have h := hf T ht
  filter_upwards [hs] with m hm
  have h1 := hm _ _ (zero_le_one.trans hc) (sharp_cap hc h)
  have h2 := sharp_error J hT he hc h m
  have h3 := abs_sub_abs_le_abs_sub (weightedCut T k m (sharp T k))
    (weightedCut T k m (interp (mesh J T) (T^2) (sharp T k)))
  rw [abs_sub_comm] at h2
  have h4 := mul_le_mul_of_nonneg_right ht (show 0 ≤ C*resolution J T by positivity)
  linarith only [h1,h2,h3,h4]

#print axioms recovered_cut

end GoldbachCollab.MajorBridge
end
