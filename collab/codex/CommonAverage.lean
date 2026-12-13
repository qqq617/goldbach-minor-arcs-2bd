import Mathlib.Analysis.Complex.Basic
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


/-! Finite calculations and scale inequalities in notes 392–394. -/

theorem scaled_inverse_numerator {H d h k j n a : ℤ}
    (hH : H=d*h) (hk : k=d*j) :
    H*n*a*j=h*n*a*k := by
  rw [hH,hk]
  ring

theorem scaled_same_frequency {p a b s y z c x : ℤ}
    (ha : a*s ≡ c [ZMOD p]) (hb : b*s ≡ c [ZMOD p])
    (hx : x*y ≡ 1 [ZMOD p]) (hs : s ≡ x [ZMOD p])
    (hz : z*y ≡ 1 [ZMOD p]) :
    a ≡ b [ZMOD p] ∧ s ≡ z [ZMOD p] := by
  have hu := (hs.mul_right y).trans hx
  have hh := (ha.trans hb.symm).mul_right y
  rw [mul_assoc, mul_assoc] at hh
  constructor
  · simpa using ((hu.mul_left a).symm.trans hh).trans (hu.mul_left b)
  · have h := (hu.trans hz.symm).mul_right x
    rw [mul_assoc, mul_assoc] at h
    rw [mul_comm y x] at h
    simpa using ((hx.mul_left s).symm.trans h).trans (hx.mul_left z)

theorem scaled_count_reduction {m r w u v b d : ℝ}
    (hm : 0 ≤ m) (hM : m ≤ r) (hw : 1 ≤ w) (hu : u ≤ r)
    (hu' : 0 ≤ u) (hv : 0 ≤ v) (hd : 0 ≤ d)
    (hb : b ≤ d) (hb' : b ≤ v) :
    m*b*v+u*w*b*d ≤ 2*r*w*d*v := by
  have hr := hm.trans hM
  have hw' : 0 ≤ w := by linarith
  have hmw : m*b ≤ r*w*d := by
    calc
      _ ≤ m*d := mul_le_mul_of_nonneg_left hb hm
      _ ≤ r*w*d := mul_le_mul_of_nonneg_right
        (hM.trans (le_mul_of_one_le_right hr hw)) hd
  have hwb : u*w*b ≤ r*w*v := by
    calc
      _ ≤ u*w*v := mul_le_mul_of_nonneg_left hb' (by positivity)
      _ ≤ r*w*v := mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right hu hw') hv
  linarith [mul_le_mul_of_nonneg_right hmw hv, mul_le_mul_of_nonneg_right hwb hd]

theorem scaled_operator_to_matrix {ι κ μ : Type*}
    (us : Finset ι) (js : Finset κ) (ms : Finset μ)
    (p : ι → κ → ℂ) (q : ι → μ → ℂ) (c : ℝ)
    (ho : ∀ b : ι → ℂ, ∑ m ∈ ms, ‖∑ u ∈ us, b u * q u m‖ ^ 2 ≤
       c * ∑ u ∈ us, ‖b u‖ ^ 2) :
    ∑ j ∈ js, ∑ m ∈ ms, ‖∑ u ∈ us, p u j * q u m‖ ^ 2 ≤
      c * ∑ u ∈ us, ∑ j ∈ js, ‖p u j‖ ^ 2 := by
  calc
    _ ≤ ∑ j ∈ js, c * ∑ u ∈ us, ‖p u j‖ ^ 2 :=
        Finset.sum_le_sum (fun j _ => ho (fun u => p u j))
    _ = _ := by rw [← Finset.mul_sum, Finset.sum_comm (s := js) (t := us)]

theorem scaled_length_gain {d y u : ℝ} (hy : 0 ≤ y) (hs : d+y ≤ u) :
    min 0 d+y ≤ u ∧ min 0 d ≤ 0 ∧ min 0 d ≤ u := by
  have h := min_le_right (0:ℝ) d
  exact ⟨by linarith, min_le_left _ _, by linarith⟩

theorem scaled_short_product {i j x r : ℝ}
    (hi : i ≤ x+r) (hj : j ≤ i) :
    max i (x+r)+max j (x+r) ≤ 2*(x+r) := by
  rw [max_eq_right hi,max_eq_right (hj.trans hi)]
  linarith

theorem scaled_mixed_product {i j x r t T d u : ℝ}
    (hi : x+r ≤ i) (hj : j ≤ i) (ht : j ≤ t)
    (hd : d ≤ 0) (hg : d+t ≤ T-u) :
    d+max j (x+r) ≤ max (T-u) (x+r) ∧
    d+max j (x+r)-i ≤ T-u-t := by
  rcases max_choice j (x+r) with h|h <;>
    constructor <;> linarith [le_max_left (T-u) (x+r),le_max_right (T-u) (x+r)]

theorem scaled_position_sum {x u t T b : ℝ} (hu : u ≤ x) (ht : t ≤ T) :
    x+t+b ≤ 2*x+T+b-u ∧ 2*x+T-t-u+t+b ≤ 2*x+T+b-u := by
  constructor <;> linarith

theorem scaled_large_common {r u : ℝ} (hr : r ≤ 3/8) (hu : 1/4 ≤ u) :
    2*r ≤ 3*u := by linarith

theorem scaled_short_constant {r v : ℝ} (hr : r ≤ 3/8) :
    (1/4 ≤ v → 4*r ≤ 1+2*v) ∧ (v ≤ 1/4 → v+2*r ≤ 1) := by
  constructor <;> intro <;> linarith

theorem scaled_three_edges {r R u : ℝ}
    (hr : r ≤ 3/8) (hR : R ≤ 1/2) (hu : u ≤ 1/4) :
    10*r+u ≤ 4 ∧ 2*r+2*R ≤ 2 ∧ 4*r+R ≤ 2 ∧ 4*r+2*u ≤ 2 := by
  repeat' apply And.intro
  all_goals linarith

theorem scaled_both_levels {r R u b a v L Y d g x T z : ℝ}
    (hr : r ≤ 3/8) (hu : u ≤ 1/4) (hg : 0 ≤ g) (hb : 0 ≤ b)
    (hd : g+b ≤ d) (hx : x=a+r) (ht : T ≤ a+3*r+u+b-d+z)
    (hR : r ≤ R) (hh : R ≤ 1/2)
    (hL : 2+2*a ≤ v+L+Y) (hY : 2+2*a+2*d-b-g-2*r ≤ Y) :
    2*x+2*T-u-v-L-2*Y ≤ 2*z ∧ 2*x+2*R-v-L-Y ≤ 0 ∧
      x+R+T-u-v-L-Y ≤ z ∧ 2*T-2*R-v-L-Y ≤ 2*z := by
  obtain ⟨h₁,h₂,h₃,h₄⟩ := scaled_three_edges hr hh hu
  repeat' apply And.intro
  all_goals linarith

theorem scaled_corner :
    10*(3/8:ℝ)+1/4 = 4 ∧ 4*(3/8:ℝ)+1/2 = 2 ∧
      4*(3/8:ℝ)+2*(1/4) = 2 ∧ 10*(3/8:ℝ)+2*(1/4)>4 := by
  norm_num

end GoldbachCollab.MajorBridge
end
