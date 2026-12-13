import BalancedProjection

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Two divisibilities in one prescribed class, 407. -/

set_option maxHeartbeats 2300000

theorem selected_pair_identity {ι : Type*} [DecidableEq ι] (U : Finset ι) (X : ι → ℝ) :
    (∑ i ∈ U, (X i-1))^2 =
      (∑ i ∈ U, (X i-1)^2) + (∑ i ∈ U, ∑ j ∈ U.erase i, X i*X j)
      - (U.card:ℝ)*(U.card-1) - 2*(U.card-1:ℝ)*(∑ i ∈ U, (X i-1)) := by
  have hpair :
      (∑ i ∈ U, ∑ j ∈ U.erase i, X i*X j) =
        (∑ i ∈ U, X i)^2 - ∑ i ∈ U, (X i)^2 := by
    rw [sq, Finset.sum_mul, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl ?_
    intro i hi
    rw [Finset.sum_erase_eq_sub hi, Finset.mul_sum, sq]
  rw [hpair, Finset.sum_sub_distrib]
  simp only [sub_sq, Finset.sum_add_distrib, Finset.sum_sub_distrib, one_pow,
    mul_one, ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul]
  ring

theorem selected_quotient_difference (Y Z c d L₁ L₂ B k : ℤ)
    (hc : c ≠ 0) (he : Y-Z = k*c)
    (h₁ : d*Y-c*L₁ = B) (h₂ : d*Z-c*L₂ = B) :
    L₁-L₂ = k*d := by
  apply mul_left_cancel₀ hc
  linear_combination d*he - h₁ + h₂

theorem selected_determinant (Y Z c d L₁ L₂ B k : ℤ)
    (hc : c ≠ 0) (he : Y-Z = k*c)
    (h₁ : d*Y-c*L₁ = B) (h₂ : d*Z-c*L₂ = B) :
    Y*L₂-Z*L₁ = -B*k := by
  have h := selected_quotient_difference Y Z c d L₁ L₂ B k hc he h₁ h₂
  linear_combination L₁*he - Y*h - k*h₁

theorem selected_recover (Y Z c d L₁ L₂ B k : ℤ)
    (hk : k ≠ 0) (he : Y-Z = k*c) (hl : L₁-L₂ = k*d)
    (h : Y*L₂-Z*L₁ = -B*k) :
    d*Y-c*L₁ = B ∧ d*Z-c*L₂ = B := by
  have h₁ : d*Y-c*L₁ = B := by
    apply mul_left_cancel₀ hk
    linear_combination L₁*he - Y*hl - h
  refine ⟨h₁, ?_⟩
  linear_combination h₁ + c*hl - d*he

theorem selected_local_quotient (Y L₁ c₀ v u s d₀ a b j i t : ℤ)
    (hc : i*c₀ = 1+a*t) (hs : d₀*s-c₀ = a*j)
    (h : d₀*u*s*Y-c₀*v*L₁ = a*b) :
    a ∣ u*Y-v*L₁ := by
  refine ⟨i*(b-j*u*Y)-t*(u*Y-v*L₁), ?_⟩
  linear_combination i*h - i*u*Y*hs - (u*Y-v*L₁)*hc

theorem selected_factor_nonzero (Y s k c d B L₁ : ℤ)
    (h : d*(s*Y)-c*L₁ = B) (hc : ¬ c ∣ B) : s*Y-k*c ≠ 0 := by
  intro he
  apply hc
  refine ⟨d*k-L₁, ?_⟩
  linear_combination d*he - h

variable {x y z w p e q f h : ℝ}

theorem selected_mixed_cost (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    2*f+h-2*0.0395-w-e-x < -0.43 ∧
    2*f+e+h/2-w-1.5*0.0395+(7/64)*(f-0.0395)
        +(0.5-x-2*e)/2+(f+h-e)/2 ≤ -0.00037203125 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  constructor <;> linarith

theorem selected_small_differences (hb : balancedCore x y z w p e q)
    (hf : f = x+w-p) (hh : h = 2*q+f-1) :
    2*f+2*h-(q+f) < -0.18 ∧ 0.024+2*f+h-0.0395-x ≤ -0.00042 ∧
    2*f-0.0395-x < -0.18 ∧ q+f-h = 1-q ∧ 1+f-(q+f) = 1-q := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
