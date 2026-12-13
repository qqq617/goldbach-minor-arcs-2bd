import BalancedProjection

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Primitive pairs and four distinct labels, 405. -/

set_option maxHeartbeats 2400000

theorem primitive_line_determinant (u v b c s z : ℤ)
    (h₁ : s ∣ v+u*z) (h₂ : s ∣ b+c*z) :
    s ∣ v*c-b*u := by
  obtain ⟨i,hi⟩ := h₁
  obtain ⟨j,hj⟩ := h₂
  refine ⟨i*c-j*u, ?_⟩
  linear_combination c*hi - u*hj

theorem primitive_line_exact_zero (u v s z t : ℤ)
    (h₁ : v+u*z = 0) (h₂ : s ∣ v+u*t)
    (r b : ℤ) (hr : r*(t-z) = 1+s*b) :
    s ∣ u := by
  obtain ⟨j,hj⟩ := h₂
  refine ⟨r*j-u*b, ?_⟩
  linear_combination r*hj - r*h₁ - u*hr

theorem primitive_line_unique (c b s z t : ℤ)
    (h₁ : s ∣ b+c*z) (h₂ : s ∣ b+c*t)
    (r a : ℤ) (hr : r*c = 1+s*a) :
    s ∣ z-t := by
  obtain ⟨j,hj⟩ := h₁
  obtain ⟨k,hk⟩ := h₂
  refine ⟨r*(j-k)-a*(z-t), ?_⟩
  linear_combination r*hj - r*hk - (z-t)*hr

theorem primitive_count_loss (l B : ℝ) (hl : 0 < l) (hB : 0 ≤ B) :
    min l (B/l) ≤ Real.sqrt B := by
  rcases le_total l (Real.sqrt B) with h|h
  · exact (min_le_left _ _).trans h
  · apply (min_le_right _ _).trans
    rw [div_le_iff₀ hl]
    calc
      B = Real.sqrt B * Real.sqrt B := (Real.mul_self_sqrt hB).symm
      _ ≤ _ := mul_le_mul_of_nonneg_left h (Real.sqrt_nonneg _)

theorem primitive_comparison_identity (x h a j d : ℝ) :
    (4-d+j)*h+(d-j)*(x-a)+j*(x-h)+(j*x-(j-1)*a)-j*x =
      4*x-3*a+(4-d)*(h+a-x) := by ring

theorem primitive_comparison_sizes {x h k : ℝ}
    (hx : 0.22999 ≤ x) (hx' : x ≤ 0.23001)
    (hh : 0.16494 ≤ h) (hh' : h ≤ 0.16503) (hk : 0.6017 ≤ k) :
    h+0.0395 < x ∧ 2*(x-h-0.0395) < 0.052 ∧
    x-k ≤ -0.0649 ∧ 2*x-k ≤ -0.0649 ∧ h-x ≤ -0.0649 ∧
    1.5*x+0.0395-k ≤ -0.0649 ∧ 2*x+1.5*0.0395-k ≤ -0.0649 := by
  repeat' apply And.intro
  all_goals linarith

theorem primitive_full_period {x y z w p e q f h : ℝ}
    (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    2*x+2*h-0.0395-4*(x-f) < -0.0092 ∧
    0.6017 < x+w+e-(f-0.0395) ∧ x+w+e < 0.603 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
