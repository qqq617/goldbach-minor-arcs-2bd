import MixedInverse

/-! Continuous inequalities used in note 344. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

variable {x p e q f h r y z g l : ℝ}

def mixedShortData (x p e q f h r y : ℝ) : Prop :=
  0.13835 ≤ x ∧ x ≤ 0.14 ∧ p ≤ 0.5 ∧ e ≤ 0.0625 ∧
  q=p+e ∧ 0.545 ≤ q ∧ f=x-e ∧ h=x+p+q-1 ∧ r=2*x-h ∧ y=7*x+e-1

theorem mixed_short_base (a : mixedShortData x p e q f h r y) :
    0.4825 ≤ p ∧ 0.045 ≤ e ∧ q ≤ 0.5625 ∧ 0.07585 ≤ f ∧ f ≤ 0.095 ∧
    0.16585 ≤ h ∧ h ≤ 0.2025 ∧ x/2 ≤ r ∧ r ≤ x-0.0275 ∧ 0.01345 ≤ y ∧
    f ≤ r ∧ 2*h-p ≤ -0.095 ∧ (7/32)*(h+2*x)-h ≤ -0.069 ∧
    f+(7/32)*(h+2*x)-h-(2-2*q-6*x) ≤ -0.054 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem mixed_short_shared (a : mixedShortData x p e q f h r y)
    (hg : 0 ≤ g) (ht : g ≤ f) :
    3*x+q-1+7/64*f ≤ -0.009 ∧
    3*x+q-1+7/64-x+(h-x)/2+7/64*(f-g) ≤ -0.0083 ∧
    3*x+q-1+7/64+g-2*x+h/2+7/64*(f-g) ≤ -0.0093 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem mixed_short_break (a : mixedShortData x p e q f h r y)
    (hl : l=f/2-max 0 (r-4*x/7)) :
    0.0061 ≤ l ∧ l ≤ x/2 ∧ r+l ≤ x-0.012 ∧
    f-l-(2-2*q-6*x)=max (6.5*x+2*p+1.5*e-2) (97*x/14+e/2-1) := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := a
  rcases le_total (0:ℝ) (r-4*x/7) with k|k
  · rw [max_eq_right k] at hl
    rw [max_eq_right (show 6.5*x+2*p+1.5*e-2 ≤ 97*x/14+e/2-1 by linarith)]
    repeat' apply And.intro
    all_goals linarith
  · rw [max_eq_left k] at hl
    rw [max_eq_left (show 97*x/14+e/2-1 ≤ 6.5*x+2*p+1.5*e-2 by linarith)]
    repeat' apply And.intro
    all_goals linarith

theorem mixed_short_transfer (hg : g ≤ f) (hl : l=f/2-max 0 (r-4*x/7)) :
    (7/32)*(f-g)+g/2+max 0 (r-4*x/7) ≤ f-l := by linarith

theorem mixed_short_first (a : mixedShortData x p e q f h r y)
    (hm : f-l-(2-2*q-6*x) ≤ -0.00028) :
    7/32*max 0 (z-y)+f-max z l-(2-2*q-6*x) ≤ -0.00021875 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := a
  have h₁ := le_max_left z l
  have h₂ := le_max_right z l
  rcases le_total (0:ℝ) (z-y) with k|k
  · rw [max_eq_right k]
    linarith
  · rw [max_eq_left k]
    linarith

theorem mixed_short_second (a : mixedShortData x p e q f h r y) :
    7/32*max 0 (z-y)+f+min (r-x) (h-2*z)-(2-2*q-6*x) ≤ -0.0003125 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := a
  have h₁ := min_le_left (r-x) (h-2*z)
  have h₂ := min_le_right (r-x) (h-2*z)
  rcases le_total (0:ℝ) (z-y) with k|k
  · rw [max_eq_right k]
    linarith
  · rw [max_eq_left k]
    linarith

theorem mixed_short_uniform (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hx : x ≤ 0.13938) :
    max (6.5*x+2*p+1.5*e-2) (97*x/14+e/2-1) ≤ -0.00028 := by
  apply max_le <;> linarith

theorem mixed_short_lower (hx : x ≤ 0.13938) (hq : q ≤ 0.545) :
    6*x+2*q+7/96 ≤ 1.9992 := by linarith

end GoldbachCollab.MajorBridge
end
