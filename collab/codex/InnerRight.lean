import TwoRight

/-! Scale checks for notes 348–350. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

variable {x y z t u w p e q l r n f h s E b k : ℝ}

def innerRightData (x n q r s f h E : ℝ) : Prop :=
  0.13938 ≤ x ∧ 2*x+0.2495 ≤ n ∧ 3*x+n ≤ 1 ∧
  0.5495 ≤ q ∧ q ≤ 0.5625 ∧ n ≤ q+0.00021 ∧
  0.037 ≤ r ∧ r ≤ 0.0515 ∧ 1.5993 ≤ 2.6*(n-2*x)+2*q-3*r ∧
  0.0303 ≤ f ∧ f=n-q+r ∧ s=x+2*r ∧ h=2*q+f-1 ∧ E=q+f/2+3*s/2-1

theorem inner_right_data (a : twoRightData x y z t u w p e q l r n f h s E)
    (hx : 0.13938 ≤ x) (ha : 0.037 ≤ r) (hb : r ≤ 0.0515)
    (hw : 0.265 ≤ w ∨ 1.5993 ≤ 2.6*w+2*p-e) :
    innerRightData x n q r s f h E := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  unfold innerRightData
  repeat' apply And.intro
  all_goals first | linarith | rcases hw with _ | _ <;> linarith

theorem inner_right_size (a : innerRightData x n q r s f h E) :
    f ≤ r+0.00021 ∧ 4*f-s ≤ -0.0355 ∧ s-2*h ≤ -0.0183 ∧
    f+h-s ≤ -0.0139 ∧ h-s+r ≤ -0.0141 ∧ 0.1293 ≤ h ∧
    7/32*(h+s)-h ≤ -0.04 ∧ E ≤ -0.03849 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem inner_right_shared (a : innerRightData x n q r s f h E) :
    E-3*r/2+7/128+max 0 (0.5-2*s+r)/4+(2*f+r)/4 ≤ -0.0088 ∧
    max 0 (f+x+r-s)/2 ≤ 0.000105 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  constructor
  · rcases le_total (0:ℝ) (0.5-2*s+r) with hh|hh
    · rw [max_eq_right hh]
      linarith
    · rw [max_eq_left hh]
      linarith
  · rcases le_total (0:ℝ) (f+x+r-s) with hh|hh
    · rw [max_eq_right hh]
      linarith
    · rw [max_eq_left hh]
      linarith

def innerBase (s E : ℝ) : ℝ := E+max 0 (0.25-s)

theorem inner_right_branches (a : innerRightData x n q r s f h E) :
    innerBase s E+f/2 ≤ -0.0114 ∧
    innerBase s E+f/2+7/64*s-(1/2-7/64)*(s-h) ≤ -0.0123 ∧
    innerBase s E+7/64*(2*h-s)+(f+s-h-2*r)/2 ≤ -0.0143 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  unfold innerBase
  rcases le_total (0:ℝ) (0.25-s) with hh|hh
  · rw [max_eq_right hh]
    repeat' apply And.intro
    all_goals linarith
  · rw [max_eq_left hh]
    repeat' apply And.intro
    all_goals linarith

def innerCost (s f E : ℝ) : ℝ := innerBase s E+f/4

theorem inner_right_peaks (a : innerRightData x n q r s f h E) :
    innerCost s f E+7/64*h/2 ≤ -0.0146 ∧
    innerCost s f E+7/64*h/2+57/64*((3*s-4*h)/8) ≤ -0.0067 ∧
    innerCost s f E+h/2-57/64*(h-2*s/5) ≤ -0.00116 ∧
    innerCost s f E+h/2-57/64*(2*h-s) ≤ -0.002 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  unfold innerCost innerBase
  rcases le_total (0:ℝ) (0.25-s) with hh|hh
  · rw [max_eq_right hh]
    repeat' apply And.intro
    all_goals linarith
  · rw [max_eq_left hh]
    repeat' apply And.intro
    all_goals linarith

theorem inner_right_long_choice (a : innerRightData x n q r s f h E) (hk : 0 ≤ k)
    (hraw : b ≤ max (max (-k/2) ((s-2*h-k)/4)) (h/2-k))
    (hlong : k ≤ 2*h-s → b ≤ max (max 0 ((3*s-4*h)/8)) ((2*s-3*h+k)/4)) :
    innerCost s f E+7/64*k+b ≤ -0.00116 := by
  obtain ⟨p₀,p₁,p₂,p₃⟩ := inner_right_peaks a
  obtain ⟨_,_,h₀,_,_,h₁,_,_⟩ := inner_right_size a
  rcases le_max_iff.mp hraw with ha|ha
  · rcases le_max_iff.mp ha with hb|hb <;> linarith
  · rcases le_total k (2*h-s) with hcap|hcap
    · rcases le_max_iff.mp (hlong hcap) with hb|hb
      · rcases le_max_iff.mp hb with hc|hc <;> linarith
      · linarith
    · linarith

theorem inner_right_transform {a v d : ℝ}
    (ha : a ≤ 0) (hv : 0 ≤ v) (hd : 0 ≤ d)
    (hβ : k=v+d) :
    7/64*d+(1-2*7/64)*a/2-k/2 ≤ 7/64*k-k/2 ∧
    7/64*d+(1-2*7/64)*a/2-k/2+(-a-k)/4 ≤ 7/64*k-k/2 ∧
    7/64*d+(1-2*7/64)*a/2-k/2+(2*k)/4 ≤ 7/64*k ∧
    7/64*d+(1-2*7/64)*a/2-k/2+(s/2+2*(s-h+k)-s)/4 ≤
      7/64*k+(3*s-4*h)/8 ∧
    7/64*d+(1-2*7/64)*a/2-k/2+(3*(s-h+k)-s)/4 ≤
      7/64*k+(2*s-3*h+k)/4 := by
  repeat' apply And.intro
  all_goals linarith

theorem inner_right_fourth_scale {w₀ y₀ d₀ r₀ x₀ : ℝ}
    (hy : y₀ ≤ s+x₀-d₀) (hd : 0 ≤ d₀)
    (hw₁ : s+2*(x₀-r₀) ≤ w₀)
    (hw₂ : s/2+2*x₀ ≤ w₀) (hw₃ : 3*x₀ ≤ w₀) (hr : 0 ≤ r₀) :
    2*y₀-s-w₀ ≤ 2*r₀-2*d₀ ∧ 2*y₀-s-w₀ ≤ s/2-2*d₀ ∧
    2*y₀-s-w₀ ≤ s-x₀-2*d₀ ∧ 2*y₀-s-w₀+2*x₀ ≤ w₀-2*d₀ ∧
    2*y₀-s-w₀+4*x₀-s ≤ w₀-2*d₀ ∧
    2*y₀-s-w₀+2*x₀-y₀-r₀ ≤ 0 := by
  repeat' apply And.intro
  all_goals linarith

theorem inner_right_short_scale {r₀ d D T : ℝ}
    (hd : 0 ≤ d) (hD : d ≤ D) (hr : 2*r₀ ≤ s)
    (hT : T+r₀ ≤ 2*s) (hS : s ≤ T)
    (ha : b ≤ r₀) (hc : b ≤ max 0 (s+D-d-T)+max 0 (r₀+d-s)) :
    2*b-D ≤ max 0 (s+r₀-T) ∧ T+b-D-s ≤ max 0 (T-D-s) := by
  have hu := le_max_left (0:ℝ) (s+r₀-T)
  have hv := le_max_right (0:ℝ) (s+r₀-T)
  have hw := le_max_left (0:ℝ) (T-D-s)
  have hx := le_max_right (0:ℝ) (T-D-s)
  rcases max_choice 0 (s+D-d-T) with h₁|h₁ <;>
    rcases max_choice 0 (r₀+d-s) with h₂|h₂ <;>
    rw [h₁,h₂] at hc <;> constructor <;> linarith

theorem inner_right_period_poles {d g a m c c₁ c₂ b₁ b₂ : ℝ}
    (ha : m ≤ a) (h₁ : c₁ ≤ b₁) (h₂ : c₂ ≤ b₂)
    (hc₁ : d+c₁+m ≤ g) (hc₂ : d+c₂+m ≤ g)
    (hc : c ≤ 2*d) :
    c+2*d+2*c₁+2*c₂+4*m-4*g-b₁-b₂-4*a ≤
        2*d-2*g+2*m-4*a ∧ 2*m-4*a ≤ -2*a := by
  constructor <;> linarith

theorem inner_right_raw {D G : ℝ} (hD : 0 ≤ D) (hg : D ≤ G)
    (h₁ : b ≤ max (-k) (D-h)) (h₂ : b ≤ s-h-k) :
    2*b-G ≤ max (-2*k) (s-2*h-k) ∧
      2*b+2*h-2*k-2*D ≤ max (-2*k) (2*h-4*k) := by
  have l₁ := le_max_left (-2*k) (s-2*h-k)
  have r₁ := le_max_right (-2*k) (s-2*h-k)
  have l₂ := le_max_left (-2*k) (2*h-4*k)
  have r₂ := le_max_right (-2*k) (2*h-4*k)
  rcases le_max_iff.mp h₁ with a|a <;> constructor <;> linarith

theorem inner_right_shift {c g W v j z i β a b' k' : ℤ}
    (hd : b' = c*i+g*z) (hb : W*β=i-g*a)
    (hv : W=v*k') :
    b'=g*(z+c*a)+c*W*β ∧
    j*b'=g*j*(z+c*a)+c*W*(j*β) ∧
    b'-g*(z+c*a)=c*v*(k'*β) := by
  have H : b'=g*(z+c*a)+c*W*β := by
    linear_combination hd - c*hb
  refine ⟨H, ?_, ?_⟩
  · rw [H]
    ring
  · rw [H, hv]
    ring

end GoldbachCollab.MajorBridge
end
