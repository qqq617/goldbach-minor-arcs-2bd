import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Note 302. Finite square, local factors and endpoints. -/
namespace GoldbachCollab.MajorBridge

theorem thin_prefix_gram {ι κ : Type*} (I : Finset ι) (D : Finset κ)
    (a : ι → ℝ) (w : κ → ℝ) (b : ι → κ → ℝ) :
    (∑ i ∈ I, ∑ j ∈ I, a i * a j * (∑ g ∈ D, w g * b i g * b j g)) =
      ∑ g ∈ D, w g * (∑ i ∈ I, a i * b i g)^2 := by
  simp only [Finset.mul_sum]
  calc
    _ = ∑ i ∈ I, ∑ g ∈ D, ∑ j ∈ I, a i*a j*(w g*b i g*b j g) := by
      exact Finset.sum_congr rfl (fun i _ => Finset.sum_comm)
    _ = ∑ g ∈ D, ∑ i ∈ I, ∑ j ∈ I, a i*a j*(w g*b i g*b j g) := Finset.sum_comm
    _ = _ := by
      refine Finset.sum_congr rfl ?_
      intro g _
      rw [pow_two, Finset.sum_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl ?_
      intro i _
      simp only [Finset.mul_sum]
      refine Finset.sum_congr rfl ?_
      intro j _
      ring

theorem thin_gcd_factor (w : ℝ) (i j : Bool) :
    (if i && j then w else 1) =
      1 + (w-1)*(if i then 1 else 0)*(if j then 1 else 0) := by
  cases i <;> cases j <;> simp

theorem thin_convolution_unramified (p t : ℝ) :
    ((p-1)*(p-t)-t) = p*((p-1)-t) := by ring

theorem thin_prefix_square (x : ℝ) : |x| ≤ 1+x^2 := by
  rcases le_total 0 x with h|h
  · rw [abs_of_nonneg h]
    linarith [sq_nonneg (x-1/2)]
  · rw [abs_of_nonpos h]
    linarith [sq_nonneg (x+1/2)]

theorem thin_merged_length {z d e i t : ℝ}
    (hz : z ≤ 1/1000) (hd : d ≤ 2*z) (he : e ≤ 1/16) (hi : i ≤ 1/16)
    (ht : t ≤ e+i) : d+t ≤ 127/1000 := by linarith

theorem thin_endpoint_scales {n p k : ℝ}
    (hn : 167/1250 ≤ n) (hn' : n ≤ 1/4) (hp : p ≤ 127/1000)
    (hk : 498/1000 ≤ k) (hk' : k ≤ 1/2) (hq : 1/2 ≤ p+k)
    (hq' : p+k ≤ 625/1000) :
    p-n ≤ -(66/10000) ∧ p+k+n-1 ≤ -(1/8) ∧ p+2*k+n-1 ≥ 1316/10000 ∧
    2*k-1 ≤ 0 ∧ -1+7/64+1/4+2*n+p ≤ -(13625/1000000) := by
  repeat' first | apply And.intro | linarith

end GoldbachCollab.MajorBridge
