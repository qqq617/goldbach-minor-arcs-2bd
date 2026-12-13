import RightProduct

noncomputable section
namespace GoldbachCollab.MajorBridge

/-! Use a second short product after choosing the inner right divisor. -/

set_option maxHeartbeats 1900000

variable {b c p e q t s a d : ℝ}

def productGap (b c q : ℝ) : Prop :=
  b ≤ 0.3546 ∧ 0.3746 ≤ c ∧ 2*c-b+q ≤ 0.9995

theorem product_gap_complete (hg : productGap b c q)
    (hq : q=p+e) (hl : 0.529 ≤ q) (hQ : q ≤ 0.5625)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625)
    (hA : a ≤ 0.20) (ha : 0.13938 ≤ a)
    (ht : 0 ≤ t) (hT : t ≤ p-c+0.0003) :
    let f := p-c+0.00025
    0.0542 ≤ f ∧ f ≤ 0.12565 ∧ 3*f < p ∧
     (completeRightFactor a 0 t p e q ∨ completeRightFactor a e t p e q) := by
  obtain ⟨_,_,_⟩ := hg
  have hs : rightPrimeParameters 0.3746 p e q :=
    ⟨by norm_num, le_rfl, hq,hl,hQ,hp,he⟩
  dsimp only
  refine ⟨by linarith, by linarith, by linarith, ?_⟩
  rcases le_total (t+e+0.0002) a with h|h
  · exact Or.inl (right_product_first hs ht (by linarith) h)
  · exact Or.inr (right_product_second hs (by linarith) (by linarith) (by linarith) h)

theorem product_gap_small (hb : b ≤ 0.3546) (hQ : q ≤ 0.5625)
    (h : q+0.00015 ≤ b+s) (hs : s ≤ 0.25055) : splitRightCost b s q := by
  left
  refine ⟨by linarith,by linarith,by linarith,by linarith,?_⟩
  rcases max_choice (0:ℝ) (0.25-s) with hx|hx <;> rw [hx] <;> linarith

theorem product_gap_large (hc : 0.3746 ≤ c)
    (hQ : q ≤ 0.5625) (hl : 0.529 ≤ q)
    (h : q+0.00015 ≤ c+s) (hs : s ≤ 0.25055)
    (ht : 2*c+s ≤ 0.99965) : splitRightCost c s q := by
  by_cases ho : c+q+4*s+7/96+4/3*max 0 (0.25-s) ≤ 1.9998
  · exact Or.inl ⟨by linarith,by linarith,by linarith,by linarith,ho⟩
  have h₁ : 0.23 < s := by
    by_contra! he
    rw [max_eq_right (by linarith : 0 ≤ 0.25-s)] at ho
    linarith
  right
  unfold rightInnerGroup
  dsimp only
  refine ⟨by linarith,by linarith,by linarith,by linarith,?_,by linarith,?_⟩
  · rcases max_choice (0:ℝ) (0.25-s) with hx|hx <;> rw [hx] at ho <;> linarith
  · rcases max_choice (0:ℝ) (0.25-s) with hx|hx <;>
      rcases max_choice (0:ℝ) (11*s/17-(c+s+q-1)) with hy|hy <;>
        rw [hx,hy] <;> linarith

theorem product_gap_select (hg : productGap b c q)
    (hQ : q ≤ 0.5625) (hl : 0.529 ≤ q) (h : q+0.00015 ≤ c+s)
    (hs : s ≤ 0.25055) : splitRightCost b s q ∨ splitRightCost c s q := by
  obtain ⟨hb,hc,he⟩ := hg
  rcases le_total (q+0.00015) (b+s) with hr|hr
  · exact Or.inl (product_gap_small hb hQ hr hs)
  · exact Or.inr (product_gap_large hc hQ hl h hs (by linarith))

theorem product_gap_split (hg : productGap b c q)
    (hq : q=p+e) (hl : 0.529 ≤ q) (hQ : q ≤ 0.5625)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625)
    (hd : p-c+0.0002 ≤ d) (hD : d ≤ p/2) :
    (splitRightCost b d q ∨ splitRightCost c d q) ∨
     (splitRightCost b (d+e) q ∨ splitRightCost c (d+e) q) := by
  have hc := hg.2.1
  rcases le_total (q+0.00015) (c+d) with h|h
  · exact Or.inl (product_gap_select hg hQ hl h (by linarith))
  · exact Or.inr (product_gap_select hg hQ hl (by linarith) (by linarith))

end GoldbachCollab.MajorBridge
end
