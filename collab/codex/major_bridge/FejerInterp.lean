import FejerPartition

/-! Recover bounded functions which have a local Lipschitz bound at the test point. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

def gridPoint (m : ℕ) (p : ℝ) (a : ℕ) := p * ((a:ℝ)/m - 1/4)
def gridArg (m : ℕ) (p y : ℝ) (a : ℕ) := y/p + 1/4 - (a:ℝ)/m
def interp (m : ℕ) (p : ℝ) (f : ℝ → ℝ) (y : ℝ) :=
  ∑ a ∈ range m, f (gridPoint m p a) * fejer m (gridArg m p y a)

theorem interp_cap {m : ℕ} (hm : 1 ≤ m) (p y : ℝ) {f : ℝ → ℝ} {C : ℝ}
    (hf : ∀ u, |f u| ≤ C) : |interp m p f y| ≤ C := by
  apply (abs_sum_le_sum_abs ..).trans
  calc
    _ ≤ ∑ a ∈ range m, C * fejer m (gridArg m p y a) := by
      refine sum_le_sum fun a _ => ?_
      rw [abs_mul,abs_of_nonneg (fejer_nonneg ..)]
      exact mul_le_mul_of_nonneg_right (hf _) (fejer_nonneg ..)
    _ = _ := by rw [←mul_sum]; unfold gridArg; rw [fejer_partition hm,mul_one]

theorem grid_bound {m : ℕ} (hm : 1 ≤ m) {p y ρ : ℝ} (hp : 0 < p) (hρ : 0 < ρ)
    (hρp : ρ ≤ p/4) (hy : 0 ≤ y) (hyp : y ≤ p/4)
    {a : ℕ} (ha : a ∈ range m) (hfar : ρ ≤ |gridPoint m p a - y|) :
    fejer m (gridArg m p y a) ≤ (p/ρ)^2 / (m:ℝ)^2 := by
  have hm0 : (0 : ℝ) < m := by exact_mod_cast hm
  have h1 : (a:ℝ)/m ≤ 1 := (div_le_one_of_le₀ (by exact_mod_cast (mem_range.mp ha).le) hm0.le)
  have h2 : y/p ≤ 1/4 := (div_le_iff₀ hp).mpr (by linarith)
  have h3 : ρ/p ≤ 1/4 := (div_le_iff₀ hp).mpr (by linarith)
  have hx : |gridArg m p y a| ≤ 3/4 := by
    unfold gridArg
    rw [abs_le]
    constructor <;> linarith [show 0 ≤ (a:ℝ)/m by positivity,show 0 ≤ y/p by positivity]
  have hl : ρ/p ≤ |gridArg m p y a| := by
    rw [div_le_iff₀ hp,show |gridArg m p y a| * p = |gridArg m p y a * p| by rw [abs_mul,abs_of_pos hp]]
    rw [show gridArg m p y a * p = -(gridPoint m p a - y) by
      unfold gridArg gridPoint; field_simp; ring,abs_neg]
    exact hfar
  have hu : ρ/p ≤ 1 - |gridArg m p y a| := by linarith
  simpa only [one_div,inv_div] using fejer_le (div_pos hρ hp) hl hu m

theorem interp_close {m : ℕ} (hm : 1 ≤ m) {p y ρ : ℝ} (hp : 0 < p) (hρ : 0 < ρ)
    (hρp : ρ ≤ p/4) (hy : 0 ≤ y) (hyp : y ≤ p/4)
    {f : ℝ → ℝ} {C : ℝ} (hc : 0 ≤ C) (hf : ∀ u, |f u| ≤ C)
    (hnear : ∀ u, |u-y| ≤ ρ → |f u - f y| ≤ C * ρ) :
    |interp m p f y - f y| ≤ C * ρ + 2*C * ((p/ρ)^2 / m) := by
  have hm0 : (0 : ℝ) < m := by exact_mod_cast hm
  have eq : (∑ a ∈ range m, f y * fejer m (gridArg m p y a)) = f y := by
    rw [←mul_sum]; unfold gridArg; rw [fejer_partition hm,mul_one]
  rw [interp]
  conv_lhs => arg 1; rhs; rw [←eq]
  rw [←sum_sub_distrib]
  apply (abs_sum_le_sum_abs ..).trans
  calc
    _ ≤ ∑ a ∈ range m, (C*ρ*fejer m (gridArg m p y a) + 2*C*((p/ρ)^2/(m:ℝ)^2)) := by
      refine sum_le_sum fun a ha => ?_
      rw [←sub_mul,abs_mul,abs_of_nonneg (fejer_nonneg ..)]
      rcases le_total |gridPoint m p a-y| ρ with h|h
      · exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_right (hnear _ h)
          (fejer_nonneg ..)) (by positivity)
      · apply le_add_of_nonneg_of_le (mul_nonneg (by positivity) (fejer_nonneg ..))
        exact mul_le_mul ((abs_sub ..).trans ((add_le_add (hf _) (hf _)).trans_eq (two_mul C).symm))
          (grid_bound hm hp hρ hρp hy hyp ha h) (fejer_nonneg ..) (by positivity)
    _ = _ := by
      rw [sum_add_distrib,←mul_sum,sum_const,card_range,nsmul_eq_mul]
      unfold gridArg
      rw [fejer_partition hm,mul_one]
      field_simp

end GoldbachCollab.MajorBridge
end
