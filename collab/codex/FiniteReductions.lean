import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset
open scoped ArithmeticFunction.Moebius

namespace GoldbachCollab

theorem sum_long_moebius_eq_neg_sum_short {k : ℕ} (hk : 1 < k) (U : ℕ) :
    (∑ e ∈ k.divisors with U < e, μ e) = -(∑ e ∈ k.divisors with e ≤ U, μ e) := by
  have hfull : ∑ e ∈ k.divisors, μ e = 0 := by
    rw [← ArithmeticFunction.coe_mul_zeta_apply, ArithmeticFunction.moebius_mul_coe_zeta]
    simp [hk.ne']
  have hsplit := sum_filter_add_sum_filter_not k.divisors (fun e => U < e)
    (fun e => μ e)
  simp only [not_lt, hfull] at hsplit
  exact eq_neg_of_add_eq_zero_left hsplit

theorem sum_long_moebius_mul_eq_neg_sum_short_divisibility {R : Type*} [CommRing R]
    (K : Finset ℕ) (hk : ∀ k ∈ K, 1 < k) (U : ℕ) (f : ℕ → R) :
    (∑ k ∈ K, f k * ∑ e ∈ k.divisors with U < e, (μ e : R)) =
      -(∑ e ∈ Icc 1 U, (μ e : R) * ∑ k ∈ K with e ∣ k, f k) := by
  calc
    _ = -(∑ k ∈ K, f k * ∑ e ∈ Icc 1 U with e ∣ k, (μ e : R)) := by
      rw [← sum_neg_distrib]
      refine sum_congr rfl fun k hkK => ?_
      have hk' := hk k hkK
      have hflip := congrArg (fun z : ℤ => (z : R)) (sum_long_moebius_eq_neg_sum_short hk' U)
      simp only [Int.cast_neg, Int.cast_sum] at hflip
      have hfilter : k.divisors.filter (fun e => e ≤ U) =
          (Icc 1 U).filter (fun e => e ∣ k) := by
        ext e
        constructor
        · intro he
          obtain ⟨hd, hU⟩ := mem_filter.mp he
          exact mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.pos_of_mem_divisors hd, hU⟩,
            Nat.dvd_of_mem_divisors hd⟩
        · intro he
          obtain ⟨heI, hd⟩ := mem_filter.mp he
          exact mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨hd, Nat.ne_of_gt (Nat.zero_lt_of_lt hk')⟩,
            (mem_Icc.mp heI).2⟩
      rw [hflip, hfilter, mul_neg]
    _ = _ := by
      congr 1
      simp only [sum_filter, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun e _ => sum_congr rfl fun k _ => ?_
      by_cases h : e ∣ k <;> simp [h, mul_comm]

private theorem complement_divisor {m l : ℕ} (hl : l ∈ m.divisors) :
    m / l ∈ m.divisors ∧ m / (m / l) = l := by
  have hm := Nat.ne_zero_of_mem_divisors hl
  have hlpos := Nat.pos_of_mem_divisors hl
  obtain ⟨s, hs⟩ := Nat.dvd_of_mem_divisors hl
  have hspos : 0 < s := Nat.pos_of_ne_zero fun h => hm (by simp [hs, h])
  have hdiv : m / l = s := by rw [hs, Nat.mul_div_cancel_left _ hlpos]
  have hback : m / s = l := by rw [hs, Nat.mul_comm l s, Nat.mul_div_cancel_left _ hspos]
  rw [hdiv, hback]
  exact ⟨Nat.mem_divisors.mpr ⟨⟨l, hs.trans (Nat.mul_comm l s)⟩, hm⟩, rfl⟩

theorem sum_divisors_filter_eq_sum_complement {R : Type*} [AddCommMonoid R]
    (m : ℕ) (I : Finset ℕ) (f : ℕ → R) :
    (∑ l ∈ m.divisors with l ∈ I, f l) =
      ∑ r ∈ m.divisors with m / r ∈ I, f (m / r) := by
  refine sum_bij (fun l _ => m / l) ?_ ?_ ?_ ?_
  · intro l hl
    obtain ⟨hdiv, hI⟩ := mem_filter.mp hl
    have ⟨hmem, hInv⟩ := complement_divisor hdiv
    exact mem_filter.mpr ⟨hmem, hInv.symm ▸ hI⟩
  · intro l hl k hk h
    have hl' := (complement_divisor (mem_filter.mp hl).1).2
    have hk' := (complement_divisor (mem_filter.mp hk).1).2
    exact hl'.symm.trans ((congrArg (m / ·) h).trans hk')
  · intro r hr
    obtain ⟨hdiv, hI⟩ := mem_filter.mp hr
    have ⟨hmem, hInv⟩ := complement_divisor hdiv
    exact ⟨m / r, mem_filter.mpr ⟨hmem, hI⟩, hInv⟩
  · intro l hl
    rw [(complement_divisor (mem_filter.mp hl).1).2]

theorem card_divisors_filter_eq_card_complement (m : ℕ) (I : Finset ℕ) :
    (m.divisors.filter (fun l => l ∈ I)).card =
      (m.divisors.filter (fun r => m / r ∈ I)).card := by
  simp only [card_eq_sum_ones]
  exact sum_divisors_filter_eq_sum_complement m I (fun _ => 1)

theorem sum_divisors_filter_sub_div_eq_sum_complement {R : Type*} [AddCommMonoid R]
    (N c : ℕ) (A I : Finset ℕ) (f : ℕ → ℕ → R) :
    (∑ u ∈ A, ∑ l ∈ ((N - u) / c).divisors with l ∈ I, f u l) =
      ∑ u ∈ A, ∑ r ∈ ((N - u) / c).divisors with (N - u) / c / r ∈ I,
        f u ((N - u) / c / r) :=
  sum_congr rfl fun u _ => sum_divisors_filter_eq_sum_complement ((N - u) / c) I (f u)

end GoldbachCollab
