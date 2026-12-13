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

theorem zdt_rank_one (a b x y : ℤ) :
    (b*x)*(a*y) - (a*x)*(b*y) = 0 := by ring

theorem zdt_unit_test (a b x y t c : ℤ) :
    (c ∣ t*(a*x)-b*x ∧ c ∣ t*(a*y)-b*y) ↔
     (c ∣ (t*a-b)*x ∧ c ∣ (t*a-b)*y) := by
  rw [sub_mul,sub_mul,mul_assoc,mul_assoc]

theorem zdt_short_label (t p v r a j : ℤ) (h : v*r*a-t=p*j) :
    v*r ∣ p*j+t := by
  rw [← h, sub_add_cancel]
  exact dvd_mul_right _ _

theorem zdt_step (h g u v : ℝ) (hu : 0 < h) (hv : 0 < g)
    (hw : h ≤ u) (hz : g ≤ v) (X R : ℝ) (hx : 0 ≤ X) :
    1/(u*v)+X/v+R ≤ 1/(h*g)+X/g+R := by
  have hm := mul_le_mul hw hz hv.le (le_trans hu.le hw)
  have hp := one_div_le_one_div_of_le (mul_pos hu hv) hm
  exact add_le_add_left (add_le_add hp (div_le_div_of_nonneg_left hx hv hz)) R

theorem zdt_min_square (a b c r : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hr : 0 ≤ r) :
    min r (a+b+c)^2 ≤ 3*(a^2 + min r b ^2 + min r c ^2) := by
  have h : min r (a+b+c) ≤ a+min r b+min r c := by
    rcases le_total r b with h|h
    · rw [min_eq_left h]
      linarith [min_le_left r (a+b+c),le_min hr hc]
    rw [min_eq_right h]
    rcases le_total r c with t|t
    · rw [min_eq_left t]
      linarith [min_le_left r (a+b+c)]
    rw [min_eq_right t]
    exact min_le_right _ _
  have hn : 0 ≤ min r (a+b+c) := le_min hr (by linarith)
  nlinarith [sq_nonneg (a-min r b),sq_nonneg (a-min r c),
    sq_nonneg (min r b-min r c),pow_le_pow_left₀ hn h 2]

#print axioms zdt_rank_one
#print axioms zdt_unit_test
#print axioms zdt_short_label
#print axioms zdt_step
#print axioms zdt_min_square

end GoldbachCollab.MajorBridge
end
