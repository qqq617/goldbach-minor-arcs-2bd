import FejerScale

/-! Absolute masses, including exponentially distant indices and sharp endpoints. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

def baseMass (u : ℝ) (n : ℕ) := (n:ℝ)^(-(1+u):ℝ)
def nearMass (A ρ : ℝ) (n : ℕ) :=
  if |Real.log n - A| ≤ ρ then (n:ℝ)⁻¹ else 0

theorem base_nonneg (u : ℝ) (n : ℕ) : 0 ≤ baseMass u n :=
  Real.rpow_nonneg (Nat.cast_nonneg _) _

theorem finite_zeta_real (u : ℝ) (m : ℕ) :
    ‖zSum m (1+u)‖ = ∑ n ∈ Icc 1 m, baseMass u n := by
  have he : zSum m (1+u) = ((∑ n ∈ Icc 1 m, baseMass u n:ℝ):ℂ) := by
    rw [Complex.ofReal_sum]
    refine sum_congr rfl fun n _ => ?_
    rw [baseMass,Complex.ofReal_cpow (Nat.cast_nonneg _)]
    push_cast
    rfl
  rw [he,Complex.norm_of_nonneg (sum_nonneg fun _ _ => base_nonneg ..)]

theorem total_mass {u : ℝ} (hu : 0 < u) (hu1 : u ≤ 1) (m : ℕ) :
    (∑ n ∈ Icc 1 m, baseMass u n) ≤ 6/u := by
  have hs : 1 < ((1:ℂ)+u).re := by simpa using hu
  apply le_trans _ (zeta_real_small hu hu1)
  apply ge_of_tendsto (zSum_tendsto hs).norm
  filter_upwards [eventually_ge_atTop m] with i hi
  rw [finite_zeta_real]
  exact sum_le_sum_of_subset_of_nonneg (Icc_subset_Icc_right hi) (fun _ _ _ => base_nonneg ..)

theorem exp_covers {a : ℝ} (ha : 0 < a) (k : ℕ) :
    ∀ᶠ T : ℝ in atTop, T^k ≤ Real.exp (T/a) := by
  filter_upwards [eventually_ge_atTop (a^(k+1)*(k+1).factorial),eventually_ge_atTop (1:ℝ)]
    with T ht hT
  apply le_trans _ (Real.pow_div_factorial_le_exp (T/a) (by positivity) (k+1))
  rw [div_pow,←div_mul_eq_div_div]
  rw [le_div_iff₀ (by positivity),pow_succ T]
  exact mul_le_mul_of_nonneg_left ht (by positivity)

theorem exp_resolution : ∀ᶠ T : ℝ in atTop, Real.exp (-(T/8)) ≤ resolution J T := by
  filter_upwards [eventually_ge_atTop (1:ℝ),exp_covers (by norm_num : (0:ℝ)<8) (resDegree J)]
    with T hT h
  rw [Real.exp_neg,resolution,one_div]
  exact inv_anti₀ (by positivity) h

theorem base_far {T : ℝ} (hT : 1 ≤ T) (he : Real.exp (-(T/8)) ≤ resolution J T)
    {n : ℕ} (hn : 1 ≤ n) (h : T^2/4 ≤ Real.log n) :
    baseMass (1/T) n ≤ resolution J T * baseMass (1/(2*T)) n := by
  have h0 := zero_lt_one.trans_le hT
  have hp : (0:ℝ) < n := by exact_mod_cast hn
  have hh : T/8 ≤ Real.log n / (2*T) := by
    rw [le_div_iff₀ (by positivity)]
    linarith
  apply le_trans _ (mul_le_mul_of_nonneg_right
    ((Real.exp_le_exp.mpr (neg_le_neg hh)).trans he) (base_nonneg _ _))
  unfold baseMass
  rw [Real.rpow_def_of_pos hp,Real.rpow_def_of_pos hp,←Real.exp_add]
  exact le_of_eq (congrArg Real.exp (by field_simp; ring))

theorem resolution_small {T : ℝ} (hT : 8 ≤ T) : resolution J T ≤ 1/4 := by
  have ht : 1 ≤ T := by linarith
  have hh : T ≤ T^(resDegree J) := by simpa using pow_le_pow_right₀ ht (show 1 ≤ resDegree J by unfold resDegree; omega)
  exact one_div_le_one_div_of_le (by norm_num) (by linarith : 4 ≤ T^(resDegree J))

theorem endpoint_exp {ρ : ℝ} (hp : 0 < ρ) (hh : ρ ≤ 1/4) :
    Real.exp (2*ρ)-1 ≤ 4*ρ := by
  have hi := Real.add_one_le_exp (-(2*ρ))
  have he : Real.exp (2*ρ) * Real.exp (-(2*ρ)) = 1 := by
    rw [← Real.exp_add,add_neg_cancel,Real.exp_zero]
  have hu : Real.exp (2*ρ) ≤ 2 := by
    nlinarith [mul_le_mul_of_nonneg_left (show 1/2 ≤ Real.exp (-(2*ρ)) by linarith)
      (Real.exp_pos (2*ρ)).le]
  nlinarith [mul_le_mul_of_nonneg_left hi (Real.exp_pos (2*ρ)).le]

theorem near_nonneg (A ρ : ℝ) (n : ℕ) : 0 ≤ nearMass A ρ n := by
  unfold nearMass
  split <;> positivity

set_option maxRecDepth 4096 in
theorem near_total {T A : ℝ} (hT : 8 ≤ T) (hA : T/2 ≤ A)
    (he : Real.exp (-(T/8)) ≤ resolution J T) (m : ℕ) :
    (∑ n ∈ Icc 1 m, nearMass A (resolution J T) n) ≤ 5 * resolution J T := by
  have ht : 1 ≤ T := by linarith
  have hp := resolution_pos J ht
  have hh := resolution_small J hT
  generalize resolution J T = ρ at hp hh he ⊢
  let S := (Icc 1 m).filter (fun n : ℕ => |Real.log n-A| ≤ ρ)
  unfold nearMass
  rw [←sum_filter]
  change (∑ n ∈ S, (n:ℝ)⁻¹) ≤ 5*ρ
  by_cases hs : S.Nonempty
  · have hb (n : ℕ) (hn : n ∈ S) :
        Real.exp (A-ρ) ≤ n ∧ (n:ℝ) ≤ Real.exp (A+ρ) := by
      obtain ⟨hn,h⟩ := mem_filter.mp hn
      have hx : (0:ℝ)<n := by exact_mod_cast (mem_Icc.mp hn).1
      rw [←Real.le_log_iff_exp_le hx,← Real.log_le_iff_le_exp hx]
      rw [abs_le] at h
      constructor <;> linarith
    have hcount : (S.card:ℝ) ≤ Real.exp (A+ρ) - Real.exp (A-ρ) + 1 := by
      have sub : S ⊆ Icc (S.min' hs) (S.max' hs) := fun _ hn =>
        mem_Icc.mpr ⟨min'_le _ _ hn,le_max' _ _ hn⟩
      have hnat : S.card + S.min' hs ≤ S.max' hs + 1 := by
        have hc := card_le_card sub
        rw [Nat.card_Icc] at hc
        have hb' := min'_le S _ (max'_mem _ hs)
        omega
      have hl : (S.card:ℝ) + S.min' hs ≤ (S.max' hs:ℝ)+1 := by exact_mod_cast hnat
      linarith [(hb _ (min'_mem S hs)).1,(hb _ (max'_mem S hs)).2]
    calc
      _ ≤ ∑ _ ∈ S, Real.exp (ρ-A) := by
        refine sum_le_sum fun n hn => ?_
        rw [show ρ-A= -(A-ρ) by ring,Real.exp_neg]
        exact inv_anti₀ (Real.exp_pos _) (hb n hn).1
      _ ≤ _ := by
        rw [sum_const,nsmul_eq_mul]
        apply (mul_le_mul_of_nonneg_right hcount (Real.exp_pos _).le).trans
        rw [add_mul,sub_mul,one_mul,←Real.exp_add,←Real.exp_add,
          show A+ρ+(ρ-A)=2*ρ by ring,show A-ρ+(ρ-A)=0 by ring,Real.exp_zero]
        have htail : Real.exp (ρ-A) ≤ ρ :=
          (Real.exp_le_exp.mpr (by linarith : ρ-A ≤ -(T/8))).trans he
        linarith [endpoint_exp hp hh]
  · rw [not_nonempty_iff_eq_empty.mp hs,sum_empty]
    positivity

end GoldbachCollab.MajorBridge
end
