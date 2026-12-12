import FejerKernel

/-! The equally spaced translates sum to exactly one, including at grid points. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem wave_on_grid {m j k : ℕ} (hm : 1 ≤ m) (hj : j ∈ range m) (hk : k ∈ range m) :
    partialWave m (((k:ℝ)-j)/m) = if j=k then (m:ℂ) else 0 := by
  have hm0 : (0 : ℝ) < m := by exact_mod_cast hm
  by_cases h : j=k
  · subst k
    simp [partialWave,unitExp]
  rw [ite_eq_right h]
  let x := ((k:ℝ)-j)/m
  have hp : 0 < |x| := abs_pos.mpr (div_ne_zero
    (sub_ne_zero.mpr (by exact_mod_cast Ne.symm h)) hm0.ne')
  have hx : |x| < 1 := by
    have hj' : (j:ℝ) < m := by exact_mod_cast mem_range.mp hj
    have hk' : (k:ℝ) < m := by exact_mod_cast mem_range.mp hk
    rw [show x=((k:ℝ)-j)/m from rfl,abs_div,abs_of_pos hm0,div_lt_one hm0,abs_lt]
    constructor <;> linarith [Nat.cast_nonneg (α:=ℝ) k,Nat.cast_nonneg (α:=ℝ) j]
  have h1 : unitExp (m*x) = 1 := by
    unfold x
    rw [mul_div_cancel₀ _ hm0.ne',sub_eq_add_neg,unitExp_add,unitExp_neg,
      unitExp_nat,unitExp_nat,map_one,mul_one]
  rw [partialWave_geom (lt_min hp (sub_pos.mpr hx)) (min_le_left ..) (min_le_right ..),
    h1,sub_self,zero_div]

theorem translated_pair {m j k : ℕ} (hm : 1 ≤ m) (hj : j ∈ range m)
    (hk : k ∈ range m) (x : ℝ) :
    (∑ a ∈ range m, unitExp (((j:ℝ)-k)*(x-(a:ℝ)/m))) =
      if j=k then (m:ℂ) else 0 := by
  calc
    _ = unitExp (((j:ℝ)-k)*x) * partialWave m (((k:ℝ)-j)/m) := by
      rw [partialWave,mul_sum]
      refine sum_congr rfl fun a _ => ?_
      rw [←unitExp_add]
      congr 1
      ring
    _ = _ := by
      rw [wave_on_grid hm hj hk]
      split
      · rename_i he
        subst k
        simp [unitExp]
      · exact mul_zero _

theorem fejer_partition {m : ℕ} (hm : 1 ≤ m) (x : ℝ) :
    (∑ a ∈ range m, fejer m (x - (a:ℝ)/m)) = 1 := by
  have hm0 : (m:ℂ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hm
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum,Complex.ofReal_one]
  simp only [fejer_expansion,div_eq_mul_inv _ ((m:ℂ)^2)]
  rw [←sum_mul,←div_eq_mul_inv,div_eq_iff (pow_ne_zero 2 hm0),one_mul,sum_comm]
  calc
    _ = ∑ _ ∈ range m, (m:ℂ) := by
      refine sum_congr rfl fun j hj => ?_
      rw [sum_comm]
      apply Eq.trans (sum_congr rfl (fun k hk => translated_pair hm hj hk x))
      simp [hj]
    _ = _ := by rw [sum_const,card_range,nsmul_eq_mul,sq]

#print axioms fejer_partition

end GoldbachCollab.MajorBridge
end
