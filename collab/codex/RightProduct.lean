import QuotientTransfer

/-! Return to the original prime in the right window. -/

noncomputable section
namespace GoldbachCollab.MajorBridge

set_option maxHeartbeats 1600000

variable {q p e t d b a s x y z w : ℝ}

def rightPrimeParameters (b p e q : ℝ) : Prop :=
  0.3546 ≤ b ∧ b ≤ 0.3746 ∧ q=p+e ∧ 0.529 ≤ q ∧ q ≤ 0.5625 ∧
  p ≤ 0.5 ∧ e ≤ 0.0625

def completeRightFactor (a r t p e q : ℝ) : Prop :=
  let T := a+r
  let f := T-t-e
  0.0002 ≤ f ∧ 0.0582 ≤ 2*q+f-1 ∧ 2*q+f-1 ≤ p-t-0.175 ∧
    a+q ≤ 0.79772 ∧
    3*T+e+t+max 0 (0.5-2*T)+max 0 (T+2*p-2*t-1) ≤ 0.9957

theorem right_product_cut (hs : rightPrimeParameters b p e q) :
    let f := p-b+0.00025
    0.09215 ≤ f ∧ f ≤ 0.14565 ∧ 3*f < p ∧ 0.4665 ≤ p := by
  obtain ⟨_,_,_,_,_,_,_⟩ := hs
  dsimp only
  repeat' apply And.intro
  all_goals linarith

theorem right_product_first (hs : rightPrimeParameters b p e q)
    (ht : 0 ≤ t) (ha : a ≤ 0.20) (h : t+e+0.0002 ≤ a) :
    completeRightFactor a 0 t p e q := by
  obtain ⟨_,_,_,_,_,_,_⟩ := hs
  unfold completeRightFactor
  dsimp only
  refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
  rw [max_eq_right (by linarith : 0 ≤ 0.5-2*(a+0))]
  rcases max_choice (0:ℝ) (a+0+2*p-2*t-1) with u|u <;> rw [u] <;> linarith

theorem right_product_second (hs : rightPrimeParameters b p e q)
    (ht : t ≤ p-b+0.0003) (ha : a ≤ 0.20)
    (h : t+0.0002 ≤ a) (h' : a ≤ t+e+0.0002) :
    completeRightFactor a e t p e q := by
  obtain ⟨_,_,_,_,_,_,_⟩ := hs
  unfold completeRightFactor
  dsimp only
  refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
  rcases max_choice (0:ℝ) (0.5-2*(a+e)) with u|u <;>
    rcases max_choice (0:ℝ) (a+e+2*p-2*t-1) with v|v <;>
      rw [u,v] <;> linarith

theorem right_product_third (hs : rightPrimeParameters b p e q)
    (ht : t ≤ p-b+0.0003) (ha : 0.13938 ≤ a) (h : a ≤ t+0.0002) :
    completeRightFactor (b-a) 0 t p e q := by
  obtain ⟨_,_,_,_,_,_,_⟩ := hs
  unfold completeRightFactor
  dsimp only
  rw [max_eq_right (by linarith : 0 ≤ 0.5-2*(b-a+0)),
      max_eq_left (by linarith : b-a+0+2*p-2*t-1 ≤ 0)]
  repeat' apply And.intro
  all_goals linarith

theorem right_product_choice (hs : rightPrimeParameters b p e q)
    (ht0 : 0 ≤ t) (ht : t ≤ p-b+0.0003)
    (ha : 0.13938 ≤ a) (hA : a ≤ 0.20) :
    completeRightFactor a 0 t p e q ∨ completeRightFactor a e t p e q ∨
      (a+b < p+0.0006 ∧ completeRightFactor (b-a) 0 t p e q) := by
  rcases le_total (t+e+0.0002) a with h|h
  · exact Or.inl (right_product_first hs ht0 hA h)
  rcases le_total (t+0.0002) a with h'|h'
  · exact Or.inr (Or.inl (right_product_second hs ht hA h' h))
  exact Or.inr (Or.inr ⟨by linarith, right_product_third hs ht ha h'⟩)

def splitRightCost (b s q : ℝ) : Prop :=
  (0.0001 ≤ b+s-q ∧ b+q ≤ 0.9999 ∧ 2*b+s ≤ 0.9999 ∧ 2*b+q+2*s ≤ 1.9999 ∧
      b+q+4*s+7/96+4/3*max 0 (0.25-s) ≤ 1.9998) ∨ rightInnerGroup b s q

theorem right_product_pass (hs : rightPrimeParameters b p e q)
    (h₁ : 0.00015 ≤ b+s-q) (h₂ : 2*b+s ≤ 0.99975)
    (h₃ : s ≤ 0.27055) (h₄ : b+q+4*s ≤ 1.9993)
    (hc : s ≤ 0.25 ∨ s ≤ q+e-b+0.00015) :
    splitRightCost b s q := by
  obtain ⟨_,_,_,_,_,_,_⟩ := hs
  by_cases ho : b+q+4*s+7/96+4/3*max 0 (0.25-s) ≤ 1.9998
  · exact Or.inl ⟨by linarith, by linarith, by linarith, by linarith, ho⟩
  have h₅ : 0.24 < s := by
    by_contra! ht
    rw [max_eq_right (by linarith : 0 ≤ 0.25-s)] at ho
    linarith
  right
  unfold rightInnerGroup
  dsimp only
  refine ⟨by linarith, by linarith, by linarith, by linarith, ?_, by linarith, ?_⟩
  · rcases hc with h|h
    · rw [max_eq_right (by linarith : 0 ≤ 0.25-s)] at ho
      linarith
    · linarith
  · rcases le_total (0.25:ℝ) s with hx|hx
    · rw [max_eq_left (by linarith : 0.25-s ≤ 0)]
      rcases max_choice (0:ℝ) (11*s/17-(b+s+q-1)) with hr|hr <;> rw [hr] <;> linarith
    · rw [max_eq_right (by linarith : 0 ≤ 0.25-s)]
      rcases max_choice (0:ℝ) (11*s/17-(b+s+q-1)) with hr|hr <;> rw [hr] <;> linarith

theorem right_product_split (hs : rightPrimeParameters b p e q)
    (hd : p-b+0.0002 ≤ d) (hD : d ≤ p/2) :
    splitRightCost b d q ∨ splitRightCost b (d+e) q := by
  have hh := hs
  obtain ⟨_,_,_,_,_,_,_⟩ := hh
  rcases le_total (q+0.00015) (b+d) with h|h
  · left
    apply right_product_pass hs
    · linarith
    · linarith
    · linarith
    · linarith
    · exact Or.inl (by linarith)
  · right
    apply right_product_pass hs
    · linarith
    · linarith
    · linarith
    · linarith
    · exact Or.inr (by linarith)

def rightProductApplies (b a p e q : ℝ) : Prop :=
  rightPrimeParameters b p e q ∧ 0.13938 ≤ a ∧ a ≤ 0.20 ∧
    (a+b ≥ p+0.0006 ∨ a ≤ b-a)

theorem right_product_pair (hb : 0.3546 ≤ x+y) (hB : x+y ≤ 0.3746)
    (hx : 0.13938 ≤ x) (hy : x ≤ y) (hq : q=p+e)
    (hl : 0.529 ≤ q) (hQ : q ≤ 0.5625) (hp : p ≤ 0.5) (he : e ≤ 0.0625) :
    rightProductApplies (x+y) x p e q := by
  exact ⟨⟨hb,hB,hq,hl,hQ,hp,he⟩,hx,by linarith,Or.inr (by linarith)⟩

theorem right_product_large (hb : 0.3546 ≤ w) (hB : w ≤ 0.3746)
    (hx : 0.13938 ≤ x) (hy : x ≤ y) (hz : 0.265 ≤ z)
    (ht : x+y+z+w=1) (hm : 0.512 ≤ x+w ∨ 0.512 ≤ y+z)
    (hq : q=p+e) (hl : 0.529 ≤ q) (hQ : q ≤ 0.5625)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) :
    rightPrimeParameters w p e q ∧ 0.13938 ≤ x ∧ x ≤ 0.1902 ∧
      x+w ≥ p+0.0006 := by
  refine ⟨⟨hb,hB,hq,hl,hQ,hp,he⟩,hx,by linarith,?_⟩
  rcases hm with h|h <;> linarith

theorem right_product_cuts (hx : 0.13938 ≤ x) (hy : x ≤ y)
    (hw : z ≤ w) (ht : x+y+z+w=1) (hwx : x+w ≤ 0.56271)
    (hm : 0.512 ≤ x+w ∨ 0.512 ≤ y+z) :
    z ≤ 0.34862 ∧
    0.43729 ≤ y+z := by
  rcases hm with h|h
  · exact ⟨by linarith,by linarith⟩
  · exact ⟨by linarith,by linarith⟩

end GoldbachCollab.MajorBridge
end
