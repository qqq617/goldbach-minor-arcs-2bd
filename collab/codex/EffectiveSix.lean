import ThinSix

/-! Scale inequalities for the shrinking region in notes 370–374. -/
noncomputable section
namespace GoldbachCollab.MajorBridge
variable {x y z t u w p e q l r n f h s E : ℝ}

theorem effective_six_bounds (a : twoRightData x y z t u w p e q l r n f h s E)
    (hw : 0.265 ≤ w ∨ 1.5993 ≤ 2.6*w+2*p-e) (hh : -2*E < 0.00002) :
    0.27075 < s ∧ s < 0.2741 ∧ 0.305*s < s-h ∧ s-h < 0.3518*s ∧
    3*f-25*s/32 < -0.023 ∧ 0.226*s < r ∧ r < 0.232*s ∧
    0.53*s < x ∧ x < 0.55*s := by
  have ⟨_,_,_,_,hr,hx,hu,_,_,_⟩ := thin_six_tail a hw hh
  have ⟨_,_,hs⟩ := single_level_limit a hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := a
  repeat' apply And.intro
  all_goals linarith

theorem effective_six_strip :
    (2:ℝ)-6*(9/20)= -7/10 ∧ (1:ℝ)-9/20 > 1/2 ∧
    (1:ℝ)/2-7/64-1/4 > 0 := by
  norm_num

theorem effective_six_gram (a b x : ℝ) (hx : (1+b)*x=a) :
    (1+b)*(1-a*x+b*(a*x-b))=(1-b)*((1+b)^2-a^2) := by
  linear_combination a*(b-1)*hx

theorem effective_six_cap {R R' : ℝ} (hr : 0.30 ≤ R) (hc : R ≤ R')
    (ht : R' ≤ 0.3525) :
    2*R'-1 ≤ -0.295 ∧ R+R'-1 ≤ -0.295 ∧
    4*R'-1-2*(7/34) ≤ -0.0017 ∧
    4*R'-2*R-1 ≤ -0.19 ∧ 7/34+2*R'-1 ≤ -0.089 ∧
    4*R'+R-2 ≤ -0.2375 := by
  repeat' apply And.intro
  all_goals linarith

theorem effective_six_large_gcd {R R' U : ℝ} (hr : R ≤ R') (hR : R' ≤ 0.3525)
    (hu : 4/17 ≤ U) :
    2*R'-3*U ≤ -0.0008 ∧ -U ≤ -0.23 ∧ R'+R+0.0002 < 1 := by
  repeat' apply And.intro
  all_goals linarith

theorem effective_six_switch {R R' U : ℝ} (hr : 0.30 ≤ R) (hc : R ≤ R')
    (hR : R' ≤ 0.3525) (hu : U ≤ 4/17) :
    10*R'+2*U-4+2*0.0002 < 0 ∧
    2*R'+2*R-2+0.0002 < 0 ∧
    4*R'+U-2+0.0002 < 0 ∧
    6*R'+2*U-2*R-2+0.0002 < 0 := by
  repeat' apply And.intro
  all_goals linarith

theorem effective_six_divisor {D d R a : ℝ} (hd : 0.22 ≤ d) (hd' : d ≤ D)
    (hl : 0.56 ≤ D) (hu : D ≤ 0.75) (hr : R ≤ 0.3525)
    (ha : 1.29 ≤ a) (hb : a ≤ 1.3525) :
    -D/2 < -0.02 ∧ 1+D/2-d-a < -0.02 ∧ R+d-1-D/2 < -0.02 ∧
    R+D/2-a < -0.02 ∧ a-D-1 < -0.02 ∧ -d < -0.02 ∧
    R+a+d-D-2 < -0.02 ∧ R-1 < -0.02 := by
  repeat' apply And.intro
  all_goals linarith

theorem effective_six_big_divisor {D R a : ℝ} (hl : 0.75 ≤ D) (hr : R ≤ 0.3525)
    (hb : a ≤ 1.3525) :
    R-D/2 < -0.02 ∧ R+a-D-1 < -0.04 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
