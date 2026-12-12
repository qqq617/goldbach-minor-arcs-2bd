import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Note 323. Two small slots and a longer pair of primes. -/
noncomputable section
open Finset ArithmeticFunction
namespace GoldbachCollab.MajorBridge

theorem split_large_head {x y z p v q : ℝ}
    (hx : 0.1336 ≤ x) (hp : 0.1336 ≤ p) (hv : 0.2774 ≤ v)
    (hq : q ≤ 0.5625) (ht : x+y+z+p+v = 1)
    (hw : x+p+v ≤ q+0.00021) :
    0.54439 ≤ q ∧ x ≤ 0.15171 ∧ p ≤ 0.15171 ∧
    0.57089 ≤ p+y+z ∧ p+y+z ≤ 0.589 ∧ 0.43729 ≤ y+z ∧
    p+v ≤ 0.42911 := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem split_large_second {x y z p v q : ℝ}
    (hx : 0.1336 ≤ x) (hp : 0.1336 ≤ p) (hv : 0.2774 ≤ v)
    (hq : q ≤ 0.5625) (ht : x+y+z+p+v = 1)
    (hw : x+p+v ≤ q+0.00021) (hy : 0.205 ≤ y) (hz : y ≤ z) :
    let n := p+y+z
    let f := n-q
    let h := n+q-1
    0.21864 ≤ z ∧ z ≤ 0.2504 ∧ f ≤ 0.04461 ∧
    0.13339 ≤ h ∧ h ≤ 0.1515 ∧ 2*f+h-z ≤ -0.005 ∧
    n+3*z/2-1 ≤ -0.024 ∧ n+z/2-3/4+f/4 ≤ -0.024 ∧
    n+z/2-1+7/64+f+h/2 ≤ -0.05 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem split_large_reduce {x y z p v q ε : ℝ}
    (hx : 0.1336 ≤ x) (hv : 0.2774 ≤ v) (he : ε ≤ 0.000001)
    (hq : q ≤ 0.5625) (ht : x+y+z+p+v = 1)
    (hw : x+p+v ≤ q+0.00021) (hu : 1-ε ≤ q+p+z) :
    x+y+v ≤ q+ε ∧ y ≤ 0.151501 ∧ y+p+v ≤ 0.580611 ∧
    p+v+q ≤ 0.99161 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem split_sort_small {x y p v q ε : ℝ}
    (hy : x ≤ y) (h₁ : x+y+v ≤ q+ε) (h₂ : p+y+v ≤ q+ε) :
    let t := min y p
    let c := max y p
    x ≤ c ∧ t ≤ c ∧ c+max x t+v ≤ q+ε := by
  dsimp
  rcases le_total y p with h|h
  · rw [min_eq_left h, max_eq_right h, max_eq_right hy]
    exact ⟨hy.trans h,h,h₂⟩
  · rw [min_eq_right h, max_eq_left h]
    exact ⟨hy,h,by rw [max_def]; split <;> linarith⟩

theorem split_paired_hyp {x t c v q ε : ℝ}
    (_hx : 0.1336 ≤ x) (hv : 0.2774 ≤ v) (hε : ε ≤ 0.000001)
    (hc : x ≤ c) (hq : q ≤ 0.5625)
    (hm : c+max x t+v ≤ q+ε) (hl : 2-0.0003 ≤ 2*q+6*x+7/96) :
    let n := 1-c-v
    let f := n-q
    let h := n+q-1
    0.55179 ≤ q ∧ 0.0085 ≤ f ∧ f ≤ 0.034 ∧
    0.13359 ≤ h ∧ h ≤ 0.1515 ∧ 0.1035 ≤ h-f ∧
    x+t-h ≤ min x t+0.00001 ∧ n ≤ 0.589 := by
  dsimp
  have h₁ := le_max_left x t
  have h₂ := le_max_right x t
  rw [← max_add_min x t]
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem split_pair_or_prime {x t c v q ε : ℝ} (he : 0 < ε) (he' : ε ≤ 0.000001)
    (hc : x ≤ c) (ht : t ≤ c) (hq : q ≤ 0.5625)
    (hm : c+max x t+v ≤ q+ε) :
    (x+t ≤ 0.28135 ∧ 3/2*(x+t) ≤ c+v+ε) ∨
      (v+ε ≤ x+t ∧ 3/2*v-(x+t+c) ≤ -ε) := by
  have h₁ := le_max_left x t
  have h₂ := le_max_right x t
  by_cases h : v+ε ≤ x+t
  · exact Or.inr ⟨h,by linarith⟩
  · exact Or.inl ⟨by linarith,by linarith⟩

theorem split_prime_spectrum {x t c v q ε : ℝ}
    (hx : 0.1336 ≤ x) (ht : 0.1336 ≤ t) (hc : x ≤ c) (hc' : t ≤ c)
    (hv : 0.2774 ≤ v) (he : ε ≤ 0.000001)
    (hq : 0.55179 ≤ q) (hq' : q ≤ 0.5625)
    (hm : c+max x t+v ≤ q+ε) :
    let n := 1-x-t-c
    let f := n-q
    let h := n+q-1
    0.5723 ≤ n ∧ n ≤ 0.5992 ∧ 0.0098 ≤ f ∧ f ≤ 0.04741 ∧
    0.124 ≤ h ∧ h ≤ 0.1617 ∧ 2*f+h-v ≤ -0.0315 ∧
    7/64+f+h/2-v ≤ -0.039 ∧ 10*v ≤ 27*h ∧ 1/4+f/4 ≤ v := by
  dsimp
  have h₁ := le_max_left x t
  have h₂ := le_max_right x t
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem split_two_large {a b c d e q : ℝ}
    (ha : 0.1336 ≤ a) (hb : a ≤ b) (hc : b ≤ c)
    (hd : 0.2774 ≤ d) (he : d ≤ e) (hs : a+b+c+d+e = 1) :
    a+b+d ≤ q+0.00021 ∨ a+b+e ≤ q+0.00021 ∨
      (q+0.0002 ≤ a+b+d ∧ a+b+d ≤ 0.589 ∧ b ≤ 0.178 ∧ a+d+q ≤ 0.9998) := by
  by_cases h : a+b+d ≤ q+0.00021
  · exact Or.inl h
  by_cases k : a+b+e ≤ q+0.00021
  · exact Or.inr (Or.inl k)
  exact Or.inr (Or.inr ⟨by linarith,by linarith,by linarith,by linarith⟩)

theorem split_high_aux {s n q ε : ℝ}
    (hs : 0.1336 ≤ s) (hs' : s ≤ 0.205)
    (hq : 0.529 ≤ q) (hq' : q ≤ 0.5625)
    (hn : q+ε ≤ n) (hn' : n ≤ 0.6001) (hu : n-s+q ≤ 1-ε)
    (he : 0 < ε) (he' : ε ≤ 0.000001) :
    let f := n-q
    let h := n+q-1
    let r := max 0 (2*n-s-1)+ε/4
    3*ε/4 ≤ f-r ∧ f ≤ 0.0711 ∧ s+r ≤ 0.2051 ∧
    f+r ≤ n-s-0.19 ∧ f-r+h/2-s ≤ -0.029 ∧
    7/64-1+(n+q)/2+3/2*(s+r) ≤ -0.0016 ∧
    7/64-1/2+3/2*(s+r)+7/64*(h+s+r) ≤ -0.042 := by
  dsimp
  rw [max_def]
  split <;> refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
