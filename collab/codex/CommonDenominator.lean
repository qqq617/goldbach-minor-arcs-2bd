import TwoRight

/-! Integer and scale inequalities for note 352. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem common_inverse_denominator {v r t k l g h : ℤ}
    (hk : k*g=v*r) (hl : l*h=v*t) (a b j : ℤ) :
    k*(g*t)=v*r*t ∧ l*(h*r)=v*r*t ∧
    (a*l-b*k-j*k*l)*(v*r*t)=(a*g*t-b*h*r-j*v*r*t)*k*l := by
  refine ⟨by rw [← mul_assoc, hk], by rw [← mul_assoc, hl]; ring, ?_⟩
  linear_combination -a*l*t*hk + b*k*r*hl

theorem common_inverse_spacing {v r t k l g h a b j : ℤ}
    (hk : k*g=v*r) (hl : l*h=v*t) (hn : v*r*t ≠ 0)
    (hf : a*l-b*k-j*k*l ≠ 0) :
    1 ≤ a*g*t-b*h*r-j*v*r*t ∨ a*g*t-b*h*r-j*v*r*t ≤ -1 := by
  have ht := (common_inverse_denominator hk hl a b j).2.2
  have hx : a*g*t-b*h*r-j*v*r*t ≠ 0 := by
    intro he
    rw [he, zero_mul, zero_mul] at ht
    exact mul_ne_zero hf hn ht
  omega

variable {s r x y w l d b u v : ℝ}

def commonFourthData (s r x y w l d b : ℝ) : Prop :=
  0 ≤ s ∧ s/7 ≤ r ∧ 2*r ≤ s ∧ r ≤ x ∧ x ≤ s ∧
  0 ≤ b ∧ b ≤ d ∧ d ≤ r ∧ s ≤ y ∧ y+d ≤ s+x ∧
  s+2*(x-r) ≤ w ∧ 3*s/7+2*x ≤ w ∧ l=2*y-s-w ∧ 0 ≤ l

theorem common_fourth_sizes (a : commonFourthData s r x y w l d b) :
    l ≤ 2*r-2*d ∧ l ≤ 4*s/7-2*d ∧ d ≤ 2*s/7 ∧
    l+r ≤ w-b ∧ l+x ≤ w-b ∧ l+2*x-r ≤ w-b ∧
    8*s/7+3*x ≤ 2*w ∧ 9*s/7+6*x ≤ 3*w ∧ l+2*x ≤ s/7+w-2*d ∧
    l+x-y ≤ 0 ∧ 2*l+2*b ≤ 2*w := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem common_fourth_large (a : commonFourthData s r x y w l d b) (hu : 2*s/7 ≤ u) :
    l ≤ 2*u ∧ l+r ≤ w-b := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  constructor <;> linarith

theorem common_fourth_middle (a : commonFourthData s r x y w l d b)
    (hu : s/7 ≤ u) (hv : u ≤ 2*s/7) :
    l+2*x-u-(w-b) ≤ -d ∧
    l+2*x+s-y-(w-b) ≤ -s/7 ∧
    y+x+r-s-w-2*u ≤ -d ∧
    x+r-w-u ≤ -3*s/7-u ∧ d+u+r-s ≤ d ∧
    d+u+r-s ≤ s/7 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem common_fourth_middle_full (a : commonFourthData s r x y w l d b)
    (hu : s/7 ≤ u) (hv : u ≤ 2*s/7) :
    l+2*x-u-(w-b)+max 0 (s+u-y)+max 0 (d+u+r-s) ≤ 0 ∧
    l+2*x-u-(w-b)+max 0 (s+u-y)+max 0 (d+u+r-s)+
                    (r+w-b-x-y-u) ≤ 0 := by
  obtain ⟨_,_,_,_,_,_⟩ := common_fourth_middle a hu hv
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  rcases max_choice 0 (s+u-y) with h₁|h₁ <;>
    rcases max_choice 0 (d+u+r-s) with h₂|h₂ <;>
    rw [h₁,h₂] <;> constructor <;> linarith

theorem common_fourth_small (a : commonFourthData s r x y w l d b)
    (hu : u ≤ s/7) :
    2*x+2*r-s-w ≤ 0 ∧ l+3*x+r+u-y ≤ w-b ∧
    l+4*x+2*u ≤ 2*(w-b) ∧
    (s/14 ≤ x-r → l+2*r ≤ w-b) ∧
    (x-r ≤ s/14 → 2*x+y-r-s ≤ w) := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals first | linarith | intro; linarith

theorem common_fourth_short {D T n : ℝ}
    (hd : 0 ≤ d) (hD : d ≤ D) (hr : 2*r ≤ s) (hx : r ≤ x)
    (hT : T ≤ s+x) (hS : s ≤ T)
    (ha : n ≤ r) (hc : n ≤ max 0 (s+D-d-T)+max 0 (r+d-s)) :
    2*n-D ≤ max 0 (s+r-T) ∧ T+n-D-s ≤ max (x-r) (T-D-s) := by
  have hu := le_max_left (0:ℝ) (s+r-T)
  have hv := le_max_right (0:ℝ) (s+r-T)
  have hw := le_max_left (x-r) (T-D-s)
  have hz := le_max_right (x-r) (T-D-s)
  rcases max_choice 0 (s+D-d-T) with h₁|h₁ <;>
    rcases max_choice 0 (r+d-s) with h₂|h₂ <;>
    rw [h₁,h₂] at hc <;> constructor <;> linarith

theorem common_fourth_scaled (hr : 2*r ≤ s) (h₁ : r ≤ d) (h₂ : d ≤ x) :
    max 0 (r+d-s)+max 0 (x-d) ≤ x-r := by
  rcases max_choice 0 (r+d-s) with h₃|h₃ <;>
    rcases max_choice 0 (x-d) with h₄|h₄ <;> rw [h₃,h₄] <;> linarith

end GoldbachCollab.MajorBridge
end
