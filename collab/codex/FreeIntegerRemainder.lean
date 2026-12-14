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


/- All left/right exponents here are in millionths, including g=10^6/48. -/
def fiMark (s f q : ℝ) : Prop :=
  150 ≤ f ∧ 3*f+2*q-s ≤ 999800 ∧
  4*q+5*f+2*s ≤ 2999200 ∧ 2*q+2*f+3*s ≤ 1999600 ∧ s ≤ 279000

def fiInner (t f q : ℝ) : Prop :=
  150 ≤ f ∧ 3*(q+f) ≤ 1999600 ∧ 3*f+2*q-t ≤ 999800 ∧
  192*(q+f)+288*t+7000000 ≤ 192*999800 ∧
  192*(q+f)+288*t+7000000+128*(250000-t) ≤ 192*999800

theorem fi_above_four (x y z w q : ℝ)
    (hx : 142840 ≤ x) (hy : y ≤ 245000) (hw : w ≤ 354600)
    (hz : w ≤ 344200 ∨ 274750 ≤ z) (hs : x+y+z+w = 1000000)
    (hq : 529000 ≤ q) (hf : q+150 ≤ y+w) :
    fiMark y (y+w-q) q := by
  unfold fiMark
  rcases hz with hz|hz <;> refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem fi_above_five (y w q : ℝ)
    (h1 : 253800 ≤ y) (h2 : y ≤ 271100) (hq : q ≤ 562500)
    (hl : q+150 ≤ y+w) (hu : y+w ≤ q+200) :
    fiMark y (y+w-q) q := by
  unfold fiMark
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem fi_mark (y q f : ℝ) (hl : 189000 ≤ y) (hu : y ≤ 277400)
    (hq : q ≤ 562500) (h1 : 150 ≤ f) (h2 : f ≤ 21100) :
    fiMark y f q := by
  unfold fiMark
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem fi_inner (y w q f r : ℝ)
    (hu : y ≤ 189000) (hw : w ≤ 354600)
    (hq : q ≤ 562500) (hr : r ≤ 62500)
    (h1 : 150 ≤ f) (h2 : f ≤ 21100) (h : f = y+w+r-q) :
    fiInner (y+r) f q := by
  unfold fiInner
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem fi_lower_four (x y z w p : ℝ) (hp : p ≤ 500000)
    (hy : x ≤ y) (hw : z ≤ w) (h : 512000 ≤ x+w ∨ 512000 ≤ y+z) :
    12000 ≤ y+w-p := by rcases h with h|h <;> linarith

theorem fi_lower_five (y w p : ℝ)
    (hy : 253800 ≤ y) (hw : 286200 ≤ w) (hp : p ≤ 500000) :
    40000 ≤ y+w-p := by linarith

theorem fi_max_five (b c d k q : ℝ)
    (hb : 145000 ≤ b) (hc : c ≤ 155000)
    (hbc : b ≤ c) (hk : k ≤ 301500)
    (hdk : d+k ≤ q+200) (ht : b+c+d ≤ q+200) :
    290000 ≤ max (b+c) k ∧ max (b+c) k ≤ 310000 ∧
       d+max (b+c) k ≤ q+200 := by
  rcases le_total (b+c) k with h|h
  · rw [max_eq_right h]
    refine ⟨?_,?_,?_⟩ <;> linarith
  · rw [max_eq_left h]
    refine ⟨?_,?_,?_⟩ <;> linarith

theorem fi_cut (n p e q a g : ℝ) (he : e ≤ 62500) (h : q = p+e)
    (h1 : p+21100 ≤ n) (h2 : n ≤ q+150)
    (ha : a = q-n+200) (hg : 48*g = 1000000) :
    50 ≤ a ∧ a ≤ 41600 ∧ a+g+66 ≤ e ∧ a+66 ≤ 2*g ∧ q-a = n-200 := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem fi_first_hit (n q a g r : ℝ)
    (ha : a = q-n+200) (hg : 48*g = 1000000) (h1 : a ≤ r) (h2 : r ≤ a+g) :
    200 ≤ n+r-q ∧ n+r-q ≤ 21034 := by constructor <;> linarith

theorem fi_left (s a b : ℝ) (hs : s ≤ 354600)
    (hab : a+b=s) (hl : 133600 ≤ b) :
    s+46200 ≤ 3*133600 ∧ a ≤ 221000 ∧ a+46200 ≤ 2*133600 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem fi_left_ranks (t : ℝ) (h2 : 133600*t < 1000000) :
    t < 8 := by linarith

theorem fi_complete_low (x e t : ℝ) (hx : x ≤ 250000)
    (he : e ≤ 62500) (ht : 70000 ≤ t) (hu : t ≤ 140300)
    (h : t+e+200 ≤ x) :
    2*x+e ≤ 499800+t ∧ x+e+t ≤ 499800 ∧ 3*x+e+t ≤ 999800 ∧
       4*x+e ≤ 999800+t ∧ 200 ≤ x-t-e := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem fi_complete_high (x e t : ℝ)
    (hl : 142840 ≤ x) (he : e ≤ 62500) (hu : t ≤ 140300)
    (h : x ≤ t+e+200) :
    x+e ≤ 265500 ∧ 2540 ≤ x-t ∧
      3*x+4*e+t ≤ 999800 ∧ x+2*e+t ≤ 499800 ∧
      4*x+5*e ≤ 999800+t ∧ 2*x+3*e ≤ 499800+t := by
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem fi_unique (p u v : ℝ)
    (hp : 466500 ≤ p) (hu : p-u ≤ 140300) (hv : p-v ≤ 140300) :
    p < u+v := by linarith

theorem fi_signs (u v y z : ℝ) :
    (u-v/2)*(y-z/2) = u*y-(u*z+v*y)/2 + v*z/4 := by ring

end GoldbachCollab.MajorBridge
end
