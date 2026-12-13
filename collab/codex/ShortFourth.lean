import RaisedFourth

/-! Continuous parameter inequalities in note 340. -/

noncomputable section
namespace GoldbachCollab.MajorBridge

variable {x p e q f h r z y t : ℝ}

def shortFourthData (x p e q f h r z y : ℝ) : Prop :=
  0.13392 ≤ x ∧ p ≤ 0.5 ∧ e ≤ 0.0625 ∧ 0.547 ≤ q ∧ q=p+e ∧
    7*x+e/2 ≤ 0.9997 ∧ f=x-e ∧ h=x+p+q-1 ∧ r=2*x-h ∧
    z=2*p+e/2-1 ∧ y=8*x-1-f

theorem short_fourth_ranges (a : shortFourthData x p e q f h r z y) :
    0.047 ≤ e ∧ 0.4845 ≤ p ∧ x ≤ 0.13946 ∧
    0.07142 ≤ f ∧ f ≤ 0.09246 ∧ 0.1654 ≤ h ∧ h ≤ 0.201 ∧
    x/2 ≤ r ∧ r ≤ x-0.0315 ∧ f ≤ r ∧ 0.0002 ≤ z ∧ z ≤ 0.03125 ∧
    z ≤ x/2 ∧ r+z=x-e/2 ∧ f+h ≤ 2*x ∧ 2*h-p ≤ -0.098 ∧
    f-z=f/2+r-x/2 ∧ 2*r-x=f-2*z ∧ z ≤ e/2 ∧
    3*x+q-1+(7/64)*f ≤ -0.008 := by
  rcases a with ⟨_, _, _, _, _, _, _, _, _, _, _⟩
  repeat' apply And.intro
  all_goals linarith

theorem short_fourth_shared (a : shortFourthData x p e q f h r z y)
    (hg : 0 ≤ t) (ht : t ≤ f) :
    3*x+q-1+7/64-x+(h-x)/2+(7/64)*(f-t) ≤ -0.0118 ∧
    3*x+q-1+7/64+t-2*x+h/2+(7/64)*(f-t) ≤ -0.0135 := by
  rcases a with ⟨_, _, _, _, _, _, _, _, _, _, _⟩
  constructor <;> linarith

theorem short_fourth_small (a : shortFourthData x p e q f h r z y) :
    f+(7/32)*(h+2*x)-h+max 0 (-y)/2 - (2-2*q-6*x) ≤ -0.061 := by
  rcases a with ⟨_, _, _, _, _, _, _, _, _, _, _⟩
  rcases le_total (0:ℝ) (-y) with l|l
  · rw [max_eq_right l]
    linarith
  · rw [max_eq_left l]
    linarith

theorem short_fourth_mix {g : ℝ} (a : shortFourthData x p e q f h r z y)
    (hg : g ≤ f) :
    (g ≤ 2*r-x → (7/32)*(f-g)+g ≤ f-z) ∧
    (2*r-x ≤ g → (7/32)*(f-g)+max 0 (max (g/2+r-x/2) (2*r-x)) ≤ f-z) := by
  rcases a with ⟨_, _, _, _, _, _, _, _, _, _, _⟩
  constructor
  · intro h₀
    linarith
  · intro h₀
    have h₁ : 2*r-x ≤ g/2+r-x/2 := by linarith
    have h₂ : 0 ≤ g/2+r-x/2 := by linarith
    rw [max_eq_left h₁, max_eq_right h₂]
    linarith

theorem short_fourth_first (a : shortFourthData x p e q f h r z y) (b : ℝ) :
    max 0 (-y)/2+(7/32)*max 0 (b-max 0 y)+f-max b z-(2-2*q-6*x)
       ≤ -0.00023 := by
  rcases a with ⟨_, _, _, _, _, _, _, _, _, _, _⟩
  have hb := le_max_left b z
  have hz := le_max_right b z
  have hy := le_max_right (0:ℝ) y
  have h₀ := le_max_left (0:ℝ) y
  rcases le_total (0:ℝ) (-y) with l|l
  · rw [max_eq_right l]
    rcases le_total (0:ℝ) (b-max 0 y) with k|k
    · rw [max_eq_right k]
      linarith
    · rw [max_eq_left k]
      linarith
  · rw [max_eq_left l]
    rcases le_total (0:ℝ) (b-max 0 y) with k|k
    · rw [max_eq_right k]
      linarith
    · rw [max_eq_left k]
      linarith

theorem short_fourth_second (a : shortFourthData x p e q f h r z y) (b : ℝ) :
    max 0 (-y)/2+(7/32)*max 0 (b-max 0 y)+f+min (r-x) (h-2*b)-(2-2*q-6*x)
       ≤ -0.0033 := by
  rcases a with ⟨_, _, _, _, _, _, _, _, _, _, _⟩
  have hb := min_le_left (r-x) (h-2*b)
  have hz := min_le_right (r-x) (h-2*b)
  have hy := le_max_right (0:ℝ) y
  have h₀ := le_max_left (0:ℝ) y
  rcases le_total (0:ℝ) (-y) with l|l
  · rw [max_eq_right l]
    rcases le_total (0:ℝ) (b-max 0 y) with k|k
    · rw [max_eq_right k]
      linarith
    · rw [max_eq_left k]
      linarith
  · rw [max_eq_left l]
    rcases le_total (0:ℝ) (b-max 0 y) with k|k
    · rw [max_eq_right k]
      linarith
    · rw [max_eq_left k]
      linarith

theorem short_fourth_early (hx : x ≤ 0.13835) (hq : q ≤ 0.547) :
    2*q+6*x+7/96 ≤ 1.9997 := by
  linarith

theorem short_fourth_uniform (hx : x ≤ 0.13835) (he : e ≤ 0.0625) :
    7*x+e/2 ≤ 0.9997 := by
  linarith

theorem short_fourth_final (hx : x < 0.13763) (he : e ≤ 0.0625)
    (hq : 0.5505 < q) :
    7*x+e/2 < 0.9947 ∧ 0.547 ≤ q := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
