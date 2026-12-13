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


/-! One hit and the character truncations of 412. -/

set_option maxHeartbeats 1700000

theorem mark2_next (d Z A r c L t Y k : ℤ)
    (h : d*Z + A*r = c*L) (hk : t*Y = Z-k*c) :
    d*t*Y+A*r = c*(L-k*d) := by
  linear_combination h+d*hk

theorem mark2_nonunit (d Z A r c L t Y k : ℤ)
    (h : d*Z + A*r = c*L) (hk : t*Y = Z-k*c)
    (hu : ¬ t ∣ A*r) : ¬ t ∣ c := by
  rintro ⟨v, hv⟩
  apply hu
  refine ⟨v*(L-d*k)-d*Y, ?_⟩
  linear_combination h+d*hk+(L-d*k)*hv

theorem mark2_newlabel (c₀ d₀ s t r : ℤ) (h : r ∣ c₀-d₀*s)
    (hg : r ∣ s-t) : r ∣ c₀-d₀*t := by
  obtain ⟨u, hu⟩ := h
  obtain ⟨v, hv⟩ := hg
  refine ⟨u+d₀*v, ?_⟩
  linear_combination hu+d₀*hv

theorem mark2_shift (S k c X t V H : ℝ)
    (ht : t ≠ 0) (hX : X ≠ 0) (hv : V ≠ 0)
    (hc : c = H*X) (hh : H*V = S) :
    k*c/(t*X) = k/V*(S/t) := by
  rw [hc, ← hh]
  field_simp

theorem mark2_pair_odd {ι R : Type*} [Ring R] (J : Finset ι)
    (w f g : ι → R) (h : ∀ i ∈ J, g i = - f i) :
    (∑ i ∈ J, w i * (f i + g i)) = 0 := by
  apply Finset.sum_eq_zero
  intro i hi
  rw [h i hi, add_neg_cancel, mul_zero]

theorem mark2_triangular (K : ℕ) :
    2 * (∑ i ∈ Finset.range K, ((K:ℝ)-(i:ℝ)-1)) = (K:ℝ)*((K:ℝ)-1) := by
  induction K with
  | zero => simp
  | succ k ih =>
    push_cast
    rw [Finset.sum_range_succ]
    have he : (∑ i ∈ Finset.range k, ((k:ℝ)+1-(i:ℝ)-1)) =
        (∑ i ∈ Finset.range k, ((k:ℝ)-(i:ℝ)-1)) + (k:ℝ) := by
      have hc : (∑ _i ∈ Finset.range k, (1:ℝ)) = k := by simp
      calc
        _ = ∑ i ∈ Finset.range k, (((k:ℝ)-(i:ℝ)-1)+1) := by
          apply Finset.sum_congr rfl
          intro i _
          ring
        _ = _ := by rw [Finset.sum_add_distrib, hc]
    rw [he]
    linarith

theorem mark2_large (b a : ℝ) (h : 1 ≤ a * b) (hb : 0 ≤ b) :
    b ≤ a^13*b^14 := by
  calc
    b = 1*b := (one_mul _).symm
    _ ≤ (a*b)^13*b := mul_le_mul_of_nonneg_right (one_le_pow₀ h) hb
    _ = _ := by ring

theorem mark2_fees (x y z w p e g h k : ℝ)
    (hx : 0.22999 ≤ x) (hxy : x ≤ y) (hyz : y ≤ z)
    (hs : x+y+z+w = 1) (hp : p ≤ 0.5)
    (he : e ≤ 0.0625) (hg : 0 ≤ g)
    (hh : h = 2*(p+e)+(x+w-p-g)-1) (hk : k = x-h-0.0012) :
    0.06377 ≤ k ∧ 13*0.0165 + max 0 (2*x-7*k)-x ≤ -0.00186 ∧
    x-k/2-0.199 < -0.0008 := by
  have hk' : 0.06377 ≤ k := by linarith
  refine ⟨hk', ?_, ?_⟩
  · rcases le_total 0 (2*x-7*k) with h0|h0
    · rw [max_eq_right h0]; linarith
    · rw [max_eq_left h0]; linarith
  · linarith

end GoldbachCollab.MajorBridge
end
