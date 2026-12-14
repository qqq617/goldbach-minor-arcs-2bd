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

theorem smm_phase {s c k a b x : ℤ} (ha : a*s = 1+c*x)
    (hb : k*c ∣ b*s-1) :
    c ∣ b-a := by
  obtain ⟨v,hv⟩ := hb
  exact ⟨a*k*v-b*x,by linear_combination a*hv - b*ha⟩

theorem smm_lift (k c x a b t : ℤ) (h : b-a = c*t) :
    k*x*b = k*x*a+k*c*(x*t) := by linear_combination k*x*h

theorem smm_div (k c x : ℤ) (hk : k ≠ 0) :
    k*c ∣ k*x ↔ c ∣ x := by
  constructor
  · rintro ⟨v,hv⟩
    refine ⟨v, mul_left_cancel₀ hk ?_⟩
    rw [hv,mul_assoc]
  · rintro ⟨v,hv⟩
    exact ⟨v,by rw [hv,mul_assoc]⟩

theorem smm_balance (s c m k : ℝ) (hc : 0 < c) (hk : 0 < k)
    (hm : 0 < m) (h : s^5 = k^2 * c^2 * m) :
    1+s^5/((k*c)^2*m) = 2 := by
  rw [h]
  field_simp
  ring

theorem smm_volume (c k : ℝ) (hk : 0 < k) :
    (c*k)^2/k = k*c^2 := by field_simp

theorem smm_multiplicity (k u n m : ℤ) (h : n=k*u*m) :
    k ∣ n ∧ u ∣ n := by
  rw [h]
  exact ⟨⟨u*m,by ring⟩,⟨k*m,by ring⟩⟩

theorem smm_finite {ι : Type*} (S : Finset ι) (w : ι → ℝ) (z : ℝ)
    (hw : ∀ i ∈ S, w i = z) :
    ∑ i ∈ S, w i = (S.card:ℝ)*z := by
  rw [sum_congr rfl hw, sum_const, nsmul_eq_mul]

theorem smm_exponents (m h c s k : ℝ)
    (hm : 0 ≤ m) (hh : 0 ≤ h) (hc : s+h ≤ c)
    (h₂ : 2*k = 5*s-m-2*c) :
    4*k ≤ 6*s ∧ 2*(c+k) ≤ 5*s ∧ 5*s-2*(c+k)-m=0 := by
  refine ⟨?_,?_,?_⟩ <;> linarith
end GoldbachCollab.MajorBridge
end
