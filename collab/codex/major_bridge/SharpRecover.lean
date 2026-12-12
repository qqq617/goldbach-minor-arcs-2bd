import SharpError

/-! Restore the exact Mertens sum up to x for all sufficiently large x. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

set_option maxRecDepth 8192

def upperMu (x : ℕ) (T : ℝ) :=
  ∑ n ∈ (Icc 1 x).filter (fun n : ℕ => T/2 ≤ Real.log n), mob n

theorem weighted_exact {x m : ℕ} (hx : 1 ≤ x) (hm : x ≤ m) {T : ℝ}
    (ht : 1 ≤ T) (he : T = Real.log x) (k : ℕ) :
    weightedCut T k m (sharp T k) = Real.exp (-(T+1)) * upperMu x T := by
  have hx0 : (0:ℝ) < x := by exact_mod_cast hx
  have hu : ∀ n ∈ Icc 1 m, Real.log (n:ℝ) ≤ T ↔ n ≤ x := by
    intro n hn
    rw [he,Real.log_le_log_iff (by exact_mod_cast (mem_Icc.mp hn).1) hx0,Nat.cast_le]
  have hs : ((Icc 1 m).filter (fun n : ℕ => intervalCut T (Real.log n))) =
      ((Icc 1 x).filter (fun n : ℕ => T/2 ≤ Real.log n)) := by
    refine Finset.ext fun n => ?_
    rw [mem_filter,mem_filter]
    unfold intervalCut
    constructor
    · rintro ⟨hn,h1,h2⟩
      exact ⟨mem_Icc.mpr ⟨(mem_Icc.mp hn).1,(hu _ hn).mp h2⟩,h1⟩
    · rintro ⟨hn,h1⟩
      have hn' := Icc_subset_Icc_right hm hn
      exact ⟨hn',h1,(hu _ hn').mpr (mem_Icc.mp hn).2⟩
  rw [weightedCut,upperMu,←hs,sum_filter,mul_sum]
  refine sum_congr rfl fun n hn => ?_
  rw [mul_assoc,damping_mul ht k (mem_Icc.mp hn).1]
  split <;> ring

theorem upperMu_close (x : ℕ) (T : ℝ) :
    |mertens x - upperMu x T| ≤ Real.exp (T/2) := by
  let S := (Icc 1 x).filter (fun n : ℕ => ¬T/2 ≤ Real.log n)
  have hsub : S ⊆ Icc 1 ⌊Real.exp (T/2)⌋₊ := by
    intro n hn
    obtain ⟨hn,h⟩ := mem_filter.mp hn
    have hn0 := (mem_Icc.mp hn).1
    exact mem_Icc.mpr ⟨hn0,Nat.le_floor ((Real.log_le_iff_le_exp
      (by exact_mod_cast hn0 : (0:ℝ) < n)).mp (le_of_not_ge h))⟩
  have he : upperMu x T + (∑ n ∈ S, mob n) = mertens x :=
    sum_filter_add_sum_filter_not (Icc 1 x) (fun n : ℕ => T/2 ≤ Real.log n) mob
  rw [←he,add_sub_cancel_left]
  apply (abs_sum_le_sum_abs ..).trans
  apply (sum_le_sum (fun n _ => mob_le n)).trans
  rw [sum_const,nsmul_eq_mul,mul_one]
  apply (Nat.cast_le.mpr (card_le_card hsub)).trans
  rw [Nat.card_Icc,Nat.add_sub_cancel]
  exact Nat.floor_le (Real.exp_pos _).le

theorem log_ratio_two {x : ℕ} (hx : 1 ≤ x) {T : ℝ} (ht : 8 ≤ T)
    (he : T = Real.log x) : L x ≤ 2*T := by
  have hx1 : (1:ℝ) ≤ x := by exact_mod_cast hx
  have h := Real.log_le_log (by positivity : 0 < (x:ℝ)+2) (show (x:ℝ)+2 ≤ 3*x by linarith)
  rw [Real.log_mul (by norm_num) (by positivity),←he] at h
  unfold L
  linarith [Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ)<3)]

theorem recover_size {x : ℕ} (hx : 1 ≤ x) {T : ℝ} (ht : 8 ≤ T)
    (he : T = Real.log x) (hexp : Real.exp (-(T/8)) ≤ resolution J T)
    {C : ℝ}
    (h : ∀ᶠ m : ℕ in atTop, |weightedCut T (orderK J) m (sharp T (orderK J))| ≤ C*T*resolution J T) :
    |mertens x| ≤ (1 + Real.exp 1*C) * x * (T*resolution J T) := by
  have ht1 : 1 ≤ T := by linarith
  have hr := resolution_pos J ht1
  have hx0 : (0:ℝ) < x := by exact_mod_cast hx
  have he1 : Real.exp T = x := by rw [he,Real.exp_log hx0]
  obtain ⟨m,hh,hl⟩ := (h.and (eventually_ge_atTop x)).exists
  rw [weighted_exact hx hl ht1 he,abs_mul,abs_of_pos (Real.exp_pos _),Real.exp_neg,
    inv_mul_le_iff₀ (Real.exp_pos _),Real.exp_add,he1] at hh
  have hlo : Real.exp (T/2) ≤ x * (T*resolution J T) := by
    have h1 : Real.exp (-(T/2)) ≤ resolution J T :=
      (Real.exp_le_exp.mpr (by linarith : -(T/2) ≤ -(T/8))).trans hexp
    calc
      _ = Real.exp T * Real.exp (-(T/2)) := by
        rw [←Real.exp_add,show T+ -(T/2) = T/2 by ring]
      _ ≤ _ := by
        rw [he1]
        exact mul_le_mul_of_nonneg_left (h1.trans (le_mul_of_one_le_left hr.le ht1)) hx0.le
  have h1 := upperMu_close x T
  apply le_trans _ (show x * (T*resolution J T) + (x*Real.exp 1) * (C*T*resolution J T) ≤
       (1+Real.exp 1*C)*x*(T*resolution J T) from le_of_eq (by ring))
  have h2 := abs_sub_abs_le_abs_sub (mertens x) (upperMu x T)
  linarith only [hh,hlo,h1,h2]

theorem retain_logs {x : ℕ} (hx : 1 ≤ x) {T : ℝ} (ht : 8 ≤ T) (he : T = Real.log x) :
    T * resolution J T * L x ^ J ≤ 2^J := by
  have h0 : 0 < T := by linarith
  have ht1 : 1 ≤ T := by linarith
  have hr := resolution_pos J ht1
  apply (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (zero_le_one.trans (one_L x)) (log_ratio_two hx ht he) J)
    (mul_nonneg h0.le hr.le)).trans
  unfold resolution
  rw [mul_pow,show T*(1/T^(resDegree J))*(2^J*T^J) = 2^J * (T^(J+1) / T^(resDegree J)) by rw [pow_succ]; ring]
  exact mul_le_of_le_one_right (by positivity)
    ((div_le_one (by positivity)).mpr (pow_le_pow_right₀ ht1 (by unfold resDegree; omega)))

theorem ordinary_eventual :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ᶠ x : ℕ in atTop, |mertens x| * L x ^ J ≤ C*x := by
  obtain ⟨C,hc,h⟩ := recovered_cut J (k:=(orderK J)) (by unfold minOrder meshDegree resDegree orderK; omega) le_rfl
  refine ⟨(1+Real.exp 1*C) * 2^J,by positivity,?_⟩
  have ht : Tendsto (fun x : ℕ => Real.log (x:ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop 1,ht.eventually (eventually_ge_atTop 8),
    ht.eventually (exp_resolution J),ht.eventually h] with x hx hT he h1
  apply (mul_le_mul_of_nonneg_right (recover_size J hx hT rfl he h1)
    (pow_nonneg (zero_le_one.trans (one_L x)) _)).trans
  rw [mul_assoc _ (_ * resolution J _) _]
  apply (mul_le_mul_of_nonneg_left (retain_logs J hx hT rfl) (by positivity)).trans
  exact le_of_eq (by ring)

#print axioms ordinary_eventual

end GoldbachCollab.MajorBridge
end
