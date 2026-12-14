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


theorem tripleScalePeriod (S H M : ℝ)
    (hs : 0 < S) (hh : 0 < H) (hm : 0 < M)
    (hlo : S*H ≤ M) (hhi : M ≤ S^2) :
    H ≤ S^2*H/M ∧ S^2*H/M ≤ S := by
  constructor
  · apply (le_div_iff₀ hm).2
    nlinarith
  · apply (div_le_iff₀ hm).2
    nlinarith

theorem tripleScalePrimal (S H M V : ℝ)
    (hs : 0 < S) :
    (M/S)^2*V*S*H^2=(M^2*V*H^2)/S := by field_simp

theorem tripleScalePrimalLine (S H M V : ℝ)
    (hv : 0 < V) (hs : 0 < S) (hh : 0 < H) (hlo : S*H ≤ M) :
    V*S*H^4 ≤ M^2*V*H^2/S := by
  have h1 : (S*H)^2 ≤ M^2 := by
    have h2 : 0 < S*H := mul_pos hs hh
    nlinarith
  apply (le_div_iff₀ hs).2
  nlinarith [mul_le_mul_of_nonneg_right h1 (show 0 ≤ V*H^2 by positivity)]

theorem tripleScaleDualVolume (S H M D V : ℝ)
    (hd : 0 < D) (e1 : M*D=S^2*H) (e2 : H*V=S) :
    (M/D)*(D^2*V*S*H^2)=S^4*H^2 := by
  calc
    _ = (M*D)*V*S*H^2 := by field_simp
    _ = _ := by rw [e1]; linear_combination S^3*H^2*e2

theorem tripleScaleDualLine (S H M D V : ℝ)
    (hs : 0 < S) (hd : 0 < D) (e : M*D=S^2*H) :
    (M/D)*(V*S*H^4)=(M^2*V*H^2)*(H/S) := by
  apply (div_mul_eq_mul_div M D (V*S*H^4)).trans
  apply (div_eq_iff hd.ne').2
  field_simp
  linear_combination -M*V*H^3*e

theorem tripleScaleCenter (z u v w : ℝ) :
    z*(u+v)^2=w*(u+v)^2+(z-w)*(u^2+v^2)+2*(z-w)*u*v := by ring

theorem tripleScaleComplement (S H M D : ℝ)
    (hs : 0 < S) (hh : 0 < H) (hm : 0 < M)
    (e : M*D=S^2*H) : D=S^3/(M*(S/H)) := by
  apply (eq_div_iff (by positivity : M*(S/H) ≠ 0)).2
  field_simp
  linear_combination e

theorem tripleScaleSpan (S H M : ℝ)
    (hs : 0 < S) (h : S*H ≤ M) : H ≤ M/S :=
  (le_div_iff₀ hs).2 (by linarith)

end GoldbachCollab.MajorBridge
end
