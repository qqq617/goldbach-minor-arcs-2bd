import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

open Finset
namespace GoldbachCollab.SparsePrimeCongruenceGram

/-- The prime moduli in a fixed finite pool at which two integers coincide. -/
def collisions (P : Finset ℕ) (x y : ℤ) : Finset ℕ :=
  P.filter fun p => (x : ZMod p) = (y : ZMod p)

theorem pow_card_collisions_le_abs
    {P : Finset ℕ} {N : ℕ} {x y : ℤ}
    (hP : ∀ p ∈ P, p.Prime ∧ N ≤ p) (hxy : x ≠ y) :
    N ^ (collisions P x y).card ≤ (y - x).natAbs := by
  classical
  let C := collisions P x y
  have hprime (p : ℕ) (hp : p ∈ C) := (hP p (mem_filter.mp hp).1).1
  have hcop : (C : Set ℕ).Pairwise (fun p q => IsCoprime (p : ℤ) (q : ℤ)) := by
    intro p hp q hq hpq
    apply Nat.Coprime.isCoprime
    apply (Nat.Prime.coprime_iff_not_dvd (hprime p hp)).mpr
    intro hd
    exact hpq ((hprime q hq).eq_one_or_self_of_dvd p hd |>.resolve_left
      (hprime p hp).ne_one)
  have hDi : (∏ p ∈ C, (p : ℤ)) ∣ y-x := by
    apply Finset.prod_dvd_of_coprime hcop
    intro p hp
    exact (ZMod.intCast_eq_intCast_iff_dvd_sub x y p).mp (mem_filter.mp hp).2
  have hD : (∏ p ∈ C, p) ∣ (y-x).natAbs := by
    have h := Int.natAbs_dvd_natAbs.mpr hDi
    simpa only [Int.natAbs_prod, Int.natAbs_natCast] using h
  have hpos : 0 < (y-x).natAbs := Int.natAbs_pos.mpr (sub_ne_zero.mpr hxy.symm)
  calc
    N ^ C.card = ∏ _p ∈ C, N := by rw [Finset.prod_const]
    _ ≤ ∏ p ∈ C, p := Finset.prod_le_prod fun p hp => (hP p (mem_filter.mp hp).1).2
    _ ≤ (y-x).natAbs := Nat.le_of_dvd hpos hD

/-- For unequal levels, the off-diagonal prime multiplicity is bounded
uniformly by the size of their nonzero integer difference. -/
theorem card_collisions_le_of_abs_lt_pow
    {P : Finset ℕ} {N D : ℕ} {x y : ℤ}
    (hN : 1 < N) (hP : ∀ p ∈ P, p.Prime ∧ N ≤ p) (hxy : x ≠ y)
    (hsize : (y - x).natAbs < N ^ (D+1)) :
    (collisions P x y).card ≤ D := by
  by_contra! hbad
  have hpow : N ^ (D + 1) ≤ N ^ (collisions P x y).card :=
    pow_le_pow_right₀ hN.le (by omega)
  exact (not_lt_of_ge (hpow.trans (pow_card_collisions_le_abs hP hxy))) hsize

@[simp]
theorem collisions_self (P : Finset ℕ) (x : ℤ) :
    collisions P x x = P := by simp [collisions]

/-- This is the positive majorant after full-character orthogonality and
triangle inequality. The size of the set of distinct levels is not used
to pay the diagonal. -/
theorem weighted_sparse_gram
    {ι : Type*} [DecidableEq ι] (S : Finset ι) (P : Finset ℕ) (q : ι → ℤ)
    (w : ι → ℝ) {N D : ℕ} (hN : 1 < N)
    (hP : ∀ p ∈ P, p.Prime ∧ N ≤ p)
    (hq : Set.InjOn q (S : Set ι))
    (hsize : ∀ i ∈ S, ∀ j ∈ S, (q j - q i).natAbs < N ^ (D+1))
    (hw : ∀ i ∈ S, 0 ≤ w i) :
    (∑ i ∈ S, ∑ j ∈ S, ((collisions P (q i) (q j)).card : ℝ) * (w i * w j))
     ≤ (P.card : ℝ) * (∑ i ∈ S, (w i)^2) + (D : ℝ) * (∑ i ∈ S, w i)^2 := by
  classical
  have hb :
      (∑ i ∈ S, ∑ j ∈ S, ((collisions P (q i) (q j)).card : ℝ) * (w i * w j))
      ≤ ∑ i ∈ S, ∑ j ∈ S,
          ((if j=i then (P.card : ℝ) * (w i)^2 else 0) + (D : ℝ)*(w i*w j)) := by
    apply sum_le_sum
    intro i hi
    apply sum_le_sum
    intro j hj
    by_cases he : j=i
    · subst j
      rw [collisions_self, ite_eq_left rfl, pow_two]
      exact le_add_of_nonneg_right (mul_nonneg (Nat.cast_nonneg D) (mul_nonneg (hw i hi) (hw i hi)))
    · rw [ite_eq_right he, zero_add]
      apply mul_le_mul_of_nonneg_right _ (mul_nonneg (hw i hi) (hw j hj))
      exact_mod_cast card_collisions_le_of_abs_lt_pow hN hP
        (fun h => he (hq hi hj h).symm) (hsize i hi j hj)
  refine hb.trans_eq ?_
  simp_rw [Finset.sum_add_distrib]
  congr 1
  · calc
      _ = ∑ i ∈ S, (P.card : ℝ) * (w i)^2 := by
        apply Finset.sum_congr rfl
        intro i hi
        simp [Finset.sum_ite_eq', hi]
      _ = _ := (Finset.mul_sum _ _ _).symm
  · symm
    rw [pow_two, Finset.sum_mul, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i hi
    rw [Finset.mul_sum, Finset.mul_sum]

#print axioms pow_card_collisions_le_abs
#print axioms card_collisions_le_of_abs_lt_pow
#print axioms weighted_sparse_gram
end GoldbachCollab.SparsePrimeCongruenceGram
