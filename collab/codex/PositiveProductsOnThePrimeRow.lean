import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

theorem ppr_relative {ι : Type*} (s : Finset ι) (V E : ι → ℝ)
    (h : ∀ i ∈ s, 0 < V i) :
    ∏ i ∈ s, (V i+E i) = (∏ i ∈ s, V i) * ∏ i ∈ s, (1+E i/V i) := by
  rw [←Finset.prod_mul_distrib]
  refine Finset.prod_congr rfl ?_
  intro i hi
  have hv := h i hi
  field_simp

theorem ppr_shell_budget (j : ℕ) :
    (∑ i ∈ range j, 2*((i:ℝ)+1) * (1/2:ℝ)^i)
      = 8 - 4*((j:ℝ)+2)*(1/2:ℝ)^j := by
  induction j with
  | zero => simp; norm_num
  | succ j ih =>
    rw [sum_range_succ,ih,pow_succ]
    push_cast
    ring

theorem ppr_modulus_bound (j : ℕ) :
    (∑ i ∈ range j, 2*((i:ℝ)+1) * (1/2:ℝ)^i) ≤ 8 := by
  rw [ppr_shell_budget]
  apply sub_le_self
  positivity

theorem ppr_avoid_nonzero (p : ℝ) (hp : 2 < p) :
    (1-2/p)*(p/(p-2))=1 ∧
    (1-2/p)*((p-1)/(p-2))=1-1/p := by
  have hp' : 0 < p := by linarith
  have hp'' : 0 < p-2 := by linarith
  constructor <;> field_simp

theorem ppr_product_update (p g : ℝ) (hp : 3 ≤ p) (hg : 0 ≤ g) :
    1+g/p*(p/(p-2)) ≤ 1+g/p+6*g/p^2 := by
  have h : 0 < p-2 := by linarith
  have h' : 0 < p := by linarith
  field_simp
  nlinarith [mul_nonneg hg (sub_nonneg.mpr hp)]

theorem ppr_first_crossing (a d w r b : ℝ) (ha : a ≤ 1/1000) (hd : d ≤ 1/20)
    (hw : w ≤ 1/10) (hr : r ≤ 1/4) (hb : b ≤ 1/2) :
    d+a ≤ 51/1000 ∧ (99:ℝ)/1000 ≤ 1-r-b-w-d-a ∧
    8/1000 + 9/100 < 1-r-b-w-d-a := by
  refine ⟨by linarith, by linarith, by linarith⟩

theorem ppr_largest_exponent (s h : ℝ) (hs : 0 < s)
    (hl : 1/20 < h) : s/20 < s*h := by nlinarith

theorem ppr_tail_absorbed (k s : ℝ) (hk : 0 ≤ k) (hs : 0 < s) :
    2000*s*k - 40020*(k+1)*s/20 ≤ -s := by nlinarith

theorem ppr_local_upper {ι : Type*} (s : Finset ι) (S T : ι → ℝ)
    (h : ∀ i ∈ s, 0 ≤ S i) (h' : ∀ i ∈ s, S i ≤ T i) :
    ∏ i ∈ s, S i ≤ ∏ i ∈ s, T i := by
  exact Finset.prod_le_prod₀ h h'

end GoldbachCollab.MajorBridge
end
