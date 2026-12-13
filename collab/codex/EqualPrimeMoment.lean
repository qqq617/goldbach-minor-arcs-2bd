import Mathlib.Data.Nat.Prime.Basic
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


theorem epm_first {ι : Type*} (a : Finset ι) (x : ι → ℝ) (P K : ℝ)
    (hc : (a.card : ℝ) ≤ P) (hr : ∑ i ∈ a, x i ^ 2 ≤ K) :
    (∑ i ∈ a, x i)^2 ≤ P*K := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq a (fun _ => (1:ℝ)) x
  have hs : 0 ≤ ∑ i ∈ a, x i ^ 2 :=
    Finset.sum_nonneg (fun i _ => sq_nonneg _)
  simp only [one_pow, one_mul, Finset.sum_const, nsmul_eq_mul, mul_one] at h
  exact h.trans (mul_le_mul hc hr hs (by exact le_trans (by positivity) hc))

theorem epm_dvd (A g a k : ℕ) (p : a.Prime) (h : ¬ a ∣ A) :
    a ∣ A*g*k ↔ a ∣ g ∨ a ∣ k := by
  rw [p.dvd_mul,p.dvd_mul,or_iff_right h]

theorem epm_quot (A g k a : ℕ) (h : a ∣ k) :
    A*g*k/a=A*g*(k/a) := by
  exact Nat.mul_div_assoc (A*g) h

theorem epm_lambda (A g H S a v c j k : ℝ)
    (hv : 0 < v) (hs : 0 < S) (hh : 0 < H) (hc : 0 < c) :
    (A*g*a*H*S*j/c^2) * ((k/v)/(H*S/v))=A*g*a*k*j/c^2 := by
  field_simp

theorem epm_bounds (s p f r : ℝ) (hp : 0 ≤ p)
    (h : f+3*p/2+r ≤ 3*s/4) :
    f+(r-p) ≤ 3*s/4 := by
  linarith
end GoldbachCollab.MajorBridge
end
