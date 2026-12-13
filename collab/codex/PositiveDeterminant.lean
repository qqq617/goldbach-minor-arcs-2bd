import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


/-! The positive determinant and its main term, 410. -/

set_option maxHeartbeats 2300000

theorem positive_det_gcd (B₁ B₂ k c d : ℕ) (h₁ : B₁ = k*c)
    (h₂ : B₂ = k*d) (hc : Nat.gcd c d = 1) : Nat.gcd B₁ B₂ = k := by
  rw [h₁, h₂, Nat.gcd_mul_left, hc, Nat.mul_one]

theorem positive_det_pair (U V L₁ L₂ B k c d : ℤ)
    (h : d*U+B = c*L₁) (h' : d*V+B = c*L₂)
    (hc : c ≠ 0) (hu : U-V = k*c) :
    L₁-L₂ = k*d ∧ U*L₂-V*L₁ = B*k := by
  have hl : L₁-L₂ = k*d := by
    apply mul_left_cancel₀ hc
    linear_combination d*hu - h + h'
  refine ⟨hl, ?_⟩
  linear_combination L₁*hu-U*hl-k*h

theorem positive_det_reverse (U V L₁ L₂ B k c d : ℤ) (hk : k ≠ 0)
    (hu : U-V = k*c) (hl : L₁-L₂ = k*d)
    (he : U*L₂-V*L₁ = B*k) :
    d*U+B = c*L₁ ∧ d*V+B = c*L₂ := by
  have h : d*U+B = c*L₁ := by
    apply mul_left_cancel₀ hk
    linear_combination L₁*hu-U*hl-he
  refine ⟨h, ?_⟩
  linear_combination h-d*hu+c*hl

theorem positive_det_residue (s d₀ c₀ u v Y L r A z x y : ℤ)
    (hi : c₀*x+r*y = 1) (hz : d₀*s-c₀ = r*z)
    (h : d₀*u*s*Y+A*r = c₀*v*L) :
    r ∣ u*Y-v*L := by
  refine ⟨-x*(A+z*u*Y)+y*(u*Y-v*L), ?_⟩
  linear_combination x*h-x*u*Y*hz-(u*Y-v*L)*hi

theorem positive_det_moment {ι : Type*} [DecidableEq ι] (U : Finset ι) (X : ι → ℝ) (K : ℝ) :
    (∑ i ∈ U, (X i-K))^2 =
      (∑ i ∈ U, (X i-K)^2) + (∑ i ∈ U, ∑ j ∈ U.erase i, X i*X j)
      - K^2*(U.card:ℝ)*(U.card-1) - 2*K*(U.card-1:ℝ)*(∑ i ∈ U, (X i-K)) := by
  have hpair :
      (∑ i ∈ U, ∑ j ∈ U.erase i, X i*X j) =
        (∑ i ∈ U, X i)^2 - ∑ i ∈ U, (X i)^2 := by
    rw [sq, Finset.sum_mul, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl ?_
    intro i hi
    rw [Finset.sum_erase_eq_sub hi, Finset.mul_sum, sq]
  rw [hpair, Finset.sum_sub_distrib]
  simp only [sub_sq, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul,
    ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul]
  ring

theorem positive_det_local_density (p : ℝ) :
    (p-1)*p*(p+1) = (p^2-1)*p := by
  ring

theorem positive_det_thinning (v h s g t : ℝ) (hv : v = s-h) :
    (g-s)+h+(v-g-t) = -t := by
  linarith

theorem positive_det_costs (x y z w p e b f h r : ℝ)
    (hx : 0.22999 ≤ x) (hxy : x ≤ y) (hyz : y ≤ z) (hz : z ≤ 0.23001)
    (hs : x+y+z+w = 1) (hp : 0.49999 ≤ p) (hp' : p ≤ 0.5)
    (he : 0.06249 ≤ e) (he' : e ≤ 0.0625)
    (hb : 0 ≤ b) (hb' : b ≤ 0.006) (hr : r = e-b)
    (hf : f = x+w-p-b) (hh : h = 2*(p+e)+f-1) :
    f+0.0005 < r ∧ f+h-x ≤ -0.02493 ∧
    f+h-w+1/4-x/2-r/2 ≤ -0.001225 ∧
    2*f+2*h-w-r-x+1/4+f/4-x/2 < -0.047 ∧
    p+e+f+1.5*x-1+(1/4+f/4-x) < -0.022 ∧
    0 < 1/4+f/4-x ∧ 10*x < 27*h ∧ x/4 < h := by
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
