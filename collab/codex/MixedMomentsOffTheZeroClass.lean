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


theorem nonzeroMixedNoPivot (d q v : ℝ) (hv : 0 < v)
    (hv1 : 1 ≤ v) (hq : 0 ≤ q) (hd : q ≤ d) :
    d^2+q^2/v ≤ d^2+d*q := by
  have : q^2/v ≤ d*q := by
    rw [div_le_iff₀ hv]
    have h := mul_nonneg (sub_nonneg.mpr hv1) (mul_nonneg (hq.trans hd) hq)
    nlinarith [mul_nonneg hq (sub_nonneg.mpr hd)]
  linarith

theorem nonzeroMixedBefore (d q h v r : ℝ)
    (hr : 0 ≤ r) (hv : 0 ≤ v) (hd : 0 ≤ d) (hb : d ≤ q*h) :
    d^2*(v*r) ≤ d*(q*(h*v)*r) := by
  have := mul_nonneg (sub_nonneg.mpr hb) (mul_nonneg hd (mul_nonneg hv hr))
  linarith

theorem nonzeroMixedAfter (d q h v r : ℝ)
    (hv : 0 < v) (hq : 0 ≤ q) (hh : 0 ≤ h) (hr : 0 ≤ r)
    (hb : q*h ≤ d) :
    (q*(h*v))^2/v*r ≤ d*(q*(h*v)*r) := by
  rw [div_mul_eq_mul_div, div_le_iff₀ hv]
  have hw := mul_nonneg (sub_nonneg.mpr hb)
    (mul_nonneg (mul_nonneg (mul_nonneg hq hh) (sq_nonneg v)) hr)
  linarith

theorem nonzeroMixedReduction (k b c n s t : ℤ)
    (he : s*t=1+b*c*n) : s*(k*t)=k+c*(k*b*n) := by
  linear_combination k*he

theorem nonzeroMixedRays (x c b : ℤ) (h : 0 < x) (g : x < c) :
    x-b*c ≠ 0 := by
  by_cases hb : b ≤ 0
  · have hn := mul_nonpos_of_nonpos_of_nonneg hb (by linarith : 0 ≤ c)
    linarith
  · have hh : 1 ≤ b := by exact Int.add_one_le_of_lt (lt_of_not_ge hb)
    have hw := mul_nonneg (sub_nonneg.mpr hh) (by linarith : 0 ≤ c)
    linarith

theorem nonzeroMixedGcdCost (C B Q : ℝ) (hb : B ≠ 0) :
    B*((C/B)^2+(C/B)*Q)=C^2/B+C*Q := by field_simp

theorem nonzeroMixedPrimeScale (N S : ℝ) (hn : N ≠ 0) (hs : S ≠ 0) :
    ((N*S)^2+(N*S)*S^2)/(N*S)^2=1+S/N := by field_simp

theorem nonzeroMixedRowExponent (z s q : ℝ) :
    s-z-(z+s-q)=q-2*z := by ring

theorem nonzeroMixedLowFrequency (z q : ℝ)
    (hz : 28995/100000 ≤ z) (hq : q ≤ 5625/10000) :
    q-2*z+119/10000 ≤ -(55/10000) := by linarith

end GoldbachCollab.MajorBridge
end
