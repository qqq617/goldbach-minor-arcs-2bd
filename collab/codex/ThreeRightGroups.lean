import FreeQuotient

/-! Note 306. Right factors for the upper range, including three groups. -/
namespace GoldbachCollab.MajorBridge

theorem trg_too_many {a b c d e : ℝ} (hab : 246/1000 < a+b)
    (h₁ : a ≤ b) (h₂ : b ≤ c) (h₃ : b ≤ d) (h₄ : b ≤ e)
    (ht : a+b+c+d+e ≤ 1/2) : False := by linarith

theorem trg_four {a b c d : ℝ} (hab : 246/1000 < a+b)
    (h₁ : a ≤ b) (h₂ : b ≤ c) (h₃ : b ≤ d)
    (ht : a+b+c+d ≤ 1/2) : 119/1000 < a ∧ a ≤ 125/1000 := by
  constructor <;> linarith

theorem trg_over {p b : ℝ} (hp : 254/1000 < p) (hb : b ≤ 1/2)
    (hl : 174/1000 ≤ b-p) : 1735/10000 ≤ b-p ∧ b-p ≤ 246/1000 := by
  constructor <;> linarith

theorem trg_switch_wide {w t e : ℝ} (hw : w ≤ 249/1000)
    (ht : t ≤ 7/100) (he : e ≤ 1/16) :
    -1+7/64+1/4+2*w+t+e ≤ -1/100 := by linarith

theorem trg_switch_short {w t e p : ℝ}
    (hw : w ≤ 249/1000) (hw' : 237/1000 ≤ w)
    (ht : t ≤ 174/1000) (ht' : 7/100 ≤ t) (he : e ≤ 1/16) (hp : p ≤ 1/2) :
    t+e-w ≤ -5/10000 ∧
    -1+3*w+t+e+(1/2-2*w)+max 0 (w+2*(p-t)-1) ≤ -9/1000 := by
  constructor
  · linarith
  · rcases le_total 0 (w+2*(p-t)-1) with h|h
    · rw [max_eq_right h]
      linarith
    · rw [max_eq_left h]
      linarith

theorem trg_first {b s q : ℝ} (hb : 3895/10000 ≤ b) (hb' : b ≤ 3994/10000)
    (hs : 1735/10000 ≤ s) (hs' : s ≤ 1/5) (hq : q ≤ 9/16) :
    5/10000 ≤ b+s-q ∧ 2*b+s ≤ 999/1000 ∧
    7/64+b+q+3*s+1/4 ≤ 193/100 := by
  repeat' first | apply And.intro | linarith

theorem trg_sixth {a s e p : ℝ} (ha : 3005/10000 ≤ a) (ha' : a ≤ 3078/10000)
    (hs : 1/5 ≤ s) (hs' : s ≤ 246/1000)
    (he : e ≤ 1/16) (hp : p ≤ 1/2) :
    5/10000 ≤ (a+e)+s-(p+e) ∧ 2*(a+e)+s ≤ 99/100 ∧
    a+e+(p+e)+4*s+7/96+4/3*(1/4-s) ≤ 1996/1000 := by
  repeat' first | apply And.intro | linarith

theorem trg_prime {a s e p : ℝ} (ha : 3005/10000 ≤ a) (ha' : a ≤ 3078/10000)
    (hs : 246/1000 ≤ s) (hs' : s ≤ 254/1000)
    (he : e ≤ 1/16) (hp : p ≤ 1/2) (hq : 5411/10000 ≤ p+e) :
    4/100 ≤ a+s-p ∧ 5*(a+s-p) ≤ 2*s ∧
    a+s-p+8*s/25 ≤ (a+e)+s+(p+e)-1 ∧
    2*(a+e)+s ≤ 995/1000 ∧
    a+e+(p+e)+4*s+7/160+8/5*max 0 (1/4-s) ≤ 1993/1000 := by
  refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
  rcases le_total 0 (1/4-s) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem trg_fourth {b s e p : ℝ} (hb : 3895/10000 ≤ b) (hb' : b ≤ 3994/10000)
    (hs : 119/1000 ≤ s) (hs' : s ≤ 125/1000)
    (he : e ≤ 1/16) (hp : p ≤ 1/2) :
    8/1000 ≤ b+(s+e)-(p+e) ∧ 2*b+(s+e) ≤ 99/100 ∧
    7/64+b+(p+e)+3*(s+e)+1/4 ≤ 19/10 := by
  repeat' first | apply And.intro | linarith

theorem trg_three {r t s e w : ℝ} (hr : r ≤ t) (ht : t ≤ s)
    (hs : s ≤ 1735/10000) (hp : r+t+s ≤ 1/2)
    (he : e ≤ 1/16) (hw : 237/1000 ≤ w) (hw' : w ≤ 249/1000) :
    1/1000 ≤ (w+r)+s-(r+t+s+e) ∧ 2*(w+r)+s ≤ 998/1000 ∧
    7/64+(w+r)+(r+t+s+e)+3*s+1/4 ≤ 19/10 := by
  repeat' first | apply And.intro | linarith

theorem trg_frequencies {b s q : ℝ} (hb : 3416/10000 ≤ b)
    (hs : 159/1000 ≤ s) (hs' : s ≤ 254/1000)
    (hq : 5411/10000 ≤ q) (hq' : q ≤ 9/16)
    (hd : 2*b+s ≤ 999/1000) :
    7/32*(2*b+3*s-1)-(b+s+q-1) ≤ -6/1000 ∧
    2*b+q+2*s-2 ≤ -18/100 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
