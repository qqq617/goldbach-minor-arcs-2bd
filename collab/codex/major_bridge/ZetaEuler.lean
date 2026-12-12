import ZetaStep

/-! Uniform Euler summation up to the boundary of absolute convergence. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

def zSum (m : ℕ) (s : ℂ) := ∑ n ∈ Icc 1 m, (n:ℂ)^(-s)
def regularZeta (s : ℂ) := ((s-1) * riemannZeta s) / s
def zApprox (m : ℕ) (s : ℂ) := ((s-1) * zSum m s + (m:ℂ)^(1-s)) / s

theorem tendsto_Icc_complex {f : ℕ → ℂ} {a : ℂ}
    (h : HasSum f a) (hf : f 0 = 0) :
    Tendsto (fun m : ℕ => ∑ j ∈ Icc 1 m, f j) atTop (𝓝 a) := by
  have ht : Tendsto (fun n : ℕ => n+1) atTop atTop :=
    tendsto_atTop_mono (fun i => Nat.le_succ i) tendsto_id
  refine (h.tendsto_sum_nat.comp ht).congr' (Eventually.of_forall fun m => ?_)
  symm
  apply sum_subset
  · intro i hi
    exact mem_range.mpr (Nat.lt_succ_of_le (mem_Icc.mp hi).2)
  · intro i hi hi'
    simp only [mem_range,mem_Icc] at hi hi'
    rwa [show i=0 by omega]

theorem zSum_tendsto {s : ℂ} (hs : 1 < s.re) :
    Tendsto (fun m => zSum m s) atTop (𝓝 (riemannZeta s)) := by
  have h : HasSum (LSeries.term 1 s) (riemannZeta s) := LSeriesHasSum_one hs
  apply (tendsto_Icc_complex h (LSeries.term_zero ..)).congr'
  refine Eventually.of_forall fun m => sum_congr rfl fun n hn => ?_
  rw [LSeries.term_of_ne_zero (Nat.ne_of_gt (mem_Icc.mp hn).1),Pi.one_apply,
    one_div,Complex.cpow_neg]

theorem zApprox_tendsto {s : ℂ} (hs : 1 < s.re) :
    Tendsto (fun m => zApprox m s) atTop (𝓝 (regularZeta s)) := by
  have hz : Tendsto (fun m : ℕ => (m:ℂ)^(1-s)) atTop (𝓝 0) := by
    apply tendsto_zero_iff_norm_tendsto_zero.mpr
    have h := (tendsto_rpow_neg_atTop (sub_pos.mpr hs)).comp
      (tendsto_natCast_atTop_atTop (R:=ℝ))
    apply h.congr'
    filter_upwards [eventually_ge_atTop 1] with n hn
    rw [Complex.norm_natCast_cpow_of_pos hn,Complex.sub_re,Complex.one_re]
    simp [neg_sub]
  have ht := ((tendsto_const_nhds (x:=(s-1))).mul (zSum_tendsto hs)).add hz
  rw [add_zero] at ht
  exact ht.div_const s

theorem zApprox_step {s : ℂ} (hs : 1 < s.re) {m : ℕ} (hm : 1 ≤ m) :
    ‖zApprox (m+1) s - zApprox m s‖ ≤ 2*‖s-1‖/m - 2*‖s-1‖/((m:ℝ)+1) := by
  have hm1 : (1:ℝ) ≤ m := by exact_mod_cast hm
  have hm0 := zero_lt_one.trans_le hm1
  have h := euler_step hs hm1
  push_cast at h
  unfold zApprox zSum
  rw [sum_Icc_succ_top (by omega), ← sub_div]
  push_cast
  rw [norm_div,div_le_iff₀ (norm_pos_iff.mpr (s_ne_zero hs))]
  apply le_trans _ (mul_le_mul_of_nonneg_right
    (show ‖s-1‖/(m:ℝ)^2 ≤ 2*‖s-1‖/m - 2*‖s-1‖/((m:ℝ)+1) by
      field_simp
      nlinarith [norm_nonneg (s-1)]) (norm_nonneg s))
  rw [show ‖s-1‖/(m:ℝ)^2 * ‖s‖ = ‖s-1‖ * (‖s‖/(m:ℝ)^2) by ring]
  apply le_trans _ h
  exact le_of_eq (congrArg norm (by ring))

theorem zApprox_bound {s : ℂ} (hs : 1 < s.re) {m : ℕ} (hm : 1 ≤ m) :
    ‖regularZeta s - zApprox m s‖ ≤ 2*‖s-1‖/m := by
  have h (k : ℕ) (hk : m ≤ k) :
      ‖zApprox k s - zApprox m s‖ ≤ 2*‖s-1‖/m - 2*‖s-1‖/k := by
    induction k, hk using Nat.le_induction with
    | base => simp
    | succ k hk ih =>
      apply (norm_sub_le_norm_sub_add_norm_sub _ (zApprox k s) _).trans
      apply (add_le_add (zApprox_step hs (hm.trans hk)) ih).trans
      push_cast
      exact le_of_eq (by ring)
  apply le_of_tendsto ((zApprox_tendsto hs).sub_const (zApprox m s)).norm
  filter_upwards [eventually_ge_atTop m] with k hk
  exact (h k hk).trans (sub_le_self _ (by positivity))

theorem zApprox_one {s : ℂ} (hs : 1 < s.re) : ‖regularZeta s - 1‖ ≤ 2*‖s-1‖ := by
  have he : zApprox 1 s = 1 := by
    simp [zApprox,zSum,div_self (s_ne_zero hs)]
  simpa only [he,Nat.cast_one,div_one] using zApprox_bound hs (show 1 ≤ 1 by decide)

end GoldbachCollab.MajorBridge
end
