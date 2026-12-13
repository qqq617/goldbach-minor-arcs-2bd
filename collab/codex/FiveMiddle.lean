import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Real inequalities for a short dual block and the three choices of a triple. -/

set_option maxHeartbeats 2300000
variable {v q s t a b c d k : ℝ}

theorem short_dual_scale {n R S T D D₀ Q : ℝ} (hn : 0 ≤ n)
    (hD₀ : D ≤ D₀) (hS : 0 < S) (hT : 0 < T)
    (hQ : S^2 ≤ Q) (hR : n ≤ R) (hnT : n*T ≤ D*S) :
    n^2*T ≤ D₀*S*R ∧ n^2*T^2 ≤ D^2*Q := by
  have hR' : 0 ≤ R := hn.trans hR
  constructor
  · calc
      n^2*T = n*(n*T) := by ring
      _ ≤ R*(D₀*S) := mul_le_mul hR (hnT.trans (mul_le_mul_of_nonneg_right hD₀ hS.le))
            (by positivity) hR'
      _ = D₀*S*R := by ring
  · calc
      n^2*T^2 = (n*T)^2 := by ring
      _ ≤ (D*S)^2 := pow_le_pow_left₀ (by positivity) hnT 2
      _ = D^2*S^2 := by ring
      _ ≤ D^2*Q := mul_le_mul_of_nonneg_left hQ (sq_nonneg D)

theorem short_dual_exponent {g l u : ℝ} (hg : g ≤ 0) (hl : 0 ≤ l) (hu : 0 ≤ u) :
    (1/2-7/64)*g-(l+u)/2+(-g-l-u)/4 = 9*g/64-3*(l+u)/4 ∧
    9*g/64-3*(l+u)/4 ≤ 0 := by
  constructor <;> linarith

def fiveAlpha (v s : ℝ) := max 0 (2*v-1-s)+0.0001

def fiveCost (v q s t : ℝ) :=
  (v+q)/2+3*(s+t)/2-1+min ((v-q)/2) (max 0 (3*(v-q+t)-25*s/32)/4)
    +7/128+max 0 (0.25-(s+t))/2

def fivePrior (v q s t : ℝ) : Prop :=
  let f := v-q
  let h := v+q-1
  let u := fiveAlpha v s
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ 0 < f ∧ v ≤ 0.655 ∧ 0.139 ≤ s ∧ s ≤ 0.30 ∧
  0 < u ∧ u < f ∧ f+u < v-s ∧ h < s ∧ f+h-s < u ∧ 2*(7/64)*(h+s+u) < h ∧
  fiveCost v q s t+f-u+h/2-s < -0.0001

def fiveInverse (v q s t : ℝ) : Prop :=
  let f := v-q
  let h := v+q-1
  let B := (v+q)/2+3*(s+t)/2-1+max 0 (0.25-(s+t))
  let J := min (f/2) (max 0 (3*(f+t)-25*s/32)/4)
  let K := max 0 (s+t-h-6*(s+t)/17)/2
  s < 7*(s-h) ∧ s+t < 2*h ∧ B+J+K < -0.0001 ∧
    B+(f-h)/2+t < -0.0001 ∧ B+7*(s+2*t)/64-h/2 < -0.0001

def fiveChoice (v q s : ℝ) : Prop :=
  ∀ t : ℝ, 0 ≤ t → t ≤ fiveAlpha v s →
    fivePrior v q s t ∧ (fiveCost v q s t < -0.0001 ∨ fiveInverse v q s t)

def fiveSmall (v q s : ℝ) : Prop :=
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ q+0.0005 ≤ v ∧ v ≤ 0.604 ∧
  0.15 ≤ s ∧ s ≤ 0.231 ∧ 1.078 ≤ v+q ∧ v+q ≤ 0.99+s ∧
  0.345 ≤ v-s ∧ (v+q)/2+s ≤ 0.8199 ∧ 5*v-q+(4-25/32)*s ≤ 3.2795

def fiveLarge (v q s : ℝ) : Prop :=
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ 0.569 ≤ v ∧ 2*v ≤ 1+s ∧ 0.20 ≤ s ∧ s ≤ 0.265 ∧
    s+0.0005 ≤ 2*(v+q-1) ∧ 5*v+167*s/32-q ≤ 3.9983 ∧
    3*v+(167/32+22/17)*s-3*q ≤ 1.9984

theorem five_small_cost (hs : fiveSmall v q s) (ht : t ≤ fiveAlpha v s) :
    fiveCost v q s t < -0.0001 := by
  unfold fiveSmall at hs
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_⟩ := hs
  unfold fiveAlpha at ht
  have hb : s+t ≤ 0.2311 := by
    rcases max_choice (0:ℝ) (2*v-1-s) with h|h <;> rw [h] at ht <;> linarith
  unfold fiveCost
  rw [max_eq_right (show 0 ≤ 0.25-(s+t) by linarith)]
  rcases max_choice (0:ℝ) (2*v-1-s) with h|h <;> rw [h] at ht
  · have := min_le_right ((v-q)/2) (max 0 (3*(v-q+t)-25*s/32)/4)
    rcases max_choice (0:ℝ) (3*(v-q+t)-25*s/32) with hc|hc <;>
      rw [hc] at this ⊢ <;> linarith
  · have := min_le_left ((v-q)/2) (max 0 (3*(v-q+t)-25*s/32)/4)
    linarith

theorem five_small_ok (hs : fiveSmall v q s) : fiveChoice v q s := by
  intro t _ ht
  have hc := five_small_cost hs ht
  refine ⟨?_, Or.inl hc⟩
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_⟩ := hs
  have hm := le_max_right (0:ℝ) (2*v-1-s)
  have hn := le_max_left (0:ℝ) (2*v-1-s)
  unfold fivePrior
  dsimp only
  unfold fiveAlpha
  rcases max_choice (0:ℝ) (2*v-1-s) with h|h <;> rw [h] at hm hn ⊢
  all_goals repeat' apply And.intro
  all_goals linarith

theorem five_large_bound (hs : fiveLarge v q s) (ht : t ≤ 0.0001) :
    (v+q)/2+3*(s+t)/2-1+max 0 (0.25-(s+t))+
       min ((v-q)/2) (max 0 (3*(v-q+t)-25*s/32)/4)+
       max 0 (s+t-(v+q-1)-6*(s+t)/17)/2 < -0.0001 := by
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := hs
  have hJ := min_le_right ((v-q)/2) (max 0 (3*(v-q+t)-25*s/32)/4)
  rcases max_choice (0:ℝ) (3*(v-q+t)-25*s/32) with h|h <;>
      rw [h] at hJ ⊢
  all_goals
    rcases max_choice (0:ℝ) (0.25-(s+t)) with hu|hu <;> rw [hu] <;>
      rcases max_choice (0:ℝ) (s+t-(v+q-1)-6*(s+t)/17) with hk|hk <;>
        rw [hk] <;> linarith

theorem five_large_ok (hs : fiveLarge v q s) : fiveChoice v q s := by
  intro t _ ht
  have hs' := hs
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := hs
  have ha : fiveAlpha v s = 0.0001 := by
    unfold fiveAlpha
    rw [max_eq_left (show 2*v-1-s ≤ 0 by linarith)]
    ring
  rw [ha] at ht
  have hb := five_large_bound hs' ht
  have hu := le_max_left (0:ℝ) (0.25-(s+t))
  have hk := le_max_left (0:ℝ) (s+t-(v+q-1)-6*(s+t)/17)
  have hj := le_min (show (0:ℝ) ≤ (v-q)/2 by linarith)
    (show 0 ≤ max 0 (3*(v-q+t)-25*s/32)/4 by
      have := le_max_left (0:ℝ) (3*(v-q+t)-25*s/32)
      linarith)
  refine ⟨?_, Or.inr ?_⟩
  · unfold fivePrior
    dsimp only
    rw [ha]
    unfold fiveCost
    repeat' apply And.intro
    all_goals linarith
  · unfold fiveInverse
    dsimp only
    refine ⟨by linarith, by linarith, hb, by linarith, ?_⟩
    rcases max_choice (0:ℝ) (0.25-(s+t)) with h|h <;> rw [h] <;> linarith

def orderedFive (q a b c d k : ℝ) : Prop :=
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ 0.13938 ≤ a ∧ a ≤ b ∧ b ≤ c ∧ c ≤ d ∧ d ≤ k ∧
  a+b+c+d+k = 1 ∧ k ≤ 0.265

theorem five_too_short (hs : orderedFive q a b c d k)
    (hh : 2*(a+c+k+q-1) ≤ k+0.0005) :
    fiveSmall (a+c+k) q c := by
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := hs
  unfold fiveSmall
  repeat' apply And.intro
  all_goals linarith

theorem five_too_long (hs : orderedFive q a b c d k)
    (hh : 3.9983 ≤ 5*(a+c+k)+167*k/32-q ∨
          1.9984 ≤ 3*(a+c+k)+(167/32+22/17)*k-3*q) :
    fiveSmall (b+c+d) q c := by
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := hs
  unfold fiveSmall
  rcases hh with h|h
  all_goals repeat' apply And.intro
  all_goals linarith

theorem five_middle_choice (hs : orderedFive q a b c d k) :
    fiveChoice (a+c+k) q c ∨ fiveChoice (a+c+k) q k ∨ fiveChoice (b+c+d) q c := by
  by_cases hz : 2*(a+c+k+q-1) ≤ k+0.0005
  · exact Or.inl (five_small_ok (five_too_short hs hz))
  by_cases hu : 3.9983 ≤ 5*(a+c+k)+167*k/32-q
  · exact Or.inr (Or.inr (five_small_ok (five_too_long hs (Or.inl hu))))
  by_cases hv : 1.9984 ≤ 3*(a+c+k)+(167/32+22/17)*k-3*q
  · exact Or.inr (Or.inr (five_small_ok (five_too_long hs (Or.inr hv))))
  right
  left
  apply five_large_ok
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := hs
  unfold fiveLarge
  repeat' apply And.intro
  all_goals linarith
end GoldbachCollab.MajorBridge
end
