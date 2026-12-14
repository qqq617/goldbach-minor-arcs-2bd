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

theorem lineSmoothIncidence (d b l r A : ℤ) :
    (l*r ∣ d*b-A) ↔ ∃ n : ℤ, d*b-l*r*n=A := by
  constructor
  · rintro ⟨n,h⟩
    exact ⟨n, by linarith⟩
  · rintro ⟨n,h⟩
    exact ⟨n, by linarith⟩

theorem lineSmoothUniqueLabel (d b l r n n' A : ℤ)
    (hl : 0 < l) (hr : 0 < r)
    (h : d*b-l*r*n=A) (h' : d*b-l*r*n'=A) : n=n' := by
  apply mul_left_cancel₀ (show l*r ≠ 0 by positivity)
  linarith

theorem lineSmoothException (d b l r n A i : ℤ)
    (h : d*b-l*r*n=A) (h0 : n=d*i) : d ∣ A := by
  refine ⟨b-l*r*i,?_⟩
  rw [h0] at h
  linear_combination -h

theorem lineSmoothDivisors (d b l r n A k x y : ℤ)
    (h : d*b-l*r*n=A) (hd : d=k*x) (hn : n=k*y) : k ∣ A := by
  refine ⟨x*b-l*r*y,?_⟩
  rw [hd,hn] at h
  linear_combination -h

theorem lineSmoothDirection (d n t g A x y : ℤ)
    (h : d*x-n*y=A*g) (ht : t ∣ d) (ht' : t ∣ n) : t ∣ A*g := by
  rw [← h]
  exact dvd_sub (dvd_mul_of_dvd_left ht x) (dvd_mul_of_dvd_left ht' y)

theorem lineSmoothVolume (N P S V : ℝ) (hp : 0 < P) (hs : 0 < S) :
    P*S*N*(P*S*V)/(P*S)=N*P*S*V := by
  field_simp

theorem lineSmoothRatio (F N S H : ℝ)
    (hf : 0 < F) (hn : 0 < N) (hs : 0 < S) :
    (S^2*H^2/N)/(F*S^2)=H^2/(N*F) := by field_simp

theorem lineSmoothZeroGap (z f h : ℝ)
    (hz : 0.28995 ≤ z) (hf : 0.02734 ≤ f) (hh : h ≤ 0.152735) :
    2*h-z-f ≤ -0.01182 := by linarith

end GoldbachCollab.MajorBridge
end
