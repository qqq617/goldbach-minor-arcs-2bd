import BalancedCore

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! The translation average and its added positions in 404. -/

set_option maxHeartbeats 2100000
variable {x y z w p e q f h : ℝ}

theorem projection_sizes (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    0.03998 ≤ f ∧ f ≤ 0.04003 ∧ 0.16494 ≤ h ∧ h ≤ 0.16503 ∧
    0.0395-f ≤ -0.00048 ∧ 0.0395+1.5*(q+f)-1 < -0.056 ∧
    f-0.0395 < 0.0395 ∧ h < x ∧ h > 0.0395 ∧ 2*e+x < 0.5 ∧
    0 < f+h-e ∧ 0 < f+h-2*0.0395 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

theorem projection_diagonal (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    2*f+h-0.0395-x < -0.024 ∧
    2*f+2*h-0.0395-w-e-2*x < -0.45 ∧
    f+2*h-0.0395-w-e-x < -0.27 ∧
    f+2*h-2*0.0395-w-e-x < -0.31 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

theorem projection_repeated (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    2*f+e+1.5*h-w-x-0.0395/2+
      (7/64)*(f-0.0395)+(0.5-x-2*e)/2+(f+h-e)/2 < -0.025 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  linarith

theorem projection_ordinary_mean (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    let E := f+h+x/2-w-e
    E = q+f+1.5*x-1 ∧ E < -0.052 ∧ 10*x < 27*h ∧ x/4 < h ∧
      E+max 0 (0.25+f/4-x)-0.0395 < -0.061 ∧
      E+7/64+f+h/2-x-0.0395 < -0.089 := by
  dsimp only
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  rcases max_choice 0 (0.25+f/4-x) with hmax|hmax <;> rw [hmax]
  all_goals repeat' apply And.intro
  all_goals linarith

theorem projection_added_mean (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    2*(7/64)*(h+x) < h-0.0395 ∧ f+h/2-x < -0.107 ∧
    f+h+x/2-w-e-1.5*0.0395+(7/64)*(f-0.0395)+
      (0.5-2*x)/2+(f+h-2*0.0395)/2 < -0.028 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

theorem projection_integer_cross (a b s t h₁ h₂ n₁ n₂ : ℤ)
    (ha : h₁ = a*n₁+b*s) (hb : h₂ = a*n₂+b*t) :
    h₁*t-h₂*s = a*(n₁*t-n₂*s) := by
  rw [ha,hb]
  ring

theorem projection_secant (a s t h₁ h₂ : ℤ) (hs : a ∣ t-s)
    (r b : ℤ) (hu : r*s=1+a*b) :
    a ∣ h₁*t-h₂*s ↔ a ∣ h₁-h₂ := by
  obtain ⟨l,hl⟩ := hs
  constructor
  · rintro ⟨k,hk⟩
    refine ⟨r*(k-h₁*l)-b*(h₁-h₂), ?_⟩
    linear_combination r*hk - r*h₁*hl - (h₁-h₂)*hu
  · rintro ⟨k,hk⟩
    refine ⟨k*s+h₁*l, ?_⟩
    linear_combination h₁*hl + s*hk

theorem projection_repeat_cost :
    (0.0525:ℝ)+0.04-0.23+0.165/2+(0.04+0.165-0.0625)/2 = 0.01625 ∧
    (2:ℝ)*0.04+0.165-0.23-0.0395 = -0.0245 := by
  norm_num

end GoldbachCollab.MajorBridge
end
