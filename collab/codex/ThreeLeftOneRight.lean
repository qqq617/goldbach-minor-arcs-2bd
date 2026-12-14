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

/- x is the marked prime, n is the exponent of the short product, p is
   the inner prime on the right. All input sizes are in millionths.
   E, B, C carry an extra factor 128 to keep every coefficient integral. -/
def torBase (x n q p s f h r E : ℝ) : Prop :=
  143900 ≤ x ∧ x ≤ 156100 ∧ 2*x+252900 ≤ n ∧ n+x ≤ 714100 ∧
  n ≤ q+150 ∧ 551500 ≤ q ∧ q ≤ 562500 ∧
  28700 ≤ p ∧ p ≤ 62500 ∧ 28900 ≤ f ∧
  s = x+2*p ∧ f = n+p-q ∧ h = 2*q+f-1000000 ∧ r = s-h ∧
  E = 64*(2*q+f+3*s-2000000) ∧ E ≤ -12800 ∧ s ≤ 275800

theorem tor_input (x n q p : ℝ)
    (hx : 143900 ≤ x) (hu : x ≤ 156100) (hn : 2*x+252900 ≤ n)
    (hm : n+x ≤ 714100) (hq : n ≤ q+150)
    (hq₀ : 551500 ≤ q) (hq₁ : q ≤ 562500)
    (hp₁ : p ≤ 62500) (hf : 28900 ≤ n+p-q)
    (he : q+n+3*x+7*p ≤ 1999800) (hs : x+2*p ≤ 275800) :
    torBase x n q p (x+2*p) (n+p-q) (n+p+q-1000000)
      (x+p-n-q+1000000) (64*(q+n+3*x+7*p-2000000)) := by
  unfold torBase
  repeat' apply And.intro
  all_goals linarith

theorem tor_lengths (x n q p s f h r E : ℝ)
    (hyp : torBase x n q p s f h r E) :
    f ≤ p+150 ∧ 28900 ≤ f ∧ 131900 ≤ h ∧ 3*(n+p) ≤ 1875450 ∧
    4*f+18300 ≤ s ∧ s+40500 ≤ 2*h ∧ s+131100 ≤ 7*r ∧
    f+18600 ≤ r ∧ p+18750 ≤ r ∧ 2*h+x+40800 ≤ n ∧
    28*(h+s) ≤ 128*(h-54200) ∧ f+28600 ≤ 2*p ∧
    f+2*p+81000 ≤ s := by
  unfold torBase at hyp
  rcases hyp with ⟨h₁,h₂,h₃,h₄,h₅,h₆,h₇,h₈,h₉,h₁₀,h₁₁,h₁₂,h₁₃,h₁₄,h₁₅,h₁₆,h₁₇⟩
  repeat' apply And.intro
  all_goals linarith

theorem tor_repeated (x n q p s f h r E : ℝ)
    (hyp : torBase x n q p s f h r E) :
    E+128*f-192*x+14000000+64*max 0 (f-p) ≤ -128*15000 ∧
    E+128*(f-x)+64*(h-s)+14000000+64*max 0 (f-p) ≤ -128*15000 ∧
    E-384*p+14000000+64*max 0 (h-s+2*p) ≤ -128*53000 := by
  unfold torBase at hyp
  rcases hyp with ⟨h₁,h₂,h₃,h₄,h₅,h₆,h₇,h₈,h₉,h₁₀,h₁₁,h₁₂,h₁₃,h₁₄,h₁₅,h₁₆,h₁₇⟩
  have v : max 0 (f-p) ≤ 150 := max_le (by linarith) (by linarith)
  refine ⟨by linarith,by linarith,?_⟩
  rcases le_total 0 (h-s+2*p) with H|H
  · rw [max_eq_right H]
    linarith
  · rw [max_eq_left H]
    linarith

theorem tor_other_modes (x n q p s f h r E B : ℝ)
    (hyp : torBase x n q p s f h r E)
    (hb : B = E+128*max 0 (250000-s)) :
    B+64*(f-h)+14*(h+s) ≤ -128*5800 ∧
    B+32*(s-2*h) ≤ -128*17000 ∧
    B+14*s-50*r ≤ -128*2800 ∧ B+64*f-50*r ≤ -128*1100 ∧
    B-64*p ≤ -128*29000 ∧ B+64*r-128*p ≤ -128*10600 ∧
    B ≤ -128*100 ∧ B+64*r-24*s ≤ -128*100 := by
  unfold torBase at hyp
  rcases hyp with ⟨h₁,h₂,h₃,h₄,h₅,h₆,h₇,h₈,h₉,h₁₀,h₁₁,h₁₂,h₁₃,h₁₄,h₁₅,h₁₆,h₁₇⟩
  rcases le_total 0 (250000-s) with H|H
  · rw [max_eq_right H] at hb
    repeat' apply And.intro
    all_goals linarith
  · rw [max_eq_left H] at hb
    repeat' apply And.intro
    all_goals linarith

theorem tor_shared_right (x n q p s f h r E C : ℝ)
    (hyp : torBase x n q p s f h r E)
    (hc : C = E-192*p+64*max 0 (500000-2*s+p)) :
    C+32*(2*f+p) ≤ -128*35000 ∧
    C+32*(2*f+p)+64*r-32*p ≤ -128*5200 ∧
    C+32*(2*f+p)+32*(s-p-2*h) ≤ -128*17000 := by
  unfold torBase at hyp
  rcases hyp with ⟨h₁,h₂,h₃,h₄,h₅,h₆,h₇,h₈,h₉,h₁₀,h₁₁,h₁₂,h₁₃,h₁₄,h₁₅,h₁₆,h₁₇⟩
  rcases le_total 0 (500000-2*s+p) with H|H
  · rw [max_eq_right H] at hc
    repeat' apply And.intro
    all_goals linarith
  · rw [max_eq_left H] at hc
    repeat' apply And.intro
    all_goals linarith

theorem tor_free_up_to (x n q p : ℝ)
    (h₁ : 2*x+252900 ≤ n) (h₂ : n+x ≤ 714100)
    (hq : q ≤ 562500) (hp : p ≤ 59300) :
    q+n+3*x+7*p ≤ 1999800 ∧ x+2*p ≤ 275800 := by
  constructor <;> linarith

theorem tor_long_term (q f s r : ℝ) (hr : r = s-(2*q+f-1)) :
    q+f/2+3*s/2-1+(r-3*s/8)/2 = 29*s/16-1/2 := by
  linarith

#print axioms tor_input
#print axioms tor_lengths
#print axioms tor_repeated
#print axioms tor_other_modes
#print axioms tor_shared_right
#print axioms tor_free_up_to
#print axioms tor_long_term

end GoldbachCollab.MajorBridge
end
