import SingleLevelRange

/-! Uniform gap off a fixed thin region (369). -/
noncomputable section
namespace GoldbachCollab.MajorBridge
variable {x y z t u w p e q l r n f h s E : ℝ}

theorem thin_six_cost (a : twoRightData x y z t u w p e q l r n f h s E) :
    E+max 0 (s-h-6*s/17)/2 = max E (31*s/17-1/2) := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  by_cases ha : 0 ≤ s-h-6*s/17
  · rw [max_eq_right ha, max_eq_right (show E ≤ 31*s/17-1/2 by linarith)]
    linarith
  · rw [max_eq_left (le_of_not_ge ha),
        max_eq_left (show 31*s/17-1/2 ≤ E by linarith)]
    linarith

theorem thin_six_gaps (a : twoRightData x y z t u w p e q l r n f h s E) :
    -2*E=(z-x)+(t-x)+(u-x)+(0.5-p)+8*(0.0625-e)+7*l ∧ E ≤ 0 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  constructor <;> linarith

theorem thin_six_bound (a : twoRightData x y z t u w p e q l r n f h s E)
    (hw : 0.265 ≤ w ∨ 1.5993 ≤ 2.6*w+2*p-e)
    {d : ℝ} (hd : d ≤ 0.00034)
    (hh : d ≤ (z-x)+(t-x)+(u-x)+(0.5-p)+8*(0.0625-e)+7*l) :
    E+max 0 (s-h-6*s/17)/2 ≤ -d/2 := by
  rw [thin_six_cost a]
  have ⟨_,_,hs⟩ := single_level_limit a hw
  have ht := single_level_target hs
  have ⟨hg,_⟩ := thin_six_gaps a
  apply max_le <;> linarith

theorem thin_six_tail (a : twoRightData x y z t u w p e q l r n f h s E)
    (hw : 0.265 ≤ w ∨ 1.5993 ≤ 2.6*w+2*p-e) (hh : -2*E < 0.00002) :
    u-x < 0.00002 ∧ 0.49998 < p ∧ 0.0624975 < e ∧ l < 0.000002858 ∧
    0.06249714 < r ∧ 0.145758 < x ∧ x < 0.149093 ∧ 0.254537 < w ∧
    2*s/7 < s-h ∧ s-h < 6*s/17 := by
  have ⟨h₁,h₂,h₃,h₄⟩ := single_level_defect a
  have ⟨h₅,_,h₆⟩ := single_level_limit a hw
  have ⟨hg,_⟩ := thin_six_gaps a
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem thin_six_zero (a : twoRightData x y z t u w p e q l r n f h s E)
    (he : E=0) :
    y=x ∧ z=x ∧ t=x ∧ u=x ∧ w=1-5*x ∧ p=0.5 ∧ e=0.0625 ∧ l=0 := by
  have ⟨hg,_⟩ := thin_six_gaps a
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
