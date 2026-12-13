import RightProduct

noncomputable section
namespace GoldbachCollab.MajorBridge

/-! Parameter inequalities for the two possible roles of a right divisor. -/

set_option maxHeartbeats 2000000

variable {x y v w p e q t b s f : ℝ}

def splitBase (p e q : ℝ) : Prop :=
  q=p+e ∧ p ≤ 0.5 ∧ e ≤ 0.0625 ∧ 0.529 ≤ q ∧ q ≤ 0.5625

theorem split_prefix (h : splitBase p e q) (hl : 0.13938 ≤ y)
    (hy : y ≤ 0.1884) (ht : 0 ≤ t) (hu : t ≤ min y (p/3) - 0.00025) :
    let T := min y (p/3)
    0.13908 ≤ T-0.0003 ∧ 3*(T-0.0003) < p ∧
    (completeRightFactor y 0 t p e q ∨ completeRightFactor y e t p e q) := by
  obtain ⟨_,_,_,_,_⟩ := h
  have h₁ := min_le_left y (p/3)
  have h₂ := min_le_right y (p/3)
  have h₃ : 0.13938 ≤ min y (p/3) := le_min hl (by linarith)
  dsimp only
  refine ⟨by linarith, by linarith, ?_⟩
  rcases le_total (t+e+0.0002) y with h|h
  · left
    exact right_product_first (b := 0.36)
      ⟨by norm_num,by norm_num,by linarith,by linarith,by linarith,by linarith,by linarith⟩
      ht (by linarith) h
  right
  unfold completeRightFactor
  dsimp only
  refine ⟨by linarith,by linarith,by linarith,by linarith,?_⟩
  rcases max_choice (0:ℝ) (0.5-2*(y+e)) with u|u <;>
    rcases max_choice (0:ℝ) (y+e+2*p-2*t-1) with r|r <;>
      rw [u,r] <;> linarith

theorem split_quarter (h : splitBase p e q) (hs : s ≤ 0.25)
    (hf : q+0.00015 ≤ b+s) (hd : 2*b+s ≤ 0.9998)
    (hm : b+q ≤ 0.995) : splitRightCost b s q := by
  obtain ⟨_,_,_,_,_⟩ := h
  have ht := max_eq_right (by linarith : 0 ≤ 0.25-s)
  by_cases ho : b+q+4*s+7/96+4/3*max 0 (0.25-s) ≤ 1.9998
  · exact Or.inl ⟨by linarith,by linarith,by linarith,by linarith,ho⟩
  rw [ht] at ho
  right
  unfold rightInnerGroup
  dsimp only
  rw [ht]
  refine ⟨by linarith,by linarith,by linarith,by linarith,by linarith,by linarith,?_⟩
  rcases max_choice (0:ℝ) (11*s/17-(b+s+q-1)) with h'|h' <;> rw [h'] <;> linarith

def splitSingle (s f q : ℝ) : Prop :=
  0.1873 ≤ s ∧ s ≤ 0.279 ∧ 0.00015 ≤ f ∧ 3*f+2*q-s ≤ 0.9998 ∧
    q+f+1.5*s ≤ 0.9998 ∧ q+1.25*f+s/2 ≤ 0.7498

theorem split_single_preliminary (hb : splitBase p e q) (hs : splitSingle s f q) :
    let h := 2*q+f-1
    0.058 ≤ h ∧ f ≤ 0.074 ∧ q+f ≤ 0.614 ∧ 2*f+h-s ≤ -0.0002 ∧
    2*h-q ≤ -0.15 ∧ q+f+1.5*s+7/64+f+h/2-s ≤ 0.979 := by
  obtain ⟨_,_,_,_,_⟩ := hb
  obtain ⟨_,_,_,_,_,_⟩ := hs
  dsimp only
  repeat' apply And.intro
  all_goals linarith

theorem split_single_spectral (hb : splitBase p e q) (hs : splitSingle s f q) :
    let h := 2*q+f-1
    q+f+1.5*s+max 0 (0.25+f/4-s) +
      max 0 (max ((10*s-27*h)/134) ((20*s-67*h)/134)) ≤ 0.9998 := by
  obtain ⟨_,_,_,_,_⟩ := hb
  obtain ⟨_,_,_,_,_,_⟩ := hs
  let h := 2*q+f-1
  have hx : 2*q+f-1=h := rfl
  dsimp only
  rw [hx]
  rcases max_choice (0:ℝ) (0.25+f/4-s) with r|r <;>
    rcases max_choice ((10*s-27*h)/134) ((20*s-67*h)/134) with u|u <;> rw [r,u]
  all_goals
    first
    | (rcases max_choice (0:ℝ) ((10*s-27*h)/134) with v|v <;> rw [v] <;> linarith)
    | (rcases max_choice (0:ℝ) ((20*s-67*h)/134) with v|v <;> rw [v] <;> linarith)

end GoldbachCollab.MajorBridge
end
