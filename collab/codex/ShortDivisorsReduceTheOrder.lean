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


theorem sdro_split (x i c r y b z : ℤ)
    (h : x=i*c+r*y) (hi : z*c=1+r*b) :
    x*z=i+r*(y*z+i*b) := by linear_combination z*h+i*hi

theorem sdro_coprime (c x t u i r y : ℤ)
    (h : x=i*c+r*y) (hx : t*c+u*x=1) :
    (t+i*u)*c+u*r*y=1 := by linear_combination hx-u*h

theorem sdro_mult (c a x b y t z : ℤ)
    (h : x*c+b*a=1) (k : t*c+z*y=1) :
    (x*t*c+x*z*y+b*a*t)*c+b*z*(a*y)=1 := by
  linear_combination (t*c+z*y)*h+k

theorem sdro_aspect (s h r a : ℝ) (hr : 0<r) (ha : 0<a) (hh : 0<h) :
    (s/r)/(h/a)=(s/h)*a/r := by field_simp

theorem sdro_height (s h r a x i c y : ℝ)
    (hs : 0<s) (ha : 0<a) (hh : 0<h) (hx : x=i*c+r*y) :
    a*y/((s/r)/(h/a))=x/(s/h)-i*c/(s/h) := by
  rw [hx]
  field_simp
  ring

theorem sdro_four (t s h r a v : ℝ)
    (hr : 0<r) (ha : 0<a) :
    r*(t^2*(v*a/r)+(s/r)^4)*(s/r*(h/a))^2 =
      (t^2*v/a+s^4/(r^3*a^2))*(s*h/r)^2 := by field_simp

theorem sdro_row (t s v d r : ℝ)
    (hd : 1≤d) (hr : d≤r) :
    (t/d)^2*v+s^4/r^3 ≤ (t^2*v+s^4)/d^2 := by
  have hd0 : 0<d := by linarith
  have hr0 : 0<r := by linarith
  have h₁ : d^2 ≤ r^2 := by nlinarith
  have h₂ : d^2 ≤ r^3 := by nlinarith [mul_le_mul_of_nonneg_left (show 1≤r by linarith) (sq_nonneg r)]
  have h₃ := mul_le_mul_of_nonneg_left h₂ (show 0≤s^4 by positivity)
  field_simp
  linarith

theorem sdro_box (x y u : ℝ) (h : |x| ≤ |u|+|y|) :
    x^2 ≤ 2*(u^2+y^2) := by
  have h2 : |x|^2 ≤ (|u|+|y|)^2 := by nlinarith [abs_nonneg x]
  nlinarith [sq_nonneg (|u|-|y|),sq_abs x,sq_abs u,sq_abs y]

end GoldbachCollab.MajorBridge
end
