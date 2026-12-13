import SplitCriteria

noncomputable section
namespace GoldbachCollab.MajorBridge

/-! Real exponents at the balanced point, including the two upper endpoints. -/

set_option maxHeartbeats 2400000
variable {x y z w p e q d t f : ℝ}

def balancedCore (x y z w p e q : ℝ) : Prop :=
  0.22999 ≤ x ∧ x ≤ y ∧ y ≤ z ∧ z ≤ 0.23001 ∧ x+y+z+w = 1 ∧
    0.49999 ≤ p ∧ p ≤ 0.5 ∧ 0.06249 ≤ e ∧ e ≤ 0.0625 ∧ q = p+e

theorem balanced_right_base (hb : balancedCore x y z w p e q) :
    splitBase p e q ∧ 0.30997 ≤ w ∧ w ≤ 0.31003 ∧ 0.56248 ≤ q := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  unfold splitBase
  repeat' apply And.intro
  all_goals linarith

def balancedMark (x f q : ℝ) : Prop :=
  let h := 2*q+f-1
  splitSingle x f q ∧ 0.1251 < h ∧ h < 0.1591 ∧ q+f < 0.597 ∧
    10*x < 27*h ∧ 2*h-q < -0.24 ∧ 7/64+f+h/2-x < -0.006

theorem balanced_mark_range (hb : balancedCore x y z w p e q)
    (hl : 0.00024 ≤ f) (hu : f ≤ 0.03403) :
    balancedMark x f q := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  unfold balancedMark splitSingle
  dsimp only
  repeat' apply And.intro
  all_goals linarith

theorem balanced_left_pair (hb : balancedCore x y z w p e q)
    (hl : 0.1189 ≤ d) (hu : d ≤ 0.135) :
    balancedMark x (x+y+d-q) q := by
  apply balanced_mark_range hb
  all_goals obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  all_goals linarith

theorem balanced_left_single (hb : balancedCore x y z w p e q)
    (hl : 0.135 ≤ d) (hu : d ≤ 0.16725) :
    balancedMark x (x-d-e) q := by
  apply balanced_mark_range hb
  all_goals obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  all_goals linarith

theorem balanced_long_divisor (hb : balancedCore x y z w p e q)
    (hl : 0.1904 ≤ d) (hu : d ≤ p/2) :
    splitRightCost (w+e) d q := by
  obtain ⟨hs,_,_,_⟩ := balanced_right_base hb
  apply split_quarter hs
  all_goals obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  all_goals linarith

theorem balanced_small_prefix (hb : balancedCore x y z w p e q)
    (hl : 0.006 ≤ t) (hu : t ≤ 0.039) :
    balancedMark x (x+w-p-t) q := by
  apply balanced_mark_range hb
  all_goals obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  all_goals linarith

theorem balanced_first_sieve (hb : balancedCore x y z w p e q)
    (ht : t ≤ 0.1666) :
    t+e-x ≤ -0.00089 ∧ p-t ≥ 0.33339 ∧ x+q+p-t-1 ≥ 0.12586 ∧
    (t ≤ 0.07 → -1+7/64+1/4+2*x+t+e ≤ -0.048105) ∧
    (0.07 ≤ t → -1+3*x+t+e+(0.5-2*x)+max 0 (x+2*p-2*t-1) ≤ -0.04089) := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  refine ⟨by linarith, by linarith, by linarith, ?_, ?_⟩
  · intro
    linarith
  · intro
    rcases max_choice 0 (x+2*p-2*t-1) with h|h <;> rw [h] <;> linarith

theorem balanced_two_middle (hp : 0.49999 ≤ p) (hu : p ≤ 0.5)
    (hd : 0.16725 < d) (hd' : d < 0.1904) (ht : 0.16725 < t) (ht' : t < 0.1904) :
    0.11919 ≤ p-d-t ∧ p-d-t ≤ 0.1655 := by
  constructor <;> linarith

theorem balanced_greedy (hp : 0.49999 ≤ p)
    (hd : d < 0.1904) (ht : t < 0.1189) (hh : 0.1904 ≤ d+t) :
    0.1904 ≤ min (d+t) (p-d-t) ∧ min (d+t) (p-d-t) ≤ p/2 := by
  constructor
  · exact le_min hh (by linarith)
  · rcases le_total (d+t) (p-d-t) with h|h
    · rw [min_eq_left h]
      linarith
    · rw [min_eq_right h]
      linarith

theorem balanced_cofactor (hp : 0.49999 ≤ p) (hu : p ≤ 0.5)
    (hd : 0.16725 < d) (hd' : d < 0.1904) :
    p-d-0.024 < 0.30875 ∧ 0.30875 < p-0.1904 ∧ 0.28559 < p-d-0.024 := by
  refine ⟨by linarith,by linarith,by linarith⟩

theorem balanced_central_obstructions :
    (2:ℝ)*0.04+0.165-0.23 = 0.015 ∧
    (0.5625:ℝ)+1.25*0.04+0.23/2-0.75 = -0.0225 ∧
    (0.54:ℝ)-0.5625 = -0.0225 := by
  norm_num

end GoldbachCollab.MajorBridge
end
