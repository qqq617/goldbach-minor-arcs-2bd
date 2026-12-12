import ZetaRegular

/-! At the lattice 1 + (i+1)/T + it the errors are negligible up to the required difference order. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

def node : Samples := fun T t i => vert (((i:ℝ)+1)/T) t
def sampledZ : Samples := fun T t i => regularZeta (node T t i)
def sampledApprox : Samples := fun T t i => zApprox (zCap J T) (node T t i)
def sampledPoly : Samples := fun T t i => zSum (zCap J T) (node T t i)
def sampledEnd : Samples := fun T t i => zLast (zCap J T) (node T t i)

theorem node_re {T : ℝ} (hT : 0 < T) (t : ℝ) (i : ℕ) : 1 < (node T t i).re :=
  vert_re (by positivity) t

theorem node_next (T t : ℝ) (i : ℕ) :
    node T t (i+1) = node T t i + ((1/T:ℝ):ℂ) := by
  unfold node vert
  push_cast
  ring

theorem node_inverse_regular (k : ℕ) : Regular J k node⁻¹ := by
  have h0 : Slow J node⁻¹ := by
    refine slow_le_one J fun i => ?_
    filter_upwards [eventually_ge_atTop (1:ℝ)] with T hT t _
    exact inv_le_one_z (node_re (zero_lt_one.trans_le hT) _ _)
  refine regular_inverse J h0 (fun T hT t i => s_ne_zero (node_re (zero_lt_one.trans_le hT) t i)) ?_
  intro j _
  refine regular_congr J (regular_constant J j (-1)) ?_
  intro T hT t i
  have hT0 : (T:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (zero_lt_one.trans_le hT).ne'
  rw [horiz,node_next]
  push_cast
  field_simp
  ring

theorem sampledZ_ne {T : ℝ} (hT : 0 < T) (t : ℝ) (i : ℕ) : sampledZ T t i ≠ 0 := by
  have hs := node_re hT t i
  exact div_ne_zero (mul_ne_zero (sub_ne_zero.mpr (s_ne_one hs))
    (riemannZeta_ne_zero_of_one_lt_re hs)) (s_ne_zero hs)

theorem sampledZ_slow_inv : Slow J sampledZ⁻¹ := by
  intro i
  refine ⟨27,?_⟩
  filter_upwards [eventually_ge_atTop (2:ℝ),large_R J 100,step_point J (i:=i),step_height J]
    with T hT hr hu he t ht
  have hz := zeta_lower (large_cap J hT).1 hr hu.1 hu.2 (he t ht)
  simp only [Pi.inv_apply,norm_inv]
  rw [← one_div,div_le_iff₀ (norm_pos_iff.mpr (sampledZ_ne (by linarith : 0<T) t i))]
  exact hz

theorem tiny_arith {T m u t : ℝ} (hT : 8 ≤ T) (hm : 0 < m) (hl : T^(cutDegree J) ≤ 2*m)
    (hu : 0 < u) (hu' : u ≤ 1) (ht : |t| ≤ T^(freqDegree J)) {k : ℕ} (hk : k ≤ orderK J) :
    2*‖vert u t-1‖/m * T^(2*k) ≤ 1 := by
  have hr : 1 ≤ T := by linarith
  have ht1 : 1 ≤ T^(freqDegree J) := one_le_pow₀ hr
  have h1 : 2 * (2 * ‖vert u t-1‖) ≤ T^(freqDegree J+1) := by
    rw [pow_succ]
    apply le_trans _ (mul_le_mul_of_nonneg_left hT (show 0 ≤ T^(freqDegree J) by positivity))
    linarith [vert_up hu.le t]
  rw [div_mul_eq_mul_div,div_le_iff₀ hm,one_mul]
  apply le_of_mul_le_mul_left _ (show (0:ℝ)<2 by norm_num)
  rw [←mul_assoc]
  apply (mul_le_mul_of_nonneg_right h1 (by positivity)).trans
  rw [←pow_add]
  exact (pow_le_pow_right₀ hr (by unfold freqDegree meshDegree cutDegree; unfold orderK at hk; omega : (freqDegree J+1)+2*k ≤ cutDegree J)).trans hl

theorem approx_difference {k : ℕ} (hk : k ≤ orderK J) : Tiny J k (sampledZ - (sampledApprox J)) := by
  intro i
  filter_upwards [eventually_ge_atTop (8:ℝ),eventually_ge_atTop ((i:ℝ)+1)] with T hT hi t ht
  have hT0 : 0 < T := by linarith
  have hm := large_cap J (T:=T) (by linarith)
  have hp : (0:ℝ) < zCap J T := by exact_mod_cast hm.1
  simp only [Pi.sub_apply,sampledZ,sampledApprox]
  apply (mul_le_mul_of_nonneg_right (zApprox_bound (node_re hT0 t i) hm.1)
    (pow_pos hT0 _).le).trans
  exact tiny_arith J hT hp hm.2.1 (by positivity) (div_le_one_of_le₀ hi hT0.le) ht hk

end GoldbachCollab.MajorBridge
end
