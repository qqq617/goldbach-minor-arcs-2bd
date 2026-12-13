import PrimitiveFourth

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Absorption and scale tests for 406. -/

set_option maxHeartbeats 2100000

theorem distinct_fourth_absorb {X V U : ℝ}
    (hl : X^2 ≤ U+10*V*X+10*V^2)
    (hu : U ≤ X^2+10*V*X+13*V^2) :
    X^2 ≤ 2*U+120*V^2 ∧ |U| ≤ 2*X^2+63*V^2 := by
  have ht := sq_nonneg (X-10*V)
  constructor
  · linarith
  rw [abs_le]
  constructor <;> linarith [sq_nonneg X, sq_nonneg V]

theorem distinct_single_pair (v z : ℝ) :
    8*v^3*z ≤ 4*v^4+4*v^2*z^2 := by
  linarith [sq_nonneg (v^2-v*z)]

theorem distinct_power_cost (C D S F : ℝ)
    (h : C = D*S) (hF : 0 < F) :
    (F*C*D)^3*(C*D*S^4/F^3) = (C^2)^4 := by
  have hf : F^3 ≠ 0 := ne_of_gt (pow_pos hF _)
  rw [← mul_div_assoc, div_eq_iff hf, h]
  ring

theorem distinct_primitive_phase (r k c n x a : ℤ) (hc : c = k*n)
    (hr : r = k*a) : c*(a*x) = n*(r*x) := by
  rw [hc, hr]
  ring

theorem distinct_mark_reduction (s t u v h₁ h₂ h₃ h₄ : ℤ) :
    h₁*(t*u*v)-h₂*(s*u*v)+h₃*(s*t*v)-h₄*(s*t*u)
      = h₁*(t*u*v) + s*(-h₂*u*v+h₃*t*v-h₄*t*u) := by ring

variable {x y z w p e q f h : ℝ}

theorem distinct_spectral_baseline (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    f+h+x/2-w-e = q+f+1.5*x-1 ∧
    0 < (1+f)/2-2*x ∧ 2*(7/64)*(x+h) < h ∧
    q+f+1.5*x-1+(7/64)*(f-0.0395)+(7/128)*(1+f)+
      ((1+f)/2-2*x)/4 < 0.020 ∧
    f+h/2-x < -0.107 ∧ 2*f+h-x < 0.0152 ∧ f+2*h-(q+f) < 0 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

theorem distinct_marks_target (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    4*f+2*h-2*x-0.0395 < -0.0092 ∧
    2*f+2*h-2*x+0.020 < -0.029 ∧
    0.009+4*f+2*h-2*x-0.0395 < -0.0002 ∧
    0.6017 < q+0.0395 ∧ q+f < 0.603 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
