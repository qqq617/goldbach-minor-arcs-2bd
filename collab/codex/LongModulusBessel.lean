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

theorem lmb_left_unique {r v r' v' : ℕ} (hr : Nat.Prime r) (hr' : Nat.Prime r')
    (hv' : Nat.Prime v') (hlt : r < v) (hlt' : r' < v')
    (heq : r*v = r'*v') : r = r' ∧ v = v' := by
  have hd : r ∣ r'*v' := heq ▸ dvd_mul_right _ _
  have he : r = r' := by
    rcases hr.dvd_mul.mp hd with a|a
    · exact (Nat.prime_dvd_prime_iff_eq hr hr').mp a
    · have h : r = v' := (Nat.prime_dvd_prime_iff_eq hr hv').mp a
      rw [← h, mul_comm r' r] at heq
      have h' := Nat.eq_of_mul_eq_mul_left hr.pos heq
      omega
  subst r'
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_left hr.pos heq⟩

theorem lmb_one_row (A q z u x : ℕ) (hq : 0 < q)
    (hz : x+q*z = A) (hu : x+q*u = A) : z = u :=
  Nat.eq_of_mul_eq_mul_left hq (Nat.add_left_cancel (hz.trans hu.symm))

theorem lmb_zero_fiber (p A q z : ℕ) (hA : ¬ p ∣ A) (hz : p ∣ z) :
    ¬ A ≡ q*z [MOD p] := by
  intro h
  have hf : q*z ≡ 0 [MOD p] := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right hz q)
  exact hA (Nat.modEq_zero_iff_dvd.mp (h.trans hf))

theorem lmb_large_column (j k : ℝ) (hj : j ≤ 1/10) (hq : 13/20 < j+k) :
    11/20 < k := by linarith

theorem lmb_gram (a b : ℝ) (ha : a ≤ 1/100) (hb : 11/20 ≤ b) :
    1/2+2*a < b-a := by linarith

theorem lmb_room (β ρ q y g r : ℝ) (hb : ρ < β) (hq : q ≤ 1-β)
    (hl : y+g+r ≤ (β-ρ)/4) :
    1-q-y-g-r > (ρ+β)/2 := by linarith

theorem lmb_interval (S k u h : ℝ) (hS : 0 ≤ S) (hk : 0 < k)
    (hu : k ≤ u) (hh : u-k ≤ h*k) : 0 ≤ S/k-S/u ∧ S/k-S/u ≤ h*(S/k) := by
  have hu' : 0 < u := by linarith
  have hh' : 0 ≤ h := nonneg_of_mul_nonneg_left (by linarith : 0 ≤ h*k) hk
  constructor
  · exact sub_nonneg.mpr (div_le_div_of_nonneg_left hS hk hu)
  · field_simp
    nlinarith [mul_le_mul_of_nonneg_left hh hS,
      mul_le_mul_of_nonneg_left hu (mul_nonneg hh' hS)]

theorem lmb_partial (a b d t : ℝ) (ha : |a| ≤ d) (hb : |b| ≤ d*t) :
    |a-b| ≤ d*(1+t) := by
  have h := abs_sub a b
  linarith

theorem lmb_join {ι : Type*} (S : Finset ι) (h b : ι → ℝ) :
    (∑ i ∈ S, Real.sqrt (h i)*Real.sqrt (b i))^2 ≤
        (∑ i ∈ S, |h i|)*(∑ i ∈ S, |b i|) := by
  have h1 := Finset.sum_mul_sq_le_sq_mul_sq S (fun i => Real.sqrt (h i))
    (fun i => Real.sqrt (b i))
  refine h1.trans (mul_le_mul ?_ ?_ (by positivity) (by positivity))
  all_goals
    refine Finset.sum_le_sum fun i _ => ?_
    rw [Real.sq_sqrt']
    exact max_le (le_abs_self _) (abs_nonneg _)

theorem lmb_loss (d x t m : ℝ) (hx : 0 ≤ x) (ht : 0 ≤ t)
    (hm : 1 ≤ m) : d*x + d*t*x + x/m ≤ (d+1/m)*(1+t)*x := by
  have hm0 : 0 < m := by linarith
  field_simp
  nlinarith [mul_nonneg ht hx]
end GoldbachCollab.MajorBridge
end
