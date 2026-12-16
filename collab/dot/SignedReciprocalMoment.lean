import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Nat.Factorization.LCM
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace GoldbachCollab.SignedReciprocalMoment

open scoped BigOperators
open Finset

private theorem cancel_nat_denom {m d : ℕ} (hd : d ≠ 0) (h : d ∣ m) :
    (m : ℚ) / d = ((m / d : ℕ) : ℚ) := by
  have hc : (((m / d : ℕ) : ℚ) * (d : ℚ)) = (m : ℚ) := by
    exact_mod_cast Nat.div_mul_cancel h
  exact (div_eq_iff (Nat.cast_ne_zero.mpr hd)).mpr hc.symm

/-- In any finite zero reciprocal sum with signed unit numerators, one
denominator divides the least common multiple of all the others. -/
theorem dvd_erase_lcm_of_balance {ι : Type*} [DecidableEq ι]
    {s : Finset ι} {d : ι → ℕ} {u : ι → ℤ}
    (hd : ∀ i ∈ s, d i ≠ 0) (hu : ∀ i ∈ s, u i * u i = 1)
    (hb : ∑ i ∈ s, (u i : ℚ) / (d i : ℚ) = 0)
    {i : ι} (hi : i ∈ s) :
    d i ∣ (s.erase i).lcm d := by
  let M := (s.erase i).lcm d
  let W : ι → ℤ := fun j => u j * ((M / d j : ℕ) : ℤ)
  have hs := Finset.sum_erase_add s (fun j => (u j : ℚ) / d j) hi
  have hs' : (∑ j ∈ s.erase i, (u j : ℚ) / d j) + (u i : ℚ) / d i = 0 :=
    hs.trans hb
  have he := congrArg (fun q : ℚ => q * (M : ℚ)) hs'
  simp only [zero_mul, add_mul, Finset.sum_mul, div_mul_eq_mul_div, mul_div_assoc] at he
  have hf :
      (∑ j ∈ s.erase i, (u j : ℚ) * ((M : ℚ) / d j))
        = ((∑ j ∈ s.erase i, W j : ℤ) : ℚ) := by
    rw [Int.cast_sum]
    apply Finset.sum_congr rfl
    intro j hj
    rw [cancel_nat_denom (hd j (Finset.mem_of_mem_erase hj)) (Finset.dvd_lcm hj)]
    push_cast [W]
    rfl
  rw [hf] at he
  have hu' : (u i : ℚ) * (u i : ℚ) = 1 := by exact_mod_cast hu i hi
  have hg : (M : ℚ) / d i = (-(u i) * ∑ j ∈ s.erase i, W j : ℤ) := by
    push_cast only [Int.cast_mul, Int.cast_neg]
    linear_combination (u i : ℚ) * he - ((M : ℚ) / d i) * hu'
  apply Int.natCast_dvd_natCast.mp
  refine ⟨-(u i) * ∑ j ∈ s.erase i, W j, ?_⟩
  have hg' := (div_eq_iff (Nat.cast_ne_zero.mpr (hd i hi))).mp hg
  rw [mul_comm] at hg'
  exact_mod_cast hg'

private theorem lcm_factorization_eq_sup {ι : Type*} [DecidableEq ι]
    {s : Finset ι} {d : ι → ℕ} (hd : ∀ i ∈ s, d i ≠ 0) (p : ℕ) :
    (s.lcm d).factorization p = s.sup (fun i => (d i).factorization p) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
      have hd' : ∀ j ∈ s, d j ≠ 0 := fun j hj => hd j (Finset.mem_insert_of_mem hj)
      rw [Finset.lcm_insert, Finset.sup_insert]
      change ((d i).lcm (s.lcm d)).factorization p = _
      rw [Nat.factorization_lcm (hd i (Finset.mem_insert_self ..))
          (Finset.lcm_ne_zero_iff.mpr hd'), Finsupp.sup_apply, ih hd']

/-- If every listed denominator divides the LCM with that occurrence erased,
the square of the full LCM divides the product. Indices retain repetitions. -/
theorem lcm_sq_dvd_of_erase {ι : Type*} [DecidableEq ι]
    {s : Finset ι} {d : ι → ℕ} (hd : ∀ i ∈ s, d i ≠ 0)
    (he : ∀ i ∈ s, d i ∣ (s.erase i).lcm d) :
    (s.lcm d)^2 ∣ ∏ i ∈ s, d i := by
  have hM : (s.lcm d) ≠ 0 := Finset.lcm_ne_zero_iff.mpr hd
  have hP : s.prod d ≠ 0 := Finset.prod_ne_zero_iff.mpr hd
  rw [← Nat.factorization_le_iff_dvd (pow_ne_zero _ hM) hP, Finsupp.le_def]
  intro p
  rw [Nat.factorization_pow, Finsupp.smul_apply, nsmul_eq_mul,
    Nat.factorization_prod_apply hd, lcm_factorization_eq_sup hd]
  by_cases hz : s.sup (fun i => (d i).factorization p) = 0
  · simp [hz]
  have hs : s.Nonempty := by
    by_contra hn
    have : s = ∅ := Finset.not_nonempty_iff_eq_empty.mp hn
    simp [this] at hz
  obtain ⟨i, hi, hval⟩ := Finset.exists_mem_eq_sup s hs (fun j => (d j).factorization p)
  have hd' : ∀ j ∈ s.erase i, d j ≠ 0 := fun j hj => hd j (Finset.mem_of_mem_erase hj)
  have hE := (Nat.factorization_le_iff_dvd (hd i hi)
    (Finset.lcm_ne_zero_iff.mpr hd')).mpr (he i hi) p
  rw [lcm_factorization_eq_sup hd'] at hE
  have hEs : (s.erase i).Nonempty := by
    by_contra hn
    have : s.erase i = ∅ := Finset.not_nonempty_iff_eq_empty.mp hn
    rw [this, Finset.sup_empty, bot_eq_zero] at hE
    omega
  obtain ⟨j, hj, hjval⟩ := Finset.exists_mem_eq_sup (s.erase i) hEs
    (fun a => (d a).factorization p)
  have hle := Finset.single_le_sum (f := fun a => (d a).factorization p)
    (fun _ _ => Nat.zero_le _) hj
  rw [← Finset.sum_erase_add s (fun a => (d a).factorization p) hi]
  omega

/-- General fixed-moment reciprocal energy core, in particular six denominators. -/
theorem lcm_sq_dvd_of_balance {ι : Type*} [DecidableEq ι]
    {s : Finset ι} {d : ι → ℕ} {u : ι → ℤ}
    (hd : ∀ i ∈ s, d i ≠ 0) (hu : ∀ i ∈ s, u i * u i = 1)
    (hb : ∑ i ∈ s, (u i : ℚ) / (d i : ℚ) = 0) :
    (s.lcm d)^2 ∣ ∏ i ∈ s, d i :=
  lcm_sq_dvd_of_erase hd (fun _ hi => dvd_erase_lcm_of_balance hd hu hb hi)

private theorem int_sign_sq {x : ℤ} (hx : x ≠ 0) : x.sign * x.sign = 1 := by
  rcases lt_or_gt_of_ne hx with h | h
  · simp [Int.sign_eq_neg_one_of_neg h]
  · simp [Int.sign_eq_one_of_pos h]

private theorem rational_signed_denom {x : ℤ} (hx : x ≠ 0) (a : ℤ) :
    (a : ℚ) / (x : ℚ) = ((a * x.sign : ℤ) : ℚ) / (x.natAbs : ℚ) := by
  have hp : (x.natAbs : ℚ) ≠ 0 :=
    Nat.cast_ne_zero.mpr (Int.natAbs_pos.mpr hx).ne'
  have hx' : (x : ℚ) ≠ 0 := Int.cast_ne_zero.mpr hx
  have hs : (x.sign : ℚ) * (x.sign : ℚ) = 1 := by exact_mod_cast int_sign_sq hx
  have he : (x.sign : ℚ) * (x.natAbs : ℚ) = (x : ℚ) := by
    simpa only [Int.cast_mul, Int.cast_natCast] using
      congrArg (fun z : ℤ => (z : ℚ)) (Int.sign_mul_natAbs x)
  apply (div_eq_div_iff hx' hp).mpr
  rw [← he, Int.cast_mul]
  linear_combination -(a : ℚ) * (x.natAbs : ℚ) * hs

/-- The same valuation obstruction for the physically signed r-slots:
denominators need not be positive, distinct, prime, or pairwise coprime. -/
theorem signed_int_lcm_sq_dvd {ι : Type*} [DecidableEq ι]
    {s : Finset ι} {r a : ι → ℤ}
    (hr : ∀ i ∈ s, r i ≠ 0) (ha : ∀ i ∈ s, a i * a i = 1)
    (hb : ∑ i ∈ s, (a i : ℚ) / (r i : ℚ) = 0) :
    (s.lcm fun i => (r i).natAbs)^2 ∣ ∏ i ∈ s, (r i).natAbs := by
  apply lcm_sq_dvd_of_balance (u := fun i => a i * (r i).sign)
  · exact fun i hi => (Int.natAbs_pos.mpr (hr i hi)).ne'
  · intro i hi
    calc
      _ = (a i * a i) * ((r i).sign * (r i).sign) := by ring
      _ = 1 := by rw [ha i hi, int_sign_sq (hr i hi), one_mul]
  · rw [← hb]
    exact Finset.sum_congr rfl (fun i hi => (rational_signed_denom (hr i hi) _).symm)

/-- Under a size cap B, a zero reciprocal sum of 2*m signed positions
has LCM at most B^m, the relevant exponent for lcm-bucket counting. -/
theorem signed_int_lcm_le_pow {ι : Type*} [DecidableEq ι]
    {s : Finset ι} {r a : ι → ℤ} {B m : ℕ} (hcard : s.card = 2 * m)
    (hr : ∀ i ∈ s, r i ≠ 0) (hB : ∀ i ∈ s, (r i).natAbs ≤ B)
    (ha : ∀ i ∈ s, a i * a i = 1)
    (hb : ∑ i ∈ s, (a i : ℚ) / (r i : ℚ) = 0) :
    (s.lcm fun i => (r i).natAbs) ≤ B^m := by
  have hprod : 0 < ∏ i ∈ s, (r i).natAbs :=
    Nat.pos_of_ne_zero (Finset.prod_ne_zero_iff.mpr
      (fun i hi => (Int.natAbs_pos.mpr (hr i hi)).ne'))
  have hle : (∏ i ∈ s, (r i).natAbs) ≤ B^(s.card) := by
    rw [← Finset.prod_const]
    exact Finset.prod_le_prod hB
  rw [hcard, mul_comm 2 m, pow_mul] at hle
  apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
  exact (Nat.le_of_dvd hprod (signed_int_lcm_sq_dvd hr ha hb)).trans hle

/-- Denominator clearing uses only units in a commutative ring, so in
particular it is valid modulo a composite modulus. -/
theorem unit_clear_sum {ι R : Type*} [DecidableEq ι] [CommRing R]
    {s : Finset ι} (v : ι → Rˣ) (a : ι → R) :
    (∏ i ∈ s, (v i : R)) * (∑ i ∈ s, a i * (↑((v i)⁻¹ : Rˣ) : R)) =
    ∑ i ∈ s, a i * (∏ j ∈ s.erase i, (v j : R)) := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [← Finset.mul_prod_erase s (fun j => (v j : R)) hi]
  calc
    _ = ((v i : R) * (↑((v i)⁻¹ : Rˣ) : R)) * (a i * ∏ j ∈ s.erase i, (v j : R)) := by ring
    _ = _ := by simp

#print axioms dvd_erase_lcm_of_balance
#print axioms lcm_sq_dvd_of_erase
#print axioms lcm_sq_dvd_of_balance
#print axioms signed_int_lcm_sq_dvd
#print axioms signed_int_lcm_le_pow
#print axioms unit_clear_sum

end GoldbachCollab.SignedReciprocalMoment
