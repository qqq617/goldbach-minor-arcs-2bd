import TwoProducts
import FiveMiddle

noncomputable section
namespace GoldbachCollab.MajorBridge

/-! Five left primes, with the largest exponent through 0.27475. -/

set_option maxHeartbeats 2700000
variable {v q s t a b c d k : ℝ}

def widePrior (v q k : ℝ) : Prop :=
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ 0.265 ≤ k ∧ k ≤ 0.27475 ∧
     0.56969 ≤ v ∧ 3*v ≤ 1+q+k+0.0005

def wideCost (v q k t : ℝ) : Prop :=
  let f := v-q
  let h := v+q-1
  let B := (v+q)/2+3*(k+t)/2-1+max 0 (0.25-(k+t))
  let J := min (f/2) (max 0 (3*(f+t)-25*k/32)/4)
  let K := max 0 (k+t-h-3*(k+t)/8)/2
  k < 7*(k-h) ∧ k+t < 2*h ∧ B+J+K < -0.0001 ∧
    B+(f-h)/2+t < -0.0001 ∧ B+7*(k+2*t)/64-h/2 < -0.0001

theorem wide_large_bound (hs : widePrior v q k)
    (ht₀ : 0 ≤ t) (ht : t ≤ 0.0001) :
    (v+q)/2+3*(k+t)/2-1+max 0 (0.25-(k+t))+
       min ((v-q)/2) (max 0 (3*(v-q+t)-25*k/32)/4)+
       max 0 (k+t-(v+q-1)-3*(k+t)/8)/2 < -0.0001 := by
  obtain ⟨_,_,_,_,_,_⟩ := hs
  have hJ := min_le_right ((v-q)/2) (max 0 (3*(v-q+t)-25*k/32)/4)
  rw [max_eq_left (show 0.25-(k+t) ≤ 0 by linarith)]
  rcases max_choice (0:ℝ) (3*(v-q+t)-25*k/32) with h|h <;>
      rw [h] at hJ ⊢
  all_goals
    rcases max_choice (0:ℝ) (k+t-(v+q-1)-3*(k+t)/8) with hk|hk <;>
        rw [hk] <;> linarith

def wideLarge (v q k : ℝ) : Prop :=
  ∀ t : ℝ, 0 ≤ t → t ≤ fiveAlpha v k → fivePrior v q k t ∧ wideCost v q k t

theorem wide_large_ok (hs : widePrior v q k)
    (hh : k+0.0004 ≤ 2*(v+q-1)) : wideLarge v q k := by
  intro t ht₀ ht
  have hg := hs
  obtain ⟨_,_,_,_,_,_⟩ := hg
  have ha : fiveAlpha v k = 0.0001 := by
    unfold fiveAlpha
    rw [max_eq_left (show 2*v-1-k ≤ 0 by linarith)]
    ring
  rw [ha] at ht
  have hb := wide_large_bound hs ht₀ ht
  have hu := le_max_left (0:ℝ) (0.25-(k+t))
  have hk := le_max_left (0:ℝ) (k+t-(v+q-1)-3*(k+t)/8)
  have hj := le_min (show (0:ℝ) ≤ (v-q)/2 by linarith)
    (show 0 ≤ max 0 (3*(v-q+t)-25*k/32)/4 by
      have := le_max_left (0:ℝ) (3*(v-q+t)-25*k/32)
      linarith)
  constructor
  · unfold fivePrior
    dsimp only
    rw [ha]
    unfold fiveCost
    repeat' apply And.intro
    all_goals linarith
  · unfold wideCost
    dsimp only
    exact ⟨by linarith,by linarith,hb,by linarith,by linarith⟩

def wideOrdered (q a b c d k : ℝ) : Prop :=
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ 0.13938 ≤ a ∧ a ≤ b ∧ b ≤ c ∧ c ≤ d ∧ d ≤ k ∧
  a+b+c+d+k = 1 ∧ 0.265 ≤ k ∧ k ≤ 0.27475

theorem wide_short (hs : wideOrdered q a b c d k)
    (hh : 2*(a+c+k+q-1) ≤ k+0.0004)
    (he : 0.9995 ≤ 2*(b+d)-(a+c)+q) :
    fiveSmall (a+c+k) q c := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hs
  unfold fiveSmall
  repeat' apply And.intro
  all_goals linarith

theorem wide_product_choice (hs : wideOrdered q a b c d k) :
    (0.3546 ≤ a+c ∧ a+c ≤ 0.3746) ∨ (0.3546 ≤ b+d ∧ b+d ≤ 0.3746) ∨
      productGap (a+c) (b+d) q ∨ fiveChoice (a+c+k) q c ∨ wideLarge (a+c+k) q k := by
  have hs' := hs
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hs'
  rcases le_total 0.3546 (a+c) with h₁|h₁
  · exact Or.inl ⟨h₁,by linarith⟩
  right
  rcases le_total (b+d) 0.3746 with h₂|h₂
  · exact Or.inl ⟨by linarith,h₂⟩
  right
  rcases le_total (2*(b+d)-(a+c)+q) 0.9995 with h₃|h₃
  · exact Or.inl ⟨h₁,h₂,h₃⟩
  right
  rcases le_total (2*(a+c+k+q-1)) (k+0.0004) with h₄|h₄
  · exact Or.inl (five_small_ok (wide_short hs h₄ h₃))
  right
  apply wide_large_ok _ h₄
  unfold widePrior
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
