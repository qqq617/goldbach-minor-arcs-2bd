import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


theorem rll_change (u d v x l g i : ℤ)
    (hd : d = u-g*l) (hi : v*x-1 = g*i) :
    d = (u*v)*x + g*(-l-u*i) := by
  rw [hd]
  linear_combination -u * hi

theorem rll_inverse (c d g x y a k : ℤ)
    (hd : d = c*x+g*y) (hk : d*a-1 = c*k) :
    y*(g*a)-1 = c*(k-x*a) := by
  rw [hd] at hk
  linear_combination hk

theorem rll_frequency (h₁ h₂ s t m k q : ℤ)
    (hk : k = h₁*t-h₂*s) (hq : q = m*s*t) :
    k*(m*s)*(m*t) = (h₁*(m*t)-h₂*(m*s))*q := by
  rw [hk,hq]; ring

theorem rll_test_parameter (n s f h b g p : ℝ) (hh : 1+h+f = 2*n+2*s) :
    1+(h+s-p)+(g+s-b)-(2*s-p)-2*(n+s-b) = g+b-f := by
  linarith

theorem rll_product (s g h b p : ℝ) :
    (g+s-b)+(h+s-p)-(3*s-p-b) = g+h-s := by ring

theorem rll_offdiag (n s h g b p : ℝ) :
    (g+3*s-b-p)+(n+s-p/2-g)+(g+s-b)/2+h
      +(b+p)/2+p/2-(2*n+3*s) =
      h+s+(g+s)/2-n-b-p/2 := by ring

theorem rll_small (h s k : ℝ) (h₀ : 7*s/25 ≤ h) (hk : k ≤ h+s)
    (k₀ : 0 ≤ k) :
    7*k/32 ≤ h ∧ 7*k/32 ≤ k := by
  constructor <;> linarith

theorem rll_dyadic (f g b p : ℝ) (hg : g+b ≤ f) (hp : 0 ≤ p) (hb : 0 ≤ b) :
    g/2-b-p/2+7/64*(f-b-g) ≤ f/2-3*b/2-p/2 ∧
      g/2-b-p/2+7/64*(f-b-g) ≤ f/2 := by
  constructor <;> linarith

theorem rll_criterion (n s h f q : ℝ) (hf : f = n+s-q)
    (hh : h = n+s+q-1) :
    2*(h+s+(f+s)/2-n) = n+6*s+q-2 ∧ f+h-s = 2*n+s-1 ∧
      h-s = n+q-1 ∧ 2*h-n-s = 3*q+f-2 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
