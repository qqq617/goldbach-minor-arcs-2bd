import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Note 299. Logarithms of positive scales in the sixth moment. -/
namespace GoldbachCollab.MajorBridge

theorem sixth_input_at_large_z {n q z h : ℝ} (hz : 0 ≤ z) (hh : 0 ≤ h) :
    7*h/2-z+3*(n-q-z)/2+3*max z (2*h)/2 ≤
      13*h/2 + 3*(n-q)/2-z := by
  have hm : max z (2*h) ≤ z+2*h := max_le (by linarith) (by linarith)
  linarith

theorem sixth_input_at_small_z {n q z : ℝ} (hz : z ≤ 0) :
    10*z+3*(n-q-z)/2 ≤ 3*(n-q)/2 := by linarith

theorem holomorphic_small_orig {n q v z : ℝ}
    (hq : 0 ≤ q) (hv : 0 ≤ v) (hn : n ≤ 3*(q+2*v)/2) (hz : z ≤ -q/4) :
    2*z+max q n ≤ q+3*v := by
  have hm : max q n ≤ 3*(q+2*v)/2 := max_le (by linarith) hn
  linarith

theorem nonholomorphic_small_orig {n q v z : ℝ}
    (hq : 0 ≤ q) (hn : n ≤ 3*(q+2*v)/2) (hz : z ≤ -q/4) :
    25*z/32+max q (3*(n-q)/2) ≤ max q (3*q/4+9*v/2) := by
  have hm : max q (3*(n-q)/2) ≤ max q (3*q/4+9*v/2) :=
    max_le_max le_rfl (by linarith)
  linarith

theorem sixth_switched_middle {n q v z : ℝ}
    (hn : n ≤ 3*(q+2*v)/2) (hz : -q/4 ≤ z) :
    25*z/32+3*(n-q-z)/2 ≤ 119*q/128+9*v/2 := by linarith

theorem sixth_switched_middle_cost {q v : ℝ} (hq : 0 ≤ q) :
    119*q/128+9*v/2 ≤ max (q+7*v/2) (3*q/4+11*v) := by
  rcases le_total v (9*q/128) with h|h
  · exact le_max_of_le_left (by linarith)
  · exact le_max_of_le_right (by linarith)

theorem sixth_switched_big {n q v : ℝ} (hn : n ≤ 3*(q+2*v)/2) :
    13*v/2+3*(n-q)/2 ≤ 3*q/4+11*v := by linarith

theorem sixth_mean_remainder {n q v z : ℝ}
    (hq : 0 ≤ q) (hv : 0 ≤ v) (hn : n ≤ 3*(q+2*v)/2) (hz : 0 ≤ z) :
    7*v/2-z+max (n-q) (q+z) ≤ max (q+7*v/2) (3*q/4+11*v) := by
  rcases le_total (n-q) (q+z) with h|h
  · rw [max_eq_right h]
    exact le_max_of_le_left (by linarith)
  · rw [max_eq_left h]
    exact le_max_of_le_right (by linarith)

theorem sixth_continuous_primitive (c v : ℝ) :
    c/2-2*(c/2)+v+3*(c/2+v) = c+4*v := by linarith

end GoldbachCollab.MajorBridge
