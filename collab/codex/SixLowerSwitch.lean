import SixComplement

/-! Note 329. The lower extension of the complementary right divisor choice. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

def lowerSwitchRegion (x y z t u w q p e : ℝ) : Prop :=
  0.1336 ≤ x ∧ x ≤ y ∧ y ≤ z ∧ z ≤ t ∧ t ≤ u ∧ u ≤ 0.189 ∧ u ≤ w ∧
  x+y+z+t+u+w = 1 ∧ q = p+e ∧ 0.5495 ≤ q ∧ q ≤ 0.5625 ∧ p ≤ 0.5 ∧ e ≤ 0.0625 ∧
  0.2218 ≤ w ∧ w ≤ 0.2365 ∧ t+u+w ≤ q+0.00021 ∧ 0.52 ≤ x+y+w ∧
  q+1.0079 ≤ 3*(x+y+w) ∧ q+e+0.0004 ≤ 1.8*w+0.2


variable {x y z t u w q p e d : ℝ}

theorem low_six_left_checks {f : ℝ} (ha : 0.2218 ≤ w) (hb : w ≤ 0.265)
    (hc : 0.5495 ≤ q) (hd : q ≤ 0.5625) (hs : sixLeft w q f) :
    let h := 2*q+f-1
    f ≤ 0.056 ∧ h ≥ 0.0991 ∧ h ≤ 0.172 ∧ 2*f+h-w ≤ -0.0001 ∧
    1.5*(q+f)-1 ≤ -0.085 ∧ 2*h-q ≤ -0.21 ∧ 10*w ≤ 27*h ∧ w/4 ≤ h ∧
    7/64+f+h/2-w ≤ -0.0014 ∧
    q+f+1.5*w-1+max 0 (0.25+f/4-w) ≤ -0.0001 := by
  rcases hs with ⟨_,_,_,_⟩
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩
  all_goals try linarith
  rw [max_def]; split <;> linarith

theorem low_six_left_range (h : lowerSwitchRegion x y z t u w q p e) :
    0.1457 ≤ z ∧ z ≤ 0.16 ∧ 0.487 ≤ p ∧ 0.0495 ≤ e ∧
    w+x ≤ 0.412 ∧ 0.274 ≤ x+y ∧ x+y ≤ 0.3113 := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith


theorem low_six_quarter (h : lowerSwitchRegion x y z t u w q p e)
    (ha : 0.119 ≤ d) (hb : d ≤ 0.125) :
    sixLeft w q (x+y+w-p) ∨ sixLeft w q (x+w+d-p) := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  rcases le_total (x+w+d) (p+0.0001) with h1 | h1
  · left; refine ⟨?_,?_,?_,?_⟩ <;> linarith
  · right; refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem low_six_prime_band (h : lowerSwitchRegion x y z t u w q p e)
    (ha : 0.246 ≤ d) (hb : d ≤ 0.254) :
    let B := x+y+e
    q+0.0001 ≤ B+d ∧ 2*B+d ≤ 0.9999 ∧ 2*B+q+2*d ≤ 1.9999 ∧
    5*(B+d-q) ≤ 2*d-0.0001 ∧ 0.32*d+0.0001 ≤ 2*q-1 ∧
    B+q+4*d+7/160+1.6*max 0 (0.25-d) ≤ 1.9999 := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_⟩
  all_goals try linarith
  rw [max_def]; split <;> linarith

theorem low_six_main_choices (h : lowerSwitchRegion x y z t u w q p e)
    (ha : 0.161 ≤ d) (hb : d ≤ 0.246) :
    sixLeft w q (x+y+w-p) ∨ sixLeft w q (w-d-e) ∨ sixRight (w+u) q d ∨
    sixLeft w q (w+x+d-q) ∨ sixRight (x+u+e) q d ∨ sixRight (x+y+e) q d := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  rcases le_total (d+e+0.0001) w with h1 | h1
  · right; left; refine ⟨?_,?_,?_,?_⟩ <;> linarith
  rcases le_total (w+x+d) (q+0.0001) with h2 | h2
  · rcases le_total (2*(w+u)+d) 0.9999 with h3 | h3
    · right; right; left; refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith
    · left; refine ⟨?_,?_,?_,?_⟩ <;> linarith
  right; right; right
  rcases le_total (x+u+d) (p+0.0001) with h3 | h3
  · left; refine ⟨?_,?_,?_,?_⟩ <;> linarith
  right
  rcases le_total (x+y+d) (p+0.0001) with h4 | h4
  · left; refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith
  · right; refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith


theorem low_six_smooth_lower (h : lowerSwitchRegion x y z t u w q p e)
    (ha : 0.14 ≤ d) (hb : d ≤ 0.162) :
    0.2218 ≤ w ∧ d+e-w ≤ -0.004 ∧ 3*w+d+e ≤ 0.9999 ∧
    3*w+d+e+max 0 (0.5-2*w)+max 0 (w+2*p-2*d-1) ≤ 0.9999 := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  refine ⟨?_,?_,?_,?_⟩
  all_goals try linarith
  rw [max_def,max_def]; split <;> split <;> linarith

end GoldbachCollab.MajorBridge
end
