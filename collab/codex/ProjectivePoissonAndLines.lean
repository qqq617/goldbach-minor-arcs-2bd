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

theorem ppl_center {ι R : Type*} [CommRing R] [DecidableEq ι]
    (S : Finset ι) (f : ι → R) (p : R) (b : ι) (hb : b ∈ S)
    (h : ∑ i ∈ S, f i = 0) :
    (∑ i ∈ S, f i*((if i = b then p else 0)-1)) = p*f b := by
  simp only [mul_sub, sum_sub_distrib, mul_one, h, sub_zero,
    mul_ite, mul_zero, sum_ite_eq', hb, ite_true]
  exact mul_comm _ _

theorem ppl_origin {ι R : Type*} [CommRing R] (S : Finset ι)
    (f : ι → R) (p : R) (h : ∑ i ∈ S, f i = 0) :
    (∑ i ∈ S, f i*(p-1)) = 0 := by
  rw [← sum_mul,h,zero_mul]

theorem ppl_line {R : Type*} [Field R] (a b v : R) (hb : b ≠ 0) :
    a+b*v = 0 ↔ v = -a/b := by
  rw [eq_div_iff hb]
  constructor
  · intro h
    linear_combination h
  · intro h
    linear_combination h

theorem ppl_scalar {R : Type*} [Field R] (x y t : R) (ht : t ≠ 0) :
    (t*x)/(t*y) = x/y := by rw [mul_div_mul_left _ _ ht]

theorem ppl_dims (c z m : ℝ) (hc : 0 < c) (hz : 0 < z) (hm : 0 < m) :
    (c^2*z/m)*(m/(c*z)) = c ∧
    (c^2*z/m)*(m/(c*z))^2*z/(c^2*z) = m/(c^2*z) ∧
    m/(m/(c*z)*z) = c := by
  constructor
  · field_simp
  constructor <;> field_simp

theorem ppl_slice (y x t : ℝ) :
    (-t*y)*x+t*(y*x) = 0 := by ring

theorem ppl_error (c c' i j a b e d : ℝ)
    (ha : |a-c*i| ≤ e) (hb : |b-c'*i| ≤ d)
    (hj : 0 ≤ j) (h : j*c' = c) :
    |a-j*b| ≤ e+j*d := by
  rw [abs_le] at ha hb ⊢
  have hh : j*(c'*i)=c*i := by rw [← mul_assoc,h]
  constructor <;> nlinarith [mul_le_mul_of_nonneg_left hb.1 hj,
    mul_le_mul_of_nonneg_left hb.2 hj]

theorem ppl_divisor (x c n : ℤ) (p : ℕ) (hx : ¬ (c ∣ x)) :
    x+c*n ≠ 0 ∧ ((p:ℤ) ∣ x+c*n → (p:ℤ) ∣ -(x+c*n)) := by
  constructor
  · intro h
    exact hx ⟨-n,by linear_combination h⟩
  · exact fun h => dvd_neg.mpr h
end GoldbachCollab.MajorBridge
end
