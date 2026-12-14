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


theorem mpip_partial (p r t w g a : ℤ) (hp : g ∣ p-t) :
    g ∣ p*r*a-t*r*a ∧ g ∣ p*w-t*w := by
  constructor
  · rw [← sub_mul, ← sub_mul]
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left hp r) a
  · rw [← sub_mul]
    exact dvd_mul_of_dvd_left hp w

theorem mpip_lcm (h k s t m : ℤ) :
    (h*(m*t)-k*(m*s))*(m*s*t) = (h*t-k*s)*((m*s)*(m*t)) := by
  ring

theorem mpip_fibres (h k u v s t : ℤ) (a : h*t-k*s=u*t-v*s) :
    (h-u)*t=(k-v)*s := by
  linear_combination a

theorem mpip_position (s b g p : ℝ) (hs : 0<s) (hb : 0<b)
    (hp : b ≥ p) (h : g^2 ≤ p) :
    (g * (s^2/b))^2*b ≤ (s^2)^2 := by
  have : g^2 ≤ b := by linarith
  field_simp
  nlinarith

theorem mpip_zero (c d s g h : ℝ) (hc : c=d*s) (hd : 0<d)
    (hg : 0<g) (hs : 0<s) :
    (g*c*d*s*h)/(d^2*s^3/g)=g^2*h/s ∧
    (d*s^2*h^2)/(d^2*s^3/g)=g*h^2/c := by
  subst c
  constructor <;> field_simp

theorem mpip_spectral (d s g h : ℝ) (hd : 0<d) (hs : 0<s) (hg : 0<g) :
    (s^2*(d*s)*Real.sqrt s*h*Real.sqrt h)/(d^2*s^3/g) =
    g*h*Real.sqrt h*Real.sqrt s/d := by field_simp

theorem mpip_overlap (m z : ℝ) (hm : 1≤m) :
    (1+m*z) ≤ m*(1+z) ∧ (1+m*z)/m^2 ≤ (1+z)/m := by
  constructor
  · linarith
  · have : 0<m := by linarith
    field_simp
    linarith

theorem mpip_exp (q f h s t : ℝ) (a : h=2*q+f-1) (b : t=q+f-s) :
    f+3*h/2+s/2-t = q+f+3*s/2-1+h/2 ∧
    f+3*h/2+s/2-t+(1+f)/4-s = q+5*f/4+s/2-3/4+h/2 := by
  constructor <;> linarith

theorem mpip_frequency (s h : ℝ) (a : 7*s ≤ 25*h) :
    (7/32)*(s+h) ≤ h := by linarith

end GoldbachCollab.MajorBridge
end
