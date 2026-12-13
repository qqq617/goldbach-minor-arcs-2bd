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


/- Spacing, weights and exponents in 439. -/

theorem pdil_spacing (x y b c S : ℝ) (hb : 0 < b) (hc : 0 < c)
    (hs : 0 < S) :
    x/(b*S)-y/(c*S)=(c*x-b*y)/(b*c*S) := by
  field_simp

theorem pdil_axis (P H Y e : ℝ) (hp : 0 < P) (hh : 0 < H)
    (he : 0 < e) :
    (P^2)^2*(H/e)*Y/(P*H)^2=P^2*Y/(H*e) := by field_simp

theorem pdil_zeromode (P H S e : ℝ) (hp : 0 < P) (hh : 0 < H)
    (hs : 0 < S) (he : 0 < e) :
    let M := e*S/(P*H)
    P^2*H^2/(S^2*e^2)*M*(1+M/S) = P*H/(S*e)+1/S := by
  dsimp
  field_simp

theorem pdil_normalization (P S R e T : ℝ) (hp : 0 < P) (hr : 0 < R)
    (hs : 0 < S) (he : 0 < e) :
    let M := S*R*e
    let M₂ := M/P^2
    S/(P^2*M^2)*(T*P^2*R)=(T/M)/e ∧
    S/M^2*(T*P^2*R)=(T/M₂)/e ∧
    P^2*S/M=P^2/(R*e) ∧ S/M₂=P^2/(R*e) := by
  dsimp
  refine ⟨?_,?_,?_,?_⟩ <;> field_simp

theorem pdil_short (a r u v : ℝ) (ha : 0 ≤ a) :
    25/32*(u-v)+min (2*a+r) (2*a+v-r-u) ≤ 2*a-9/16*r ∧
    25/32*(u-v)+min r (2*a+v-r-u) ≤ 2*a-9/16*r := by
  constructor
  · rcases le_total (2*a+r) (2*a+v-r-u) with h | h
    · rw [min_eq_left h]
      linarith
    · rw [min_eq_right h]
      linarith
  · rcases le_total r (2*a+v-r-u) with h | h
    · rw [min_eq_left h]
      linarith
    · rw [min_eq_right h]
      linarith

theorem pdil_hecke (h u r s e : ℝ) :
    min (h-2*e) (u+2*r-s+e)-e/2 ≤ (h+5*u+10*r-5*s)/6 ∧
    min (h-2*e) (u+2*r-s+e) ≤ (h+2*u+4*r-2*s)/3 := by
  constructor <;> linarith [min_le_left (h-2*e) (u+2*r-s+e),
    min_le_right (h-2*e) (u+2*r-s+e)]

end GoldbachCollab.MajorBridge
end
