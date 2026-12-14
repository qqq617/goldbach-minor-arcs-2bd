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

theorem completeBothCRT (i r Q p j x A k a b : ℤ) (h : p*a+Q*b=1)
    (u : ℤ) :
    (i*r+j*Q)*x+A*k*u =
      p*a*(i*r*x+A*k*u)+Q*b*((i*r+j*Q)*x+A*k*u)
          + p*Q*(a*j*x) := by
  linear_combination -((i*r+j*Q)*x+A*k*u)*h

theorem completeBothJ (i r Q j b : ℤ) :
    (i*r+j*Q)*b=i*r*b+j*Q*b := by ring

theorem completeBothRealShift (N j Q p i r : ℝ)
    (hp : 0 < p) (hq : 0 < Q) :
    N*(j/p+i*r/(p*Q))=N*(i*r+j*Q)/(p*Q) := by
  field_simp
  ring

theorem completeBothOneZero (p B Q k a : ℝ)
    (hp : 0 < p) (hb : 4*p < B) (hq : 0 < Q)
    (hk : |k| ≤ Q/4) (ha : |B*(a+k/Q)/p| ≤ 1) :
    |a| < 1 := by
  have h0 : 0 < B := by linarith
  have he : |k/Q| ≤ 1/4 := by
    rw [abs_div,abs_of_pos hq,div_le_iff₀ hq]
    linarith
  rw [abs_div,abs_of_pos hp,div_le_iff₀ hp,abs_mul,abs_of_pos h0] at ha
  have hh : |a+k/Q| < 1/4 := by nlinarith
  rw [abs_lt] at hh ⊢
  rw [abs_le] at he
  constructor <;> linarith

theorem completeBothInject (Q r i i' j j' : ℤ)
    (hq : 0 < Q) (h : (i-i')*r=(j'-j)*Q)
    (hk : Q ∣ i-i') (hi : |i-i'|<Q) :
    i=i' ∧ j=j' := by
  rcases hk with ⟨t,ht⟩
  have hz : t=0 := by
    by_contra he
    have hpos := abs_pos.mpr he
    have hue : 1 ≤ |t| := by omega
    rw [ht,abs_mul,abs_of_pos hq] at hi
    nlinarith
  rw [hz,mul_zero] at ht
  rw [ht,zero_mul] at h
  have hn := (mul_eq_zero.mp h.symm).resolve_right (ne_of_gt hq)
  constructor <;> linarith

theorem completeBothNormalization (P S Q F N B : ℝ)
    (hp : 0 < P) (hs : 0 < S) (hq : 0 < Q) :
    (F/Q)*(N/(P*S))*(B/(P*S))=(F*N*B/(P*S))/(P*S*Q) := by
  field_simp

theorem completeBothArea (N P S V : ℝ)
    (hp : 0 < P) (hs : 0 < S) (hn : 0 < N) :
    (N/P)*N*(P*S*V)/(P*S)=N^2*V/P ∧
    (P*S^3/N)/(S^2)=P*S/N := by
  constructor <;> field_simp

end GoldbachCollab.MajorBridge
end
