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


theorem bandAuxiliaryFactor (D d Z : ℝ)
    (hd : 0 < d) (hD : 0 < D) (hZ : 0 < Z) :
    (D/d)/(Z/d)=1/(Z/D) := by field_simp

theorem bandPrimitiveScale (C N G K : ℝ)
    (hc : 0 < C) (hn : 0 < N) (hg : 0 < G) (hk : 0 < K) :
    (C*N/G)/C=N/G ∧ (C*N/G)/(K*N)=C/(K*G) ∧
    C*(K*N)/(C*N/G)=K*G := by
  refine ⟨?_, ?_, ?_⟩ <;> field_simp

theorem bandIntegralDet (Q a b r p n H L : ℤ)
    (hr : L ∣ r) (hp : L ∣ p)
    (hh : H=Q*a*p+b*r-n*r*p) : L ∣ H := by
  obtain ⟨x,hx⟩ := hr
  obtain ⟨y,hy⟩ := hp
  exact ⟨Q*a*y+b*x-n*x*p, by linear_combination hh + Q*a*hy + (b-n*p)*hx⟩

theorem bandCoprimeDet (Q a b r p n H L : ℤ)
    (hr : L ∣ r) (hq : L ∣ Q)
    (hh : H=Q*a*p+b*r-n*r*p) : L ∣ H := by
  obtain ⟨x,hx⟩ := hr
  obtain ⟨y,hy⟩ := hq
  exact ⟨y*a*p+b*x-n*x*p, by linear_combination hh + a*p*hy + (b-n*p)*hx⟩

theorem bandNotAtZero (f : ℝ → ℝ) (t U Z : ℝ)
    (hz : 0 < Z)
    (hzero : f 0=0) (hs : ∀ x, f x ≠ 0 → |x| ≤ U)
    (e : f (Z*t) ≠ 0) :
    t ≠ 0 ∧ Z*|t| ≤ U := by
  constructor
  · intro h
    apply e
    simpa [h] using hzero
  · have ht := hs _ e
    rwa [abs_mul, abs_of_pos hz] at ht

theorem bandLowerProduct (Z U H M : ℝ)
    (hz : 0 < Z) (hm : 0 < M) (hh : 1 ≤ H)
    (h : Z*H/M ≤ U) : Z ≤ U*M := by
  have hu := (div_le_iff₀ hm).mp h
  nlinarith

theorem bandShiftedPhase (u v a b Q w : ℝ)
    (hu : 0 < u) (hv : 0 < v) :
    Q*(a/u)+b/v-w=(Q*a*v+b*u-w*u*v)/(u*v) := by
  field_simp

theorem bandZeroModeCost (K N S H G F : ℝ)
    (hn : 0 < N) (hf : 0 < F) (hs : 0 < S) :
    (G^2/(F*N^2*S^3))*((S*H)^2*(K*N))=K*G^2*H^2/(F*(N*S)) := by
  field_simp

end GoldbachCollab.MajorBridge
end
