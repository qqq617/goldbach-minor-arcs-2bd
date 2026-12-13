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

/-! Covariance identities and exponents in the artificial incidence model of 423. -/

theorem secmod_pair (n H a : ℝ) (h : 0 < H) :
    H^2*((n/H)^2 + a*(1-a) - n/H) - n*(n-1) =
    -(n*(H-1)-H^2*a*(1-a)) := by
  field_simp
  ring

theorem secmod_sparse (n H : ℝ) (h : 0 < H) :
    n*(H-1)-H^2*(n/H)*(1-n/H) = n*(n-1) := by
  field_simp
  ring

theorem secmod_dense (n H a : ℝ) (hn : H ≤ n) (hh : 4 ≤ H) :
    H*(n-1) ≤ 2*(n*(H-1)-H^2*a*(1-a)) := by
  have h₁ := mul_le_mul_of_nonneg_right hn (show 0 ≤ H-2 by linarith)
  linarith [sq_nonneg (H*(a-1/2)), mul_nonneg (show 0 ≤ H by linarith)
    (show 0 ≤ H-2 by linarith)]

theorem secmod_mix (a b : ℝ) (ha : 0 ≤ a) (hh : a < 1) (hb : 0 < b)
    (hk : a ≤ (1-a)*b) : 0 ≤ a/((1-a)*b) ∧ a/((1-a)*b) ≤ 1 := by
  have hp : 0 < (1-a)*b := mul_pos (by linarith) hb
  exact ⟨div_nonneg ha hp.le, (div_le_iff₀ hp).mpr (by linarith)⟩

theorem secmod_cancel (a b : ℝ) (ha : a < 1) (hb : 0 < b) :
    a+(1-a)*(a/((1-a)*b))*(-b) = 0 := by
  have h : 0 < 1-a := by linarith
  field_simp
  ring

theorem secmod_thin (s P H B : ℝ) (hs : 0 < s) (hp : 0 < P) :
    s/P*(H*P/s*B)-1 = H*B-1 := by field_simp

theorem secmod_sectors :
    (0.975:ℝ)-0.10-0.04 = 0.835 ∧
    (2:ℝ)*0.84-0.975-4*0.165 = 0.045 ∧
    (0.19:ℝ)+0.84-(0.975+0.165-0.04) = -0.07 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

theorem secmod_loggap :
    (0.025:ℝ)-0.04 = -0.015 ∧
    (0.04:ℝ)+0.025/2-0.065 = -0.0125 ∧
    (4:ℝ)*0.025-(0.04+2*0.025) = 0.01 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

end GoldbachCollab.MajorBridge
end
