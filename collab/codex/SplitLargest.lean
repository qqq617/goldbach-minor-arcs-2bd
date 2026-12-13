import FreeSlot
import SplitCriteria

noncomputable section
namespace GoldbachCollab.MajorBridge

/-! Cover every right divisor and every split of the largest left factor. -/

set_option maxHeartbeats 2500000
variable {q x y z w p e b c d u v : ℝ}

def splitOuter (x y w p e q : ℝ) : Prop :=
  splitBase p e q ∧ 0.13938 ≤ x ∧ x ≤ y ∧ y+w ≤ q+0.0005 ∧
    0.3746 ≤ w ∧ w ≤ 0.418

def splitChain (b c w p e : ℝ) : Prop :=
  b ≤ 0.3546 ∧ c ≤ 0.3546 ∧ 2*w-c+p ≤ 0.9995 ∧
   2*(c+e)-b+p ≤ 0.9995 ∧ 2*(b+e)+p/2 ≤ 0.99965

def splitLower (x y w c p e q : ℝ) : Prop :=
  let D := min y (p/3)-0.0005
  let T := min (q-w) (p-c)+0.00015
  let V := w-0.13938
  p+0.00015 ≤ y+w/2+D ∧ 2*x+3*(T+e) ≤ 0.99945 ∧
    2*V+2*p-3*D-e ≤ 0.9998 ∧ p+2.5*V-D ≤ 0.9998 ∧
    p+1.75*V-1.25*D-0.25*e ≤ 0.7498

theorem split_largest_free (ho : splitOuter x y w p e q) :
    0.13938 ≤ y ∧ y ≤ 0.1884 ∧ w+0.0001 ≤ 3*0.13938 ∧
       w < 4*0.1336 ∧ freeSlotRange q w (x+e) := by
  obtain ⟨⟨_,_,_,_,_⟩,_,_,_,_,_⟩ := ho
  refine ⟨by linarith,by linarith,by linarith,by linarith,?_⟩
  apply free_slot_range <;> linarith

theorem split_major_divisor (ho : splitOuter x y w p e q)
    (hc : splitChain b c w p e) (hd : d ≤ p/2)
    (h : min (q-w) (p-c)+0.00015 ≤ d) :
    splitRightCost (b+e) d q ∨ splitRightCost (c+e) d q ∨
      splitRightCost w d q := by
  obtain ⟨hb,_,_,_,_,_⟩ := ho
  obtain ⟨_,_,_,_,_⟩ := hc
  have ⟨_,_,_,_,_⟩ := hb
  rcases le_total (p+0.00015) (b+d) with hu|hu
  · left
    apply split_quarter hb <;> linarith
  right
  by_cases h' : p+0.00015 ≤ c+d
  · left
    apply split_quarter hb <;> linarith
  right
  have h₁ : q+0.00015 ≤ w+d := by
    rcases min_choice (q-w) (p-c) with h₀|h₀ <;> rw [h₀] at h <;> linarith
  apply split_quarter hb <;> linarith

theorem split_small_single (ho : splitOuter x y w p e q)
    (hl : splitLower x y w c p e q)
    (h₀ : min y (p/3)-0.0005 ≤ d) (hu : 0.13938 ≤ u)
    (huv : u ≤ v) (hv : u+v=w) (h : d+e+0.00015 ≤ v) :
    splitSingle v (v-d-e) q := by
  obtain ⟨⟨_,_,_,_,_⟩,_,_,_,_,_⟩ := ho
  unfold splitLower at hl
  dsimp only at hl
  obtain ⟨_,_,_,_,_⟩ := hl
  unfold splitSingle
  repeat' apply And.intro
  all_goals linarith

theorem split_small_pair (ho : splitOuter x y w p e q)
    (hl : splitLower x y w c p e q)
    (h₀ : min y (p/3)-0.0005 ≤ d) (h₁ : d ≤ min (q-w) (p-c)+0.00015)
    (huv : u ≤ v) (hv : u+v=w) (h : v ≤ d+e+0.00015) :
    splitRightCost (x+v) (d+e) q ∨ splitRightCost (y+v) (d+e) q := by
  obtain ⟨hb,_,_,_,_,_⟩ := ho
  have ⟨_,_,_,_,_⟩ := hb
  unfold splitLower at hl
  dsimp only at hl
  obtain ⟨_,_,_,_,_⟩ := hl
  have hk := min_le_left (q-w) (p-c)
  rcases le_total (p+0.00015) (x+v+d) with hx|hx
  · left
    apply split_quarter hb <;> linarith
  right
  have hs : 2*(y+v)+(d+e) ≤ 0.9998 := by
    rcases min_choice y (p/3) with h'|h' <;> rw [h'] at h₀ <;> linarith
  apply split_quarter hb <;> linarith

theorem split_divisor_cover (ho : splitOuter x y w p e q)
    (hc : splitChain b c w p e) (hl : splitLower x y w c p e q)
    (h₀ : min y (p/3)-0.0005 ≤ d) (h₁ : d ≤ p/2)
    (hu : 0.13938 ≤ u) (huv : u ≤ v) (hv : u+v=w) :
    (splitRightCost (b+e) d q ∨ splitRightCost (c+e) d q ∨
       splitRightCost w d q) ∨ splitSingle v (v-d-e) q ∨
       splitRightCost (x+v) (d+e) q ∨ splitRightCost (y+v) (d+e) q := by
  rcases le_total (min (q-w) (p-c)+0.00015) d with h|h
  · exact Or.inl (split_major_divisor ho hc h₁ h)
  right
  rcases le_total (d+e+0.00015) v with ht|ht
  · exact Or.inl (split_small_single ho hl h₀ hu huv hv ht)
  exact Or.inr (split_small_pair ho hl h₀ h huv hv ht)

theorem split_largest_box (hb : splitBase p e q) (h : x+y+z+w=1)
    (hy : y+w ≤ q+0.0005)
    (hx : 0.148 ≤ x) (hX : x ≤ 0.152)
    (hu : 0.158 ≤ y) (hU : y ≤ 0.162)
    (hw : 0.395 ≤ w) (hW : w ≤ 0.402) :
    splitOuter x y w p e q ∧ splitChain z (x+y) w p e ∧
        splitLower x y w (x+y) p e q := by
  have ⟨_,_,_,_,_⟩ := hb
  refine ⟨⟨hb,by linarith,by linarith,hy,by linarith,by linarith⟩,?_,?_⟩
  · unfold splitChain
    repeat' apply And.intro
    all_goals linarith
  unfold splitLower
  dsimp only
  have hmin := min_le_left (q-w) (p-(x+y))
  rw [min_eq_left (by linarith : y ≤ p/3)]
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
