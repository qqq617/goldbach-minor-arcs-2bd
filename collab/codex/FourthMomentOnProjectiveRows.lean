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

theorem fpr_algebra (s c h m : ℝ)
    (hs : 0 < s) (hc : 0 < c) (hh : 0 < h) (hm : 0 < m) :
    let v := s/h
    let d := s^4/(c*v)
    let x := d*v
    s^4/(c^2*v)*s^2*(m*h)*(1+m*h*s^2/(d*x)) =
          (m*h)^2*(1+s^5/(c^2*m)) := by
  dsimp
  field_simp
  ring

theorem fpr_widths (s c h : ℝ) (hs : 0 < s) (hh : 0 < h)
    (hl : s*h ≤ c) (hr : c ≤ s^3) :
    let v := s/h
    let d := s^4/(c*v)
    s^2 ≤ c*v ∧ d ≤ s^2 ∧ s ≤ d*v := by
  have hc : 0 < c := lt_of_lt_of_le (mul_pos hs hh) hl
  dsimp
  refine ⟨?_,?_,?_⟩
  · field_simp
    linarith
  · field_simp
    linarith
  · field_simp
    linarith

theorem fpr_line (s h m : ℝ) (hs : 0 < s) (hm : 0 ≤ m) (hm' : m ≤ s)
    (hh : 0 < h) (hh' : h ≤ s) :
    (s/h)/s^4*(m*h)^4 ≤ (m*h)^2 := by
  have ha : m^2*h ≤ s^3 := by
    calc
      _ ≤ s^2*s := mul_le_mul (by nlinarith) hh' hh.le (sq_nonneg s)
      _ = _ := by ring
  have ht : (s/h)/s^4*(m*h)^4 = (m*h)^2 * ((m^2*h)/s^3) := by field_simp
  rw [ht]
  exact mul_le_of_le_one_right (sq_nonneg _) ((div_le_one (by positivity)).mpr ha)

theorem fpr_same (m h : ℝ) (hm : 1 ≤ m)
    (hsm : h ≤ m) : m*h^3 ≤ (m*h)^2 := by
  have h : 0 ≤ m*h^2 := mul_nonneg (by linarith) (sq_nonneg _)
  nlinarith [mul_le_mul_of_nonneg_left hsm h]

theorem fpr_pair {a b s t : ℤ} (h : ¬ (s ∣ a*t)) :
    ¬ (s*t ∣ a*t-b*s) := by
  rintro ⟨z,hz⟩
  exact h ⟨t*z+b,by linear_combination hz⟩

theorem fpr_phase (a b r u c l : ℤ)
    (h : r = (a-b)*u+l) (v : ℤ)
    (hi : u*c = 1+v) :
    r*c-(a-b) = (a-b)*v+l*c := by
  linear_combination c*h + (a-b)*hi

theorem fpr_offline (s c x j : ℤ) (hc : ¬ (c ∣ x)) (h : s ∣ x+c*j) :
    s ∣ x+c*j ∧ x+c*j ≠ 0 := by
  refine ⟨h,?_⟩
  intro he
  exact hc ⟨-j,by linear_combination he⟩

theorem fpr_four (a b : ℝ) :
    6*a*b ≤ a^2/2+18*b^2 := by
  nlinarith [sq_nonneg (a-6*b)]
end GoldbachCollab.MajorBridge
end
