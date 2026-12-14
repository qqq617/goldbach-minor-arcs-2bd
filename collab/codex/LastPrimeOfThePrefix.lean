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


/- Exponents are in millionths. All applications are to representative
   exponents. The integer factor inequalities are separate. -/
def lpMark (s f q : ℝ) : Prop :=
  150 ≤ f ∧ 3*f+2*q-s ≤ 999800 ∧
  4*q+5*f+2*s ≤ 2999200 ∧ 2*q+2*f+3*s ≤ 1999600 ∧ s ≤ 279000

theorem lp_four_initial (y w q : ℝ)
    (hy : y ≤ 277400) (hw : w ≤ 354600)
    (hn : y+w ≤ 562900) (hq : 529000 ≤ q) (hf : q+150 ≤ y+w) :
    lpMark y (y+w-q) q := by
  unfold lpMark
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem lp_four_gate (n p e : ℝ)
    (he : e ≤ 62500) (hl : p+21100 ≤ n) (hu : n ≤ p+e+150) :
    50 ≤ p+e-n+200 ∧ p+e-n+200 ≤ 41600 ∧
    p+e-n+200 + 20900 ≤ e ∧ 48*(p+e-n+200) < 2000000 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem lp_four_wide (y q f : ℝ)
    (hl : 219600 ≤ y) (hu : y ≤ 270400)
    (hq : q ≤ 562500) (hf : 200 ≤ f) (hg : f ≤ 31450) :
    lpMark y f q := by
  unfold lpMark
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem lp_five_longer (a b c d k v : ℝ)
    (hs : a+b+c+d+k = 1000000) (hab : a ≤ b) (hbc : b ≤ c)
    (hc : c ≤ 156100) (hd : 252900 ≤ d) (hd' : d ≤ 272100)
    (hk : k ≤ 302100) (hv : v = max k (b+c)) :
    551740 ≤ d+v ∧ d+v ≤ 584300 ∧ a+b ≤ v := by
  rw [hv]
  rcases le_total k (b+c) with hh|hh
  · rw [max_eq_right hh]
    refine ⟨?_,?_,?_⟩ <;> linarith
  · rw [max_eq_left hh]
    refine ⟨?_,?_,?_⟩ <;> linarith

theorem lp_five_initial (d v q : ℝ)
    (hd : 252900 ≤ d) (hd' : d ≤ 272100)
    (hn : d+v ≤ 584300) (hq : 529000 ≤ q) (hf : q+150 ≤ d+v) :
    lpMark d (d+v-q) q := by
  unfold lpMark
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem lp_five_parameters (a b c d k n v p e q : ℝ)
    (hs : a+b+c+d+k = 1000000) (hab : a ≤ b) (hbc : b ≤ c)
    (ha : 143900 ≤ a) (hd : 252900 ≤ d) (hk : 285900 ≤ k)
    (hn : n = a+b+d) (hv : a+b ≤ v) (hl : 551740 ≤ d+v)
    (hu : d+v ≤ q+150) (hp : p ≤ 500000) (he : q = p+e)
    (hq : q ≤ 562500) :
    551500 ≤ q ∧ 2*a+252900 ≤ n ∧ n+a ≤ 714100 ∧ n ≤ q+150 ∧
    50 ≤ q-n+200 ∧ q-n+200 ≤ 22000 ∧ q-n+200+40500 ≤ e := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem lp_five_adaptive (a n q : ℝ)
    (hd : 2*a+252900 ≤ n) (hk : n+a ≤ 714100) (hq : q ≤ 562500) :
    59300 ≤ min 62500 (min ((1999800-q-n-3*a)/7) ((275800-a)/2)) := by
  refine le_min ?_ (le_min ?_ ?_) <;> linarith

theorem lp_five_prefix (d q f : ℝ)
    (hd : 252900 ≤ d) (hd' : d ≤ 272100)
    (hq : q ≤ 562500) (hf : 200 ≤ f) (hg : f ≤ 29000) :
    lpMark d f q := by
  unfold lpMark
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem lp_five_last (a n q r : ℝ)
    (hr : q-n+200 ≤ r)
    (hg : r ≤ min 62500 (min ((1999800-q-n-3*a)/7) ((275800-a)/2))) :
    200 ≤ n+r-q ∧ r ≤ 62500 ∧ q+n+3*a+7*r ≤ 1999800 ∧
    a+2*r ≤ 275800 := by
  simp only [le_min_iff] at hg
  rcases hg with ⟨h₁,h₂,h₃⟩
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem lp_integer_split (u p D G : ℕ)
    (hu : u ≤ D) (hp : p ≤ G) (h : D < u*p) :
    (D < p ∧ p ≤ G) ∨ (p ≤ D ∧ D < u*p ∧ u*p ≤ D*D) := by
  rcases lt_or_ge D p with hh|hh
  · exact Or.inl ⟨hh,hp⟩
  · exact Or.inr ⟨hh,h,Nat.mul_le_mul hu hh⟩

theorem lp_column_counts (g r t c : ℝ)
    (hg : 59300 ≤ g) (hr : 0 ≤ r) (ht : 1 ≤ t)
    (hb : r*g < 500000) (he : t*g+c ≤ 62500) (hc : 0 ≤ c) :
    r < 9 ∧ t < 2 ∧ c ≤ 3200 := by
  have hr' := mul_le_mul_of_nonneg_left hg hr
  have ht' := mul_le_mul_of_nonneg_left hg (show 0 ≤ t by linarith)
  refine ⟨?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
