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

theorem ssc_exponent {u v w : ℕ} (hw : w ≤ u+v) :
    (if 3 ≤ w then w else 0) ≤ (if 3 ≤ u then u else 0) + 3*v := by
  split_ifs <;> omega

theorem ssc_drop (a b f t d : ℝ) (hf : f ≤ 1+d) (hb : b ≤ t+3*d)
    (ha : f = a+b) : b+a/4 ≤ (1+3*t)/4+5*d/2 := by linarith

theorem ssc_cube_margin (s t d : ℝ) (hs : s > (1+3*t)/4)
    (hd : d ≤ (s-(1+3*t)/4)/5) : s > (1+3*t)/4+5*d/2 := by linarith

theorem ssc_prime_limit (a b p : ℝ) (ha : a < b) (hp : p ≤ (b-a)/10000) :
    1000*p < (b-a)/3 ∧ (b-a)/3 < (a+b)/2-a := by constructor <;> linarith

theorem ssc_burgess (r d t : ℝ) (hr : 0 < r) (hd : 1 < r*d)
    (ht : t < d/(4*r)) : -d/r+1/(4*r^2)+t < -(d/(2*r)) := by
  field_simp at ht ⊢
  nlinarith [mul_lt_mul_of_pos_right ht hr]

theorem ssc_bad_general (u b H f : ℝ) (hh : b-u/16 ≤ H)
    (hf : f ≤ 3*b-u/2) : -H/3 + f/9 ≤ -(5*u/144) := by linarith

theorem ssc_bad_free (u b H f : ℝ) (hh : b-u/16 ≤ H)
    (hf : f ≤ 4*b-u/2) : f/4 ≤ H-u/16 := by linarith

theorem ssc_grid (a c h t L : ℝ) (ha : h*L < |a|) (hc : |c-a| ≤ h*L/4)
    (ht : t ≤ 5*h/4) (hL : 0 ≤ L) : t*L/2 < |c| := by
  have hm := mul_le_mul_of_nonneg_right ht hL
  have he := abs_sub_abs_le_abs_sub a c
  rw [abs_sub_comm a c] at he
  linarith [abs_nonneg (c-a)]

theorem ssc_share (u b d f m : ℝ) (hd : d ≤ u/4) (hf : 3*b-u/2 < f)
    (hm : f ≤ d+m) : 3*b-3*u/4 < m := by linarith

theorem ssc_moment {ι : Type*} (S : Finset ι) (f : ι → ℝ) (V : ℝ)
    (h : ∀ i ∈ S, V ≤ f i) : S.card * V ≤ ∑ i ∈ S, f i := by
  simpa only [Finset.sum_const, nsmul_eq_mul] using
    (Finset.sum_le_sum h : ∑ _i ∈ S, V ≤ ∑ i ∈ S, f i)

end GoldbachCollab.MajorBridge
end
