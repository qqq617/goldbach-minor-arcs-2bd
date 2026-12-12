import FejerScale
import ZetaTwist

/-! Discrete Fourier synthesis from the finitely many frequencies in the grid. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

def weightedCut (T : ℝ) (k m : ℕ) (f : ℝ → ℝ) :=
  ∑ n ∈ Icc 1 m, mob n * damping T k n * f (Real.log n)
def testNode (T : ℝ) (a : ℕ) (y : ℝ) := fejer (mesh J T) (gridArg (mesh J T) (T^2) y a)
def nodePhase (T : ℝ) (a j l : ℕ) :=
  unitExp (((j:ℝ)-l)*(1/4-(a:ℝ)/mesh J T))

theorem node_phase_split (T : ℝ) (a j l n : ℕ) :
    unitExp (((j:ℝ)-l)*gridArg (mesh J T) (T^2) (Real.log n) a) =
      nodePhase J T a j l * twistPhase (freq T j l) n := by
  unfold gridArg nodePhase twistPhase freq unitExp
  rw [← Complex.exp_add]
  push_cast
  congr 1
  ring

theorem testNode_expansion (T : ℝ) (k m a : ℕ) :
    (weightedCut T k m (testNode J T a) : ℂ) =
      (∑ j ∈ range (mesh J T), ∑ l ∈ range (mesh J T),
        nodePhase J T a j l * twistedSum T (freq T j l) k m) / (mesh J T:ℂ)^2 := by
  rw [weightedCut,Complex.ofReal_sum]
  simp only [testNode,Complex.ofReal_mul _ (fejer _ _),fejer_expansion,
    ←mul_div_assoc,←sum_div,mul_sum,node_phase_split J]
  rw [sum_comm]
  congr 1
  refine sum_congr rfl fun j _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun l _ => ?_
  rw [twistedSum,mul_sum]
  refine sum_congr rfl fun n _ => ?_
  ring

theorem testNode_bound {T : ℝ} (hT : 1 ≤ T) {k m : ℕ} {E : ℝ}
    (h : ∀ j ∈ range (mesh J T), ∀ l ∈ range (mesh J T),
      ‖twistedSum T (freq T j l) k m‖ ≤ E) (a : ℕ) :
    |weightedCut T k m (testNode J T a)| ≤ E := by
  have hm := (mesh_bounds J hT).1
  have hm0 : (0:ℝ) < mesh J T := by exact_mod_cast hm
  rw [←Real.norm_eq_abs,←Complex.norm_real,testNode_expansion J,norm_div,norm_pow,
    Complex.norm_natCast,div_le_iff₀ (by positivity)]
  apply (norm_sum_le ..).trans
  calc
    _ ≤ ∑ _ ∈ range (mesh J T), ∑ _ ∈ range (mesh J T), E := by
      refine sum_le_sum fun j hj => (norm_sum_le ..).trans (sum_le_sum fun l hl => ?_)
      rw [norm_mul,nodePhase,unitExp_norm,one_mul]
      exact h j hj l hl
    _ = _ := by simp only [sum_const,card_range,nsmul_eq_mul]; ring

theorem weighted_interp (T : ℝ) (k m : ℕ) (f : ℝ → ℝ) :
    weightedCut T k m (interp (mesh J T) (T^2) f) =
      ∑ a ∈ range (mesh J T), f (gridPoint (mesh J T) (T^2) a) * weightedCut T k m (testNode J T a) := by
  unfold weightedCut interp testNode
  simp only [mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => mul_left_comm ..

set_option maxRecDepth 8192 in
theorem synth_cost {T C : ℝ} (hT : 1 ≤ T) (hc : 0 ≤ C) {k : ℕ} (hk : minOrder J ≤ k) :
    (mesh J T:ℝ) * (C * (2*T/T^k)) ≤ 2*C * resolution J T := by
  have ht0 := zero_lt_one.trans_le hT
  apply (mul_le_mul_of_nonneg_right (mesh_bounds J hT).2.2 (by positivity)).trans
  have h := pow_le_pow_right₀ hT hk
  apply (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    (div_le_div_of_nonneg_left (by positivity : 0 ≤ 2*T) (pow_pos ht0 (minOrder J)) h) hc) (by positivity)).trans
  unfold resolution
  rw [minOrder,pow_add,pow_succ]
  exact le_of_eq (by field_simp)

theorem synth_bound {k : ℕ} (hk : minOrder J ≤ k) (hK : k ≤ orderK J) :
    ∀ᶠ T : ℝ in atTop, ∀ᶠ m : ℕ in atTop, ∀ (f : ℝ → ℝ) (C : ℝ), 0 ≤ C →
      (∀ y, |f y| ≤ C) → |weightedCut T k m (interp (mesh J T) (T^2) f)| ≤
       2*C * resolution J T := by
  filter_upwards [eventually_ge_atTop (8:ℝ),twist_bound J hK] with T hT hf
  have ht1 : 1 ≤ T := by linarith
  have hfreq : ∀ᶠ m : ℕ in atTop, ∀ j ∈ range (mesh J T), ∀ l ∈ range (mesh J T),
      ‖twistedSum T (freq T j l) k m‖ ≤ 2*T/T^k := by
    refine (eventually_all_finset _).mpr fun j hj => (eventually_all_finset _).mpr fun l hl => ?_
    filter_upwards [hf _ (freq_bound J hT hj hl)] with m hm
    rwa [le_div_iff₀ (by positivity),mul_comm]
  filter_upwards [hfreq] with m h f C hc hb
  rw [weighted_interp J]
  apply (abs_sum_le_sum_abs ..).trans
  calc
    _ ≤ ∑ _ ∈ range (mesh J T), C * (2*T/T^k) := by
      refine sum_le_sum fun a _ => ?_
      rw [abs_mul]
      exact mul_le_mul (hb _) (testNode_bound J ht1 h a) (abs_nonneg _) hc
    _ ≤ _ := by rw [sum_const,card_range,nsmul_eq_mul]; exact synth_cost J ht1 hc hk

#print axioms synth_bound

end GoldbachCollab.MajorBridge
end
