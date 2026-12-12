import ZetaFinite
import MuBasic

/-! Uniform finite estimates for all large cutoffs of the twisted Möbius sum. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

def mobPartial (m : ℕ) : Samples :=
  fun T t i => ∑ n ∈ Icc 1 m, (mob n:ℂ) * (n:ℂ)^(-node T t i)

def damping (T : ℝ) (k n : ℕ) : ℝ :=
  (n:ℝ)^(-(1+1/T):ℝ) * (1-(n:ℝ)^(-(1/T):ℝ))^k

def twistPhase (t : ℝ) (n : ℕ) : ℂ :=
  Complex.exp (-Complex.I * (t:ℂ) * (Real.log n:ℂ))

def twistedSum (T t : ℝ) (k m : ℕ) :=
  ∑ n ∈ Icc 1 m, ((mob n * damping T k n : ℝ):ℂ) * twistPhase t n

theorem reciprocal_sums {s : ℂ} (hs : 1 < s.re) :
    Tendsto (fun m : ℕ => ∑ n ∈ Icc 1 m, (mob n:ℂ) * (n:ℂ)^(-s)) atTop
      (𝓝 (riemannZeta s)⁻¹) := by
  let f := fun n : ℕ => (ArithmeticFunction.moebius n:ℂ)
  have h := ArithmeticFunction.LSeries_zeta_mul_Lseries_moebius hs
  rw [ArithmeticFunction.LSeries_zeta_eq_riemannZeta hs] at h
  have hi : LSeries f s = (riemannZeta s)⁻¹ := (eq_inv_of_mul_eq_one_right h)
  have hh : HasSum (LSeries.term f s) (LSeries f s) :=
    (ArithmeticFunction.LSeriesSummable_moebius_iff.mpr hs).LSeriesHasSum
  rw [←hi]
  apply (tendsto_Icc_complex hh (LSeries.term_zero ..)).congr'
  refine Eventually.of_forall fun m => sum_congr rfl fun n hn => ?_
  rw [LSeries.term_of_ne_zero (Nat.ne_of_gt (mem_Icc.mp hn).1),Complex.cpow_neg,div_eq_mul_inv]
  simp [mob,f]

theorem diff_limit {T : ℝ} (hT : 0 < T) (t : ℝ) (k i : ℕ) :
    Tendsto (fun m : ℕ => diffN k (mobPartial m) T t i) atTop
      (𝓝 (diffN k recipSamples T t i)) := by
  induction k generalizing i with
  | zero => exact reciprocal_sums (node_re hT t i)
  | succ k ih =>
    simp only [diffN_next,horiz]
    exact tendsto_const_nhds.mul ((ih i).sub (ih (i+1)))

theorem node_phase (T t : ℝ) {n : ℕ} (hn : 1 ≤ n) :
    (n:ℂ)^(-node T t 0) =
      (((n:ℝ)^(-(1+1/T):ℝ):ℝ):ℂ) * twistPhase t n := by
  have hp : (0:ℝ) < n := by exact_mod_cast hn
  have hn0 : (n:ℂ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hn
  rw [Complex.ofReal_cpow (Nat.cast_nonneg _),Complex.ofReal_natCast]
  have he : -node T t 0 = ((-(1+1/T):ℝ):ℂ) + (-Complex.I * t) := by
    unfold node vert
    push_cast; ring
  rw [he,Complex.cpow_add _ _ hn0,twistPhase,Complex.cpow_def_of_ne_zero hn0 (-Complex.I * t)]
  rw [←Complex.ofReal_natCast,←Complex.ofReal_log hp.le]
  rw [mul_comm _ (-Complex.I * (t:ℂ))]

theorem diff_partial_eq (T t : ℝ) (k m : ℕ) :
    diffN k (mobPartial m) T t 0 = (T:ℂ)^k * twistedSum T t k m := by
  have h := diff_polynomial (T:=T) (t:=t) (f:=mobPartial m) (S:=Icc 1 m)
    (fun n => (mob n:ℂ)) 0 (fun _ h => (mem_Icc.mp h).1) (by simp [mobPartial]) k 0
  rw [h,twistedSum,mul_sum]
  refine sum_congr rfl fun n hn => ?_
  rw [zero_sub,node_phase T t (mem_Icc.mp hn).1,damping,Complex.ofReal_mul,Complex.ofReal_mul,
    Complex.ofReal_pow,Complex.ofReal_sub,Complex.ofReal_one,
    Complex.ofReal_cpow (Nat.cast_nonneg _) (-(1/T)),Complex.ofReal_natCast,Complex.ofReal_neg,
    multiplier,mul_pow]
  ring

theorem twist_bound {k : ℕ} (hk : k ≤ orderK J) :
    ∀ᶠ T : ℝ in atTop, ∀ t : ℝ, |t| ≤ T^(freqDegree J) → ∀ᶠ m : ℕ in atTop,
    T^k * ‖twistedSum T t k m‖ ≤ 2*T := by
  filter_upwards [eventually_ge_atTop (1:ℝ),recip_diff J hk] with T hT h t ht
  have hp := zero_lt_one.trans_le hT
  have h1 := (diff_limit hp t k 0).norm.eventually
    (gt_mem_nhds (show ‖diffN k recipSamples T t 0‖ < 2*T from
      (h t ht).trans_lt (by linarith)))
  filter_upwards [h1] with m hm
  rw [diff_partial_eq,norm_mul,norm_pow,Complex.norm_of_nonneg hp.le] at hm
  exact hm.le

#print axioms twist_bound

end GoldbachCollab.MajorBridge
end
