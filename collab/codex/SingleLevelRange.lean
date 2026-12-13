import SignedRight

/-! The single remaining inequality for the six-prime term (note 360). -/
noncomputable section
namespace GoldbachCollab.MajorBridge

variable {x y z t u w p e q l r n f h s E : ℝ}

theorem single_level_cost (a : signedRightData x n q r s f h E)
    (hr : 0.05625 ≤ r) :
    3*f+(7/64-1/2)*(2*s) ≤ -0.01 ∧
    signedBase s E+max 0 (s-h-2*s/7)/2 =
      max ((q+n+3*x+7*r-2)/2) (13*s/7-1/2) := by
  have ⟨_,_,_,_,hf,_⟩ := signed_right_sizes a
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  unfold signedBase
  rw [max_eq_left (show 0.25-s ≤ 0 by linarith)]
  constructor
  · linarith
  by_cases ha : 0 ≤ s-h-2*s/7
  · rw [max_eq_right ha, max_eq_right (show (q+n+3*x+7*r-2)/2 ≤ 13*s/7-1/2 by linarith)]
    linarith
  · rw [max_eq_left (le_of_not_ge ha),
        max_eq_left (show 13*s/7-1/2 ≤ (q+n+3*x+7*r-2)/2 by linarith)]
    linarith

theorem single_level_defect (a : twoRightData x y z t u w p e q l r n f h s E) :
    0 ≤ 1-n-3*x ∧ y-x ≤ (1-n-3*x)/3 ∧ 1 ≤ 5*x+0.27118+4*(1-n-3*x)/3 ∧
    -2*E=(1-n-3*x)+(0.5625-q)+7*(0.0625-r) := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem single_level_region (a : twoRightData x y z t u w p e q l r n f h s E)
    (hs : s ≤ 0.269228) :
    max ((q+n+3*x+7*r-2)/2) (13*s/7-1/2) ≤ -0.000005 := by
  obtain ⟨h₁,h₂,h₃,h₄⟩ := single_level_defect a
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  apply max_le <;> linarith

theorem single_level_limit (a : twoRightData x y z t u w p e q l r n f h s E)
    (hw : 0.265 ≤ w ∨ 1.5993 ≤ 2.6*w+2*p-e) :
    0.5993+r ≤ 2.6*w ∧ 13*s ≤ 2.0007+25*r ∧ 13*s ≤ 3.5632 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  rcases hw with ha|ha <;> repeat' apply And.intro
  all_goals linarith

theorem single_level_tail (a : twoRightData x y z t u w p e q l r n f h s E)
    (hw : 0.265 ≤ w ∨ 1.5993 ≤ 2.6*w+2*p-e) (hs : 0.269228 < s) :
    0.05997 < r ∧ l < 0.00253 ∧ 0.144228 < x ∧ x < 0.14929 ∧ 0.25356 < w := by
  obtain ⟨ha,hb,hc⟩ := single_level_limit a hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem single_level_target {s : ℝ} (h : 13*s ≤ 3.5632) :
    (2-3/17)*s-1/2 ≤ -0.00017 := by linarith

end GoldbachCollab.MajorBridge
end
