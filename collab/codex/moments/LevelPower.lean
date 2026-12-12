import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr

/-! Finite Hölder step and exponent checks for 005–006. -/
namespace GoldbachCollab.Moments.Level

def gap (k : ℕ) (x y : ℝ) : ℝ := x^(k+1) + k*y^(k+1) - ((k:ℝ)+1)*x*y^k

theorem gap_nonneg (k : ℕ) {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ gap k x y := by
  induction k with
  | zero => simp [gap]
  | succ k ih =>
    have id : gap (k+1) x y =
        x * gap k x y + ((k:ℝ)+1)*y^k*(x-y)^2 := by
      unfold gap
      push_cast
      ring
    rw [id]
    exact add_nonneg (mul_nonneg hx ih) (by positivity)

theorem finite_power {ι : Type*} (s : Finset ι) (b p : ι → ℝ)
    (hb : ∀ i ∈ s, 0 ≤ b i) (hp : ∀ i ∈ s, 0 ≤ p i) (k : ℕ) :
    (∑ i ∈ s, b i*p i)^(k+1) ≤ (∑ i ∈ s, b i)^k *
      ∑ i ∈ s, b i * (p i)^(k+1) := by
  set S := ∑ i ∈ s, b i
  set P := ∑ i ∈ s, b i*p i
  set T := ∑ i ∈ s, b i*(p i)^(k+1)
  have hs : 0 ≤ S := Finset.sum_nonneg hb
  have hP : 0 ≤ P := Finset.sum_nonneg fun i hi => mul_nonneg (hb i hi) (hp i hi)
  have hT : 0 ≤ T := Finset.sum_nonneg fun i hi =>
    mul_nonneg (hb i hi) (pow_nonneg (hp i hi) _)
  rcases hs.eq_or_lt with he|ht
  · have hz := (Finset.sum_eq_zero_iff_of_nonneg hb).mp he.symm
    have hz' : P = 0 := Finset.sum_eq_zero fun i hi => by rw [hz i hi,zero_mul]
    rw [hz',zero_pow (by omega)]
    exact mul_nonneg (pow_nonneg hs _) hT
  have hc : 0 ≤ ∑ i ∈ s, b i * gap k (S*p i) P :=
    Finset.sum_nonneg fun i hi =>
      mul_nonneg (hb i hi) (gap_nonneg k (mul_nonneg hs (hp i hi)) hP)
  have id : (∑ i ∈ s, b i * gap k (S*p i) P) =
      S^(k+1)*T + ((k:ℝ)*P^(k+1))*S - (((k:ℝ)+1)*S*P^k)*P := by
    conv_rhs => arg 1; arg 1; arg 2; unfold T
    conv_rhs => arg 1; arg 2; arg 2; unfold S
    conv_rhs => arg 2; arg 2; unfold P
    rw [Finset.mul_sum,Finset.mul_sum,Finset.mul_sum,←Finset.sum_add_distrib,
      ←Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    unfold gap
    rw [mul_pow]
    ring
  rw [id] at hc
  apply le_of_mul_le_mul_left _ ht
  rw [pow_succ S k, pow_succ P k] at hc
  rw [pow_succ P k]
  linarith only [hc]

theorem holder_fixed {ι : Type*} (s : Finset ι) (w a p : ι → ℝ)
    {C : ℝ} (hw : ∀ i ∈ s, 0 ≤ w i) (ha : ∀ i ∈ s, (a i)^2 ≤ C) (k : ℕ) :
    (∑ i ∈ s, w i*(a i)^2*(p i)^2)^(k+1) ≤
      (∑ i ∈ s, w i*(a i)^2)^k * (C*∑ i ∈ s, w i*((p i)^2)^(k+1)) := by
  have hb : ∀ i ∈ s, 0 ≤ w i*(a i)^2 := fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  refine (finite_power s (fun i => w i*(a i)^2) (fun i => (p i)^2)
    hb (fun i _ => sq_nonneg _) k).trans ?_
  apply mul_le_mul_of_nonneg_left _ (pow_nonneg (Finset.sum_nonneg hb) k)
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i hi => ?_
  calc
    _ ≤ w i*C*((p i)^2)^(k+1) :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (ha i hi) (hw i hi))
        (by positivity)
    _ = _ := by ring

theorem spectral_powers :
    (5/24:ℝ) + (7/64)/12 = 167/768 ∧
    (167/768:ℝ) < 9/40 ∧
    (1:ℝ)+2*(9/40) = 29/20 ∧ (1:ℝ)+4*(9/40) = 19/10 ∧
    (1:ℝ) < 3*(1/2-7/64) := by norm_num

theorem dual_indices {n y w : ℝ} (hn : 231/1000 ≤ n)
    (hy : 3/8 ≤ y) (hy' : y ≤ 422/1000) (hw : w ≤ 9/16) :
    w-y-n ≤ -(87/2000) ∧ n+y+w-1 ≤ n-31/2000 := by
  constructor <;> linarith

theorem sixth_moment {n y w : ℝ} (hn : 231/1000 ≤ n) (hu : n ≤ 1/4)
    (hy : 31/80 ≤ y) (hy' : y ≤ 422/1000) (hw : w ≤ 9/16) :
    2*(7/64)/3+(1-1/3)*(1/2-2*n)+3*n+w-y-1+
      max 0 (29/20*(3*(n+y+w-1)-2*n)-2*n)/3 ≤ -(1/480) := by
  rw [max_eq_left (by linarith)]
  linarith

theorem eighth_moment {n y w : ℝ} (hu : n ≤ 1/4)
    (hy : 3/8 ≤ y) (hy' : y ≤ 31/80) (hw : w ≤ 9/16) :
    2*(7/64)/4+(1-1/4)*(1/2-2*n)+3*n+w-y-1+
      max 0 (19/10*(4*(n+y+w-1)-2*n)-2*n)/4 ≤ -(9/3200) := by
  rcases le_total 0 (19/10*(4*(n+y+w-1)-2*n)-2*n) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

#print axioms gap_nonneg
#print axioms finite_power
#print axioms holder_fixed
#print axioms spectral_powers
#print axioms dual_indices
#print axioms sixth_moment
#print axioms eighth_moment

end GoldbachCollab.Moments.Level
