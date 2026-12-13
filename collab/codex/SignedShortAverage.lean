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

theorem ssa_phase (a t d p x j v r : ℤ)
    (h1 : p ∣ x*(a*t) - j) (h2 : v*r=d*j) :
    p ∣ (x*(d*t))*a - v*r := by
  obtain ⟨k,hk⟩ := h1
  refine ⟨d*k,?_⟩
  linear_combination d*hk - h2

theorem ssa_dual (H S v R : ℝ) (hh : 0 < H) (hs : 0 < S)
    (hv : 0 < v) (h : R*H=S) :
    S^3/(S*H/v) = S*R*v ∧ S^2/(S*H/v) = R*v := by
  rw [show R=S/H from (eq_div_iff hh.ne').mpr h]
  constructor <;> field_simp

theorem ssa_coeff (T S R v : ℝ) (ht : 0 < T) (hs : 0 < S)
    (hr : 0 < R) (hv : 0 < v) :
    S/(S*R*v)^2*(T*R) = T/(S*R*v)/v := by
  field_simp

theorem ssa_large (G R N v : ℝ) (hg : 0 ≤ G) (hr : 0 < R)
    (hn : 0 < N) (hv : 0 < v) (h : N ≤ v*R) (h' : R ≤ N) :
    G*(1/v+R^2/N^2+R/N) ≤ 3*G*R/N := by
  have a : 1/v ≤ R/N := by field_simp; nlinarith
  have b : R^2/N^2 ≤ R/N := by field_simp; nlinarith
  rw [show 3*G*R/N=G*(3*(R/N)) by ring]
  exact mul_le_mul_of_nonneg_left (by linarith) hg

theorem ssa_large_block (a b d H v : ℝ)
    (hb : 1 ≤ b) (hd : b ≤ d) (hh : b ≤ H)
    (hv : H ≤ v) (he : a = b*(1+H/(d*v))*(1/H+1/(d*v))) :
    a ≤ 4 := by
  have hvp : 0 < v := by linarith
  have hdp : 0 < d := by linarith
  have hhp : 0 < H := by linarith
  have h1 : H/(d*v) ≤ 1 := by rw [div_le_iff₀ (by positivity)]; nlinarith
  have h2 : b/H ≤ 1 := by rw [div_le_iff₀ hhp]; linarith
  have h3 : b/(d*v) ≤ 1 := by rw [div_le_iff₀ (by positivity)]; nlinarith
  rw [he, mul_comm b, mul_assoc, mul_add, ← mul_div_assoc, ← mul_div_assoc,
    mul_one]
  have hp : 0 ≤ 1+H/(d*v) := by positivity
  nlinarith [mul_le_mul_of_nonneg_left (show b/H+b/(d*v) ≤ 2 by linarith) hp]

#print axioms ssa_phase
#print axioms ssa_dual
#print axioms ssa_coeff
#print axioms ssa_large
#print axioms ssa_large_block

end GoldbachCollab.MajorBridge
end
