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


theorem productLatticeBasis (p z u v : ℤ) :
    z*u+p*v-z*u=p*v := by ring

theorem productLatticeDet (p z u v w y : ℤ) :
    u*(z*w+p*y)-w*(z*u+p*v)=p*(u*y-w*v) := by ring

theorem productLatticePreimage (p z u v d k h : ℤ)
    (a : u=d*k) (b : v=d*h) : z*u+p*v=d*(z*k+p*h) := by
  rw [a,b]; ring

theorem productLatticeArea (s M : ℝ) (hs : 0 < s) :
    (M/Real.sqrt s)^2=M^2/s := by rw [div_pow, Real.sq_sqrt hs.le]

theorem productLatticeRow (s M S : ℝ) (hs : 2 ≤ s) (hu : s ≤ 2*S) :
    (s+1)*(M^2/s+S^2) ≤ 2*M^2+3*S^3 := by
  have h1 : (s+1)*(M^2/s) ≤ 2*M^2 := by
    rw [← mul_div_assoc, div_le_iff₀ (by linarith : 0<s)]
    nlinarith [mul_le_mul_of_nonneg_right hs (sq_nonneg M)]
  have h2 : s+1 ≤ 3*S := by linarith
  nlinarith [mul_le_mul_of_nonneg_right h2 (sq_nonneg S)]

theorem productLatticeCorrection (M S : ℝ) (hs : 0 < S) :
    S^2*((M/S)^2+S^2)=M^2+S^4 := by field_simp

theorem productLatticePrimeCount (s t : ℝ) (hs : 2 ≤ s) (ht : 2 ≤ t) :
    (s+1)*(t+1) ≤ 9/4*s*t := by nlinarith

theorem productLatticeEllipse (C V : ℝ) (hv : 0<V) :
    (C*Real.sqrt V)^2=C^2*V := by rw [mul_pow, Real.sq_sqrt hv.le]

theorem productLatticeDual (s t K E y : ℝ) (hs : 0<s) (ht : 0<t)
    (hy : 0<y) (he : y^2 ≤ K*E*y) : y/(s*t) ≤ K*E/(s*t) := by
  apply div_le_div_of_nonneg_right _ (by positivity)
  apply le_of_mul_le_mul_right _ hy
  nlinarith

end GoldbachCollab.MajorBridge
end
