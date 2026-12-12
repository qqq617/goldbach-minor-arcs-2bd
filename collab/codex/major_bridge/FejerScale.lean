import FejerInterp
import Mathlib.Analysis.Real.Pi.Bounds
import ZetaScale

/-! The resolution and the number of nodes are fixed powers of the outer scale. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

def mesh (T : ℝ) := ⌊T^(meshDegree J)⌋₊
def resolution (T : ℝ) : ℝ := 1/T^(resDegree J)
def freq (T : ℝ) (j k : ℕ) : ℝ := 2*Real.pi*((k:ℝ)-j)/T^2

theorem mesh_bounds {T : ℝ} (hT : 1 ≤ T) :
    1 ≤ mesh J T ∧ T^(meshDegree J) ≤ 2 * (mesh J T:ℝ) ∧ (mesh J T:ℝ) ≤ T^(meshDegree J) := by
  unfold mesh
  exact floor_envelope (one_le_pow₀ hT)

theorem resolution_pos {T : ℝ} (hT : 1 ≤ T) : 0 < resolution J T := by
  unfold resolution
  positivity

theorem resolution_le {T : ℝ} (hT : 1 ≤ T) : resolution J T ≤ 1 := by
  rw [resolution,one_div]
  exact inv_le_one_of_one_le₀ (one_le_pow₀ hT)

theorem freq_bound {T : ℝ} (hT : 8 ≤ T) {j k : ℕ}
    (hj : j ∈ range (mesh J T)) (hk : k ∈ range (mesh J T)) :
    |freq T j k| ≤ T^(freqDegree J) := by
  have hT1 : 1 ≤ T := by linarith
  have h1 : |(k:ℝ)-j| ≤ T^(meshDegree J) := by
    have hj1 : (j:ℝ) ≤ mesh J T := by exact_mod_cast (mem_range.mp hj).le
    have hk1 : (k:ℝ) ≤ mesh J T := by exact_mod_cast (mem_range.mp hk).le
    apply le_trans _ (mesh_bounds J hT1).2.2
    rw [abs_le]
    constructor <;> linarith [Nat.cast_nonneg (α:=ℝ) k,Nat.cast_nonneg (α:=ℝ) j]
  rw [freq,abs_div,abs_mul,abs_of_pos (show 0 < 2*Real.pi by positivity),abs_of_nonneg (sq_nonneg T)]
  apply (div_le_self (by positivity) (one_le_pow₀ hT1)).trans
  rw [freqDegree,pow_succ']
  exact mul_le_mul (by linarith [Real.pi_lt_four]) h1 (abs_nonneg _) (by positivity)

theorem local_cost {T : ℝ} (hT : 1 ≤ T) :
    (T^2 / resolution J T)^2 / (mesh J T:ℝ) ≤ 2 * resolution J T := by
  obtain ⟨hm,hl,_⟩ := mesh_bounds J hT
  have ht0 := zero_lt_one.trans_le hT
  have hm0 : (0:ℝ) < mesh J T := by exact_mod_cast hm
  rw [resolution,one_div,div_inv_eq_mul,div_le_iff₀ hm0]
  calc
    _ = T^(4+3*resDegree J) * (1/T^(resDegree J)) := by
      rw [show 4+3*resDegree J = (2+resDegree J)*2+resDegree J by omega,
        pow_add _ (_*2),pow_mul,pow_add]
      field_simp
    _ ≤ _ := by
      apply (mul_le_mul_of_nonneg_right ((pow_le_pow_right₀ hT
        (by unfold meshDegree resDegree; omega : 4+3*resDegree J ≤ meshDegree J)).trans hl) (by positivity)).trans
      exact le_of_eq (by ring)

set_option maxRecDepth 4096 in
theorem local_interp {T y C : ℝ} (hT : 8 ≤ T) (hy : 0 ≤ y) (hyp : y ≤ T^2/4)
    {f : ℝ → ℝ} (hc : 0 ≤ C) (hf : ∀ u, |f u| ≤ C)
    (hnear : ∀ u, |u-y| ≤ resolution J T → |f u - f y| ≤ C * resolution J T) :
    |interp (mesh J T) (T^2) f y - f y| ≤ 5 * C * resolution J T := by
  have ht1 : 1 ≤ T := by linarith
  have hρ : resolution J T ≤ T^2/4 := (resolution_le J ht1).trans (by nlinarith)
  apply (interp_close (m:=mesh J T) (p:=T^2) (ρ:=resolution J T) (y:=y) (f:=f) (C:=C)
    (mesh_bounds J ht1).1 (by positivity) (resolution_pos J ht1)
    hρ hy hyp hc hf hnear).trans
  apply (add_le_add le_rfl (mul_le_mul_of_nonneg_left (local_cost J ht1)
    (show 0 ≤ 2*C by positivity))).trans
  exact le_of_eq (by ring)

end GoldbachCollab.MajorBridge
end
