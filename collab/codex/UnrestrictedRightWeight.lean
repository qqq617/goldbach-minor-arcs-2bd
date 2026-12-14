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

theorem urw_compatibility (p₁ p₂ u₁ u₂ : ℕ)
    (hp : p₁.Coprime p₂) :
    (p₂*u₁).Coprime (p₁*u₂) ↔
      p₁.Coprime u₁ ∧ p₂.Coprime u₂ ∧ u₁.Coprime u₂ := by
  rw [Nat.coprime_mul_iff_left, Nat.coprime_mul_iff_right,
    Nat.coprime_mul_iff_right]
  constructor
  · exact fun ⟨⟨_,h₁⟩,⟨h₂,h₃⟩⟩ => ⟨h₂.symm,h₁,h₃⟩
  · exact fun ⟨h₁,h₂,h₃⟩ => ⟨⟨hp.symm,h₂⟩,⟨h₁.symm,h₃⟩⟩

theorem urw_phase (p₁ p₂ u₁ u₂ m A f d z₁ z₂ : ℤ)
    (hd : d ≠ 0)
    (h₁ : p₁*m-A = d*u₁*z₁) (h₂ : p₂*m-A = d*u₂*z₂)
    (hf : p₁-p₂ = d*f) :
    p₂*u₁*z₁-p₁*u₂*z₂ = A*f := by
  apply mul_left_cancel₀ hd
  linear_combination -p₂*h₁+p₁*h₂+A*hf

theorem urw_small_multiplicity (j g r δ b c v : ℕ)
    (hj : j = g*r) (hd : δ = g*c) (hb : b = c*v) :
    b*j = δ*(r*v) := by
  rw [hj,hd,hb]
  ring

theorem urw_cross_phase (p₁ p₂ u₁ u₂ m A f d z₁ z₂ : ℤ)
    (hd : d ≠ 0)
    (h₁ : p₁*m-A = d*u₁*z₁) (h₂ : p₂*m-A = d*u₂*z₂)
    (hf : p₁-p₂ = d*f) :
    p₁*u₂ ∣ p₂*u₁*z₁-A*f := by
  refine ⟨z₂, ?_⟩
  linear_combination urw_phase p₁ p₂ u₁ u₂ m A f d z₁ z₂ hd h₁ h₂ hf

theorem urw_mass (p q d : ℝ) :
    (p-q)^2 ≤ 2*p^2+2*q^2 ∧
    (p-d)^2+(q-d)^2 = 2*((p+q)/2-d)^2+(p-q)^2/2 := by
  constructor
  · linarith [sq_nonneg (p+q)]
  · ring

theorem urw_interval (x p e : ℝ)
    (hx : x ≤ 145820) (hp : p ≤ 500000) (he : e ≤ 62500) :
    x+p+e ≤ 708320 ∧ 2*p ≤ 1000000 ∧
    (64000 ≤ x → 1500 ≤ x-e) ∧
    (x ≤ 64000 → x+e ≤ 126500) := by
  repeat' apply And.intro
  all_goals intros
  all_goals linarith

theorem urw_rescale (x p e v : ℝ) (hv : 0 ≤ v) (hp : p ≤ 500000) :
    p-v+(e+v) = p+e ∧ x-(e+v) = x-e-v ∧
    x+2*(p-v)+(e+v)-1000000 = (x+2*p+e-1000000)-v ∧
    x-(e+v) ≤ 2*x-(x+2*(p-v)+(e+v)-1000000) ∧
    x-(e+v)+(x+2*(p-v)+(e+v)-1000000) ≤ 2*x-2*v := by
  repeat' apply And.intro
  all_goals linarith

theorem urw_log_diagonal (B δ N P M T : ℝ)
    (hδ : 0 < δ) (hp : 0 < P) (hn : 0 < N) (hm : 0 < M) (ht : 0 < T) :
    (N/(P*δ*T))*(P*δ*(B/δ)^2/M)/N^2 = B^2/(M*N*T*δ^2) := by
  field_simp

theorem urw_small_diagonal (B E N M : ℝ)
    (he : 0 < E) (hn : 0 < N) (hm : 0 < M) :
    (B^2*E^2/M)/(N*E)^2 = B^2/(M*N)/N := by
  field_simp

theorem urw_low_thresholds (x p e : ℝ)
    (hp : p ≤ 500000) (he : e ≤ 62500) (hu : x ≤ 139380) :
    (p+e ≤ 545000 → 96*(6*x+2*(p+e)-1999700)+7000000 ≤ 0) ∧
    (x ≤ 133920 → 7*x+2*p+e ≤ 1999950) ∧
    (x ≤ 138350 → 14*x+e ≤ 1999400) ∧
    13*x+4*p+3*e ≤ 3999440 ∧ 97*x+7*e ≤ 14*999720 ∧
    (x ≤ 138350 → p+e ≤ 547000 → 96*(6*x+2*(p+e)-1999700)+7000000 ≤ 0) ∧
    (x ≤ 133920 → p+e ≤ 555000 → 96*(6*x+2*(p+e)-1999700)+7000000 ≤ 0) := by
  repeat' apply And.intro
  all_goals intros
  all_goals linarith

#print axioms urw_compatibility
#print axioms urw_phase
#print axioms urw_small_multiplicity
#print axioms urw_cross_phase
#print axioms urw_mass
#print axioms urw_interval
#print axioms urw_rescale
#print axioms urw_log_diagonal
#print axioms urw_small_diagonal
#print axioms urw_low_thresholds

end GoldbachCollab.MajorBridge
end
