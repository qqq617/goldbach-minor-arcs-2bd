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

/-! Local scaling, phase and cost identities for 421. -/

theorem fixsect_shift (j c S a : ℝ) (hc : 0 < c) (hs : 0 < S) :
    (-(j * (a*c/S)))/c = -(a*j)/S := by
  field_simp

theorem fixsect_argument (A F C H S : ℝ)
    (hc : 0 < C) (hs : 0 < S) (hh : A*F*H = C^2) :
    A*(F*S)*(H*S)/(S^2*C^2) = 1 := by
  rw [div_eq_iff (by positivity : S^2*C^2 ≠ 0)]
  linear_combination S^2*hh

theorem fixsect_dual (S V v U : ℝ) (hs : 0 < S) (hv : 0 < v) (hr : 0 < V) :
    S*U*V/(S*V*v)^2 = (U/(S*V*v))/v := by
  field_simp

theorem fixsect_fourth (S V v U b : ℝ) (hs : 0 < S) (hv : 0 < v)
    (hr : 0 < V) (hb : 0 < b) (he : U=b*(S*V*v)) :
    b^2/v^2 * (S^2*V/U) = b*S/v^3 := by
  rw [he]
  field_simp

theorem fixsect_same (x d f h : ℝ) :
    d-f+x/2+(f+x)/2+3*h/2+(f+h)/2 - (d+x+d+h-f) = f+h-d := by ring

theorem fixsect_holder (x d f h m : ℝ) :
    d+x-f + m+(m+x)/2+(f+x)/2+h - (d+x+d+m+h-f) =
      (m+x)/2 + (f+x)/2 - d := by ring

theorem fixsect_main (x d f : ℝ) :
    ((x-f)+x)/2+(f+x)/2-d+1/4-x = 1/4+x/2-d := by ring

theorem fixsect_box (x y z p e g : ℝ)
    (hx : x ≤ 0.23001) (hy : y ≤ 0.23001) (hz : z ≤ 0.23001)
    (hp : 0.49999 ≤ p) (he : 0.06249 ≤ e) (hg : g ≤ 0.0051) :
    let d := 1-x-y-z+e-g
    let h := p+2*e-y-z-g
    1/4+x/2-d ≤ -0.002355 ∧
    1/4+x/2-d + (5*x/7-h)/2 ≤ -187/1400000 ∧
    1/4+x/2-d + max 0 (5*x/7-h)/2 < -0.00013 := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · linarith
  · linarith
  · rcases le_total 0 (5*x/7-(p+2*e-y-z-g)) with h | h
    · rw [max_eq_right h]
      linarith
    · rw [max_eq_left h]
      linarith

theorem fixsect_wall (x y z p e g : ℝ)
    (hx : 0.22999 ≤ x) (hy : 0.22999 ≤ y) (hz : 0.22999 ≤ z)
    (he : e ≤ 0.0625) (hg : 0 ≤ g) :
    let h := p+2*e-y-z-g
    let f := 1-y-z-p-g
    0.0248+h-(x-f) ≤ -0.00015 := by
  dsimp only
  linarith

theorem fixsect_union (S T F H K : ℝ) (ht : 0 < T) (hf : 0 < F)
    (h : S=F*T) :
    K*S*H/(F*T^2) = K*H/T := by
  rw [h]
  field_simp

theorem fixsect_width (g f : ℝ) :
    (g-f)/2 + 7/64*(f-g) = -(1/2-7/64)*(f-g) := by ring

theorem fixsect_full (x y z p e g : ℝ)
    (hx : x ≤ 0.23001) (hy : y ≤ 0.23001) (hz : z ≤ 0.23001)
    (hp : 0.49999 ≤ p) (hp' : p ≤ 0.5) (he : 0.06249 ≤ e)
    (hg : g ≤ 0.006) :
    let d := 1-x-y-z+e-g
    let h := p+2*e-y-z-g
    let f := 1-y-z-p-g
    1/4+x/2-d + max 0 (5*x/7-h)/2 - (1/2-7/64)*f < -0.01206 := by
  dsimp only
  rcases le_total 0 (5*x/7-(p+2*e-y-z-g)) with h | h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

end GoldbachCollab.MajorBridge
end
