import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Note 301. Determinant, small frequencies and variable-divisor powers. -/
namespace GoldbachCollab.MajorBridge

theorem balanced_step_det (s t h k b : ℤ) :
    h*(t+b*k)-k*(s+b*h) = h*t-k*s := by ring

theorem balanced_divisor_diff {v h s t k k' : ℤ}
    (h₁ : v ∣ h*t-k*s) (h₂ : v ∣ h*t-k'*s) : v ∣ (k'-k)*s := by
  rw [show (k'-k)*s = (h*t-k*s) - (h*t-k'*s) by ring]
  exact dvd_sub h₁ h₂

theorem balanced_count_log (s h d m g : ℝ) :
    (s+h-d-g)+(s+g-m)+m+h = 2*s+2*h-d := by linarith

theorem balanced_holder_direct (h d v : ℝ) :
    -(d+v)+2*(h-d-v)/3 = 2*h/3-5*(d+v)/3 := by linarith

theorem balanced_short_transform {b r u : ℝ} (hb : 0 ≤ b) (hr : 0 ≤ r) :
    -(7/32)*u+min (-(r+b)) (u+r) ≤ 0 := by
  linarith [min_le_left (-(r+b)) (u+r), min_le_right (-(r+b)) (u+r)]

theorem balanced_volume_base (s h b : ℝ) :
    s+(s-h)-(2*s+b-h) = -b ∧
    -b+9*(2*s+b-h)/8-2*s = s/4+b/8-9*h/8 := by
  exact ⟨by linarith, by linarith⟩

theorem balanced_transform_variable (s h d v : ℝ) :
    v+s/4+(d+v)/8-9*h/8 = s/4+d/8+9*v/8-9*h/8 := by linarith

theorem balanced_variable_cost (s h d v p : ℝ) :
    (27*(2*h/3-5*(d+v)/3)+40*(p+s/4+d/8+9*v/8-9*h/8))/67 =
    (10*s-27*h+40*p-40*d)/67 := by linarith

theorem balanced_variable_joint {s h d v p e : ℝ} (hd : 0 ≤ d) (hv : 0 ≤ v)
    (he : e ≤ 2*h/3-5*(d+v)/3)
    (he' : e ≤ max (p-d) (p+s/4+d/8+9*v/8-9*h/8)) :
    e+7*d/32 ≤ min (2*h/3) (max p ((10*s-27*h+40*p)/67)) := by
  apply le_min
  · linarith
  · rcases le_total (p-d) (p+s/4+d/8+9*v/8-9*h/8) with he₁|he₁
    · rw [max_eq_right he₁] at he'
      exact le_max_of_le_right (by linarith)
    · rw [max_eq_left he₁] at he'
      exact le_max_of_le_left (by linarith)

theorem balanced_variable_extra {s h : ℝ} (hs : 0 ≤ s) :
    let p := max 0 (s/4-h)
    p ≤ max 0 ((10*s-27*h+40*p)/67) := by
  dsimp
  rcases le_total 0 (s/4-h) with h₁|h₁
  · rw [max_eq_right h₁]
    exact le_max_of_le_right (by linarith)
  · rw [max_eq_left h₁]
    exact le_max_left _ _

theorem balanced_variable_low {s h : ℝ} (hs : 0 ≤ s) (hh : h ≤ s/8) :
    2*h/3 ≤ (10*s-27*h+40*max 0 (s/4-h))/67 := by
  linarith [le_max_right 0 (s/4-h)]

end GoldbachCollab.MajorBridge
