import ZetaNodes

/-! Exact differences of Dirichlet polynomials with a sharp cutoff. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

def multiplier (T : ℝ) (n : ℕ) : ℂ := (T:ℂ) * (1 - (n:ℂ)^(-((1/T:ℝ):ℂ)))

theorem multiplier_le {T : ℝ} (hT : 0 < T) {n : ℕ} (hn : 1 ≤ n) :
    ‖multiplier T n‖ ≤ Real.log (n:ℝ) := by
  rw [multiplier,norm_mul,Complex.norm_of_nonneg hT.le]
  apply (mul_le_mul_of_nonneg_left (drop_le (by positivity : 0 ≤ 1/T) hn) hT.le).trans
  rw [←mul_assoc,mul_one_div,div_self hT.ne',one_mul]

theorem diff_polynomial {T t : ℝ} {f : Samples} {S : Finset ℕ} (b : ℕ → ℂ) (r : ℂ)
    (hS : ∀ n ∈ S, 1 ≤ n)
    (hf : ∀ i, f T t i = ∑ n ∈ S, b n * (n:ℂ)^(r - node T t i)) (k i : ℕ) :
    diffN k f T t i =
      ∑ n ∈ S, multiplier T n ^ k * b n * (n:ℂ)^(r - node T t i) := by
  induction k generalizing i with
  | zero => simpa only [pow_zero,one_mul,diffN] using hf i
  | succ k ih =>
    rw [diffN_next,horiz,ih,ih (i+1),←sum_sub_distrib,mul_sum]
    refine sum_congr rfl fun n hn => ?_
    have hn0 : (n:ℂ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt (hS n hn)
    rw [node_next,show r-(node T t i + ((1/T:ℝ):ℂ)) = r-node T t i + -((1/T:ℝ):ℂ) by ring,
      Complex.cpow_add _ _ hn0,pow_succ,multiplier]
    ring

theorem diff_poly_eq (T t : ℝ) (k i : ℕ) :
    diffN k (sampledPoly J) T t i =
      ∑ n ∈ Icc 1 (zCap J T), multiplier T n^k * (n:ℂ)^(-node T t i) := by
  have h := diff_polynomial (T:=T) (t:=t) (f:=(sampledPoly J)) (S:=Icc 1 (zCap J T)) (fun _ => 1) 0
    (fun _ h => (mem_Icc.mp h).1) (by simp [sampledPoly,zSum]) k i
  simpa only [zero_sub,mul_one] using h

theorem diff_end_eq {T : ℝ} (hT : 2 ≤ T) (t : ℝ) (k i : ℕ) :
    diffN k (sampledEnd J) T t i = multiplier T (zCap J T)^k * zLast (zCap J T) (node T t i) := by
  have hS : ∀ n ∈ ({zCap J T} : Finset ℕ), 1 ≤ n := by
    intro n hn
    rw [mem_singleton.mp hn]
    exact (large_cap J hT).1
  have h := diff_polynomial (T:=T) (t:=t) (f:=(sampledEnd J)) (fun _ => 1) 1 hS
    (by simp [sampledEnd,zLast]) k i
  simpa only [sum_singleton,mul_one,zLast] using h

theorem regular_poly (k : ℕ) : Regular J k (sampledPoly J) := by
  intro j _ i
  refine ⟨j+1,?_⟩
  filter_upwards [eventually_ge_atTop (2:ℝ),large_R J 1] with T hT hr t _
  have hp : 0 < T := by linarith
  rw [diff_poly_eq J]
  apply (norm_sum_le ..).trans
  calc
    _ ≤ ∑ n ∈ Icc 1 (zCap J T), sizeR J T ^ j * (n:ℝ)⁻¹ := by
      refine sum_le_sum fun n hn => ?_
      have hn1 := (mem_Icc.mp hn).1
      rw [norm_mul,norm_pow]
      exact mul_le_mul (pow_le_pow_left₀ (norm_nonneg _)
        ((multiplier_le hp hn1).trans (log_height hn)) _) (zterm_le (node_re hp t i) hn1)
        (norm_nonneg _) (pow_nonneg (zero_le_one.trans hr) _)
    _ ≤ _ := by
      rw [←mul_sum,pow_succ]
      exact mul_le_mul_of_nonneg_left (harmonic_height _) (by positivity)

theorem regular_end (k : ℕ) : Regular J k (sampledEnd J) := by
  intro j _ i
  refine ⟨j,?_⟩
  filter_upwards [eventually_ge_atTop (2:ℝ)] with T hT t _
  have hp : 0 < T := by linarith
  have hm := (large_cap J hT).1
  rw [diff_end_eq J hT,norm_mul,norm_pow]
  apply (mul_le_of_le_one_right (by positivity) (zLast_le (node_re hp t i) hm)).trans
  exact pow_le_pow_left₀ (norm_nonneg _) ((multiplier_le hp hm).trans
    (log_height (mem_Icc.mpr ⟨hm,le_rfl⟩))) _

theorem regular_approx (k : ℕ) : Regular J k (sampledApprox J) := by
  have hi := node_inverse_regular J k
  refine regular_congr J (regular_add J (regular_mul J
    (regular_sub J (regular_constant J k 1) hi) (regular_poly J k)) (regular_mul J hi (regular_end J k))) ?_
  intro T hT t i
  exact (approx_form (node_re (zero_lt_one.trans_le hT) t i) _).symm

theorem regular_sampled {k : ℕ} (hk : k ≤ orderK J) : Regular J k sampledZ := by
  have h := regular_add J (tiny_regular J (approx_difference J hk)) (regular_approx J k)
  rwa [sub_add_cancel] at h

theorem regular_zinv {k : ℕ} (hk : k ≤ orderK J) : Regular J k sampledZ⁻¹ := by
  refine regular_inverse J (sampledZ_slow_inv J)
    (fun T hT t i => sampledZ_ne (zero_lt_one.trans_le hT) t i) ?_
  intro j hj
  exact ((regular_succ J).mp (regular_sampled J (show j+1 ≤ orderK J by omega))).2

def recipSamples : Samples := fun T t i => (riemannZeta (node T t i))⁻¹

theorem regular_recip {k : ℕ} (hk : k ≤ orderK J) : Regular J k recipSamples := by
  refine regular_congr J (regular_mul J (regular_sub J (regular_constant J k 1) (node_inverse_regular J k))
    (regular_zinv J hk)) ?_
  intro T hT t i
  have hs := node_re (zero_lt_one.trans_le hT) t i
  have h0 := s_ne_zero hs
  have h1 := sub_ne_zero.mpr (s_ne_one hs)
  have hz := riemannZeta_ne_zero_of_one_lt_re hs
  simp only [recipSamples,Pi.mul_apply,Pi.inv_apply,Pi.sub_apply,sampledZ,regularZeta]
  field_simp

theorem recip_diff {k : ℕ} (hk : k ≤ orderK J) :
    ∀ᶠ T : ℝ in atTop, ∀ t : ℝ, |t| ≤ T^(freqDegree J) → ‖diffN k recipSamples T t 0‖ ≤ T := by
  obtain ⟨a,ha⟩ := regular_recip J hk k le_rfl 0
  filter_upwards [ha,power_R J a 1 zero_le_one] with T ht hp t hh
  rw [one_mul] at hp
  exact (ht t hh).trans hp

#print axioms recip_diff

end GoldbachCollab.MajorBridge
end
