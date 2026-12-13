import CommonDenominator

/-! Scale checks for notes 351–353. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

variable {x y z t u w p e q l r n f h s E b k : ℝ}

def signedRightData (x n q r s f h E : ℝ) : Prop :=
  0.13938 ≤ x ∧ 2*x+0.2495 ≤ n ∧ 3*x+n ≤ 1 ∧
  0.5495 ≤ q ∧ q ≤ 0.5625 ∧ n ≤ q+0.00021 ∧
  0.0515 ≤ r ∧ r ≤ 0.0625 ∧ 1.5993 ≤ 2.6*(n-2*x)+2*q-3*r ∧
  0.0303 ≤ f ∧ f=n-q+r ∧ s=x+2*r ∧ h=2*q+f-1 ∧ E=q+f/2+3*s/2-1

theorem signed_right_data (a : twoRightData x y z t u w p e q l r n f h s E)
    (hx : 0.13938 ≤ x) (ha : 0.0515 ≤ r) (hb : r ≤ 0.0625)
    (hw : 0.265 ≤ w ∨ 1.5993 ≤ 2.6*w+2*p-e) :
    signedRightData x n q r s f h E := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  unfold signedRightData
  repeat' apply And.intro
  all_goals first | linarith | rcases hw with _ | _ <;> linarith

theorem signed_right_sizes (a : signedRightData x n q r s f h E) :
    s/7-(s-h) ≤ -0.031 ∧ s-2*h ≤ -0.0208 ∧
    f+h-s ≤ -0.0139 ∧ h-s+r ≤ -0.0141 ∧ 4*f-s ≤ -0.0135 ∧
    7/32*(h+s)-h ≤ -0.0497 ∧ E ≤ 0 ∧ f+2*r-s ≤ -0.0766 ∧ f ≤ r+0.00021 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

def signedBase (s E : ℝ) : ℝ := E+max 0 (0.25-s)
def signedShared (s E r : ℝ) : ℝ := E-3*r/2+max 0 (0.25-s+r/2)
def signedLong (s E f h : ℝ) : ℝ := signedBase s E+f/4+max 0 (s-h-2*s/7)/2

theorem signed_right_aux (a : signedRightData x n q r s f h E) :
    signedBase s E+(f-h)/2+7/64*(h+s) ≤ -0.0101 ∧
    signedBase s E+7/64*s-(1/2-7/64)*(s-h) ≤ -0.0028 ∧
    signedBase s E+f/2-(1/2-7/64)*(s-h) ≤ -0.00108 ∧
    signedBase s E+f/4+(s-2*h)/4 ≤ -0.0065 ∧
    signedBase s E+f/4-r/2 ≤ -0.0155 ∧
    signedBase s E+f/4+(s-h)/2-r ≤ -0.00074 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  unfold signedBase
  rcases max_choice 0 (0.25-s) with hh|hh <;> rw [hh] <;>
    repeat' apply And.intro
  all_goals linarith

theorem signed_right_shared (a : signedRightData x n q r s f h E) :
    signedShared s E r ≤ signedBase s E-r ∧
    signedShared s E r+(2*f+r)/4 ≤ -0.0362 ∧
    signedShared s E r+(2*f+r)/4+(2*(s-h)-r)/4 ≤ -0.0081 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  unfold signedShared signedBase
  have h₁ := le_max_left (0:ℝ) (0.25-s)
  have h₂ := le_max_right (0:ℝ) (0.25-s)
  rcases max_choice 0 (0.25-s+r/2) with hh|hh <;> rw [hh] <;>
    repeat' apply And.intro
  all_goals linarith

theorem signed_right_window (a : signedRightData x n q r s f h E) (hr : r ≤ 0.05625) :
    signedLong s E f h ≤ -0.00019 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  unfold signedLong signedBase
  rcases max_choice 0 (0.25-s) with ha|ha <;>
    rcases max_choice 0 (s-h-2*s/7) with hb|hb <;> rw [ha,hb] <;> linarith

theorem signed_right_axis {D d j a v : ℝ}
    (hd : d ≤ D) (h₀ : d ≤ s-a) (hj : 0 ≤ j) (hv : 0 ≤ v) :
    7/64*j+(2*d+4*(7/64)*(s-a-d)-2*h-2*(j+v)-D)/4 ≤ (s-a-2*h)/4 := by
  linarith

theorem signed_right_short {d t₀ a v f₀ : ℝ}
    (hd : 0 ≤ d) (ha : 0 ≤ a) (hv : 0 ≤ v)
    (ht : 0 ≤ t₀) (ht' : t₀ ≤ s-a-d)
    (hg : f₀ ≤ f) :
    (-(s-h)-d-2*v)/2+7/64*(s+(s-h)-a+v-d-t₀) ≤
      7/64*s-(1/2-7/64)*(s-h) ∧
    (-(s-h)-d-2*v+f₀+t₀-(s-a))/2+7/64*(s+(s-h)-a+v-d-t₀) ≤
      f/2-(1/2-7/64)*(s-h) := by
  constructor <;> linarith

theorem signed_right_raw {d a v g : ℝ}
    (hv : 0 ≤ v) (hg : g ≤ 0) :
    (1/2-7/64)*g-(d+v)/2 ≤ -d/2 ∧
    (1/2-7/64)*g-(d+v)/2+(2*(s+(s-h)-a+v-d+g)-(2*s-a))/4
       ≤ (s-h)/2-a/4-d := by
  constructor <;> linarith

theorem signed_right_shortening {d a v g : ℝ}
    (hd : 0 ≤ d) (ha : 0 ≤ a) (hv : 0 ≤ v) (hg : g ≤ 0) :
    (1/2-7/64)*g-(d+v)/2+(-g-a-d-v)/4 ≤ -d/2 := by
  linarith

theorem signed_right_unit {v g : ℝ} (hv : 0 ≤ v) (hg : g ≤ 0) :
    (1/2-7/64)*g-v/2+2*v/4 ≤ 0 ∧
    (1/2-7/64)*g-v/2+(3*s/7+2*(v+s-h)-s)/4 ≤ (s-h-2*s/7)/2 ∧
    (1/2-7/64)*g-v/2+(-g-v)/4 ≤ 0 := by
  repeat' apply And.intro
  all_goals linarith

theorem signed_right_full_fourth {N D d t₀ R : ℝ}
    (hd : 0 ≤ d) (hD : d ≤ D) (hr : 2*R ≤ s)
    (hT : s ≤ t₀)
    (ha : N ≤ R) (hc : N ≤ max 0 (s+D-d-t₀)+max 0 (R+d-s)) :
    2*N-D ≤ max 0 (s+R-t₀) ∧ N ≤ D := by
  have hm := le_max_left (0:ℝ) (s+R-t₀)
  have hn := le_max_right (0:ℝ) (s+R-t₀)
  rcases max_choice 0 (s+D-d-t₀) with h₁|h₁ <;>
    rcases max_choice 0 (R+d-s) with h₂|h₂ <;>
    rw [h₁,h₂] at hc <;> constructor <;> linarith

end GoldbachCollab.MajorBridge
end
