import Mathlib.Tactic.Linarith
import Mathlib.NumberTheory.Divisors
import Mathlib.Data.Int.Interval
import Mathlib.Data.Finset.Sigma
import Mathlib.Order.Interval.Finset.Nat

import Mathlib.Data.Nat.Factorization.LCM
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace GoldbachCollab.ReciprocalEnergyLCM
open Nat

private theorem cancel_factor {m d k : ℕ} (hd : d ≠ 0) (h : m = d*k) :
    (m:ℚ)/d = k := by
  have hq : (d:ℚ) ≠ 0 := Nat.cast_ne_zero.mpr hd
  rw [h, Nat.cast_mul, mul_comm, mul_div_cancel_right₀ _ hq]

/-- With a unit signed numerator, a zero reciprocal sum forces that
denominator to divide the LCM of all other denominators. -/
theorem denominator_divides {a b c d : ℕ}
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0)
    (u v w z : ℤ) (hu : u*u = 1)
    (h : (u:ℚ)/a + (v:ℚ)/b + (w:ℚ)/c + (z:ℚ)/d = 0) :
    a ∣ b.lcm (c.lcm d) := by
  let M := b.lcm (c.lcm d)
  obtain ⟨x,hx⟩ : b ∣ M := Nat.dvd_lcm_left _ _
  obtain ⟨y,hy⟩ : c ∣ M := (Nat.dvd_lcm_left _ _).trans (Nat.dvd_lcm_right _ _)
  obtain ⟨t,ht⟩ : d ∣ M := (Nat.dvd_lcm_right _ _).trans (Nat.dvd_lcm_right _ _)
  have he := congrArg (fun q : ℚ => q*M) h
  simp only [zero_mul, add_mul, div_mul_eq_mul_div, mul_div_assoc] at he
  rw [cancel_factor hb hx, cancel_factor hc hy, cancel_factor hd ht] at he
  have he' : (u:ℚ)*((M:ℚ)/a) = -((v:ℚ)*x+(w:ℚ)*y+(z:ℚ)*t) := by linear_combination he
  have huq : (u:ℚ)*(u:ℚ) = 1 := by exact_mod_cast hu
  have hm : (M:ℚ)/a = (-u*(v*x+w*y+z*t):ℤ) := by
    push_cast
    linear_combination (u:ℚ)*he' - ((M:ℚ)/a)*huq
  apply Int.natCast_dvd_natCast.mp
  refine ⟨-u*(v*x+w*y+z*t),?_⟩
  have hqa : (a:ℚ) ≠ 0 := Nat.cast_ne_zero.mpr ha
  have hm' := (div_eq_iff hqa).mp hm
  rw [mul_comm] at hm'
  exact_mod_cast hm'

/-- No valuation maximum can have a unique occurrence. The four divisibility
hypotheses preserve multiplicities even when denominators coincide. -/
theorem lcm_sq_of_each_divides {a b c d : ℕ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hc : c ≠ 0) (hd : d ≠ 0)
    (h₁ : a ∣ b.lcm (c.lcm d)) (h₂ : b ∣ a.lcm (c.lcm d))
    (h₃ : c ∣ a.lcm (b.lcm d)) (h₄ : d ∣ a.lcm (b.lcm c)) :
    (a.lcm (b.lcm (c.lcm d)))^2 ∣ a*b*c*d := by
  have hcd := Nat.lcm_ne_zero hc hd
  have hbcd := Nat.lcm_ne_zero hb hcd
  have hbd := Nat.lcm_ne_zero hb hd
  have hbc := Nat.lcm_ne_zero hb hc
  have hJ := Nat.lcm_ne_zero ha hbcd
  have hp := mul_ne_zero (mul_ne_zero (mul_ne_zero ha hb) hc) hd
  rw [← Nat.factorization_le_iff_dvd (pow_ne_zero _ hJ) hp, Finsupp.le_def]
  intro p
  have e₁ := (Nat.factorization_le_iff_dvd ha hbcd).mpr h₁ p
  have e₂ := (Nat.factorization_le_iff_dvd hb (Nat.lcm_ne_zero ha hcd)).mpr h₂ p
  have e₃ := (Nat.factorization_le_iff_dvd hc (Nat.lcm_ne_zero ha hbd)).mpr h₃ p
  have e₄ := (Nat.factorization_le_iff_dvd hd (Nat.lcm_ne_zero ha hbc)).mpr h₄ p
  simp only [pow_two, Nat.factorization_mul hJ hJ, Nat.factorization_mul ha hb,
    Nat.factorization_mul (mul_ne_zero ha hb) hc,
    Nat.factorization_mul (mul_ne_zero (mul_ne_zero ha hb) hc) hd,
    Nat.factorization_lcm ha hbcd, Nat.factorization_lcm hb hcd,
    Nat.factorization_lcm ha hcd, Nat.factorization_lcm ha hbd,
    Nat.factorization_lcm ha hbc, Nat.factorization_lcm hc hd, Nat.factorization_lcm hb hd,
    Nat.factorization_lcm hb hc, Finsupp.add_apply, Finsupp.sup_apply] at *
  omega

/-- Four reciprocal terms with signed unit numerators. No primality
assumption is imposed; repeated and composite denominators are allowed. -/
theorem lcm_sq_of_balance {a b c d : ℕ}
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0)
    (u v w z : ℤ) (hu : u*u = 1) (hv : v*v = 1) (hw : w*w = 1) (hz : z*z = 1)
    (h : (u:ℚ)/a + (v:ℚ)/b + (w:ℚ)/c + (z:ℚ)/d = 0) :
    (a.lcm (b.lcm (c.lcm d)))^2 ∣ a*b*c*d :=
  lcm_sq_of_each_divides ha hb hc hd (denominator_divides ha hb hc hd u v w z hu h)
    (denominator_divides hb ha hc hd v u w z hv (by linear_combination h))
    (denominator_divides hc ha hb hd w u v z hw (by linear_combination h))
    (denominator_divides hd ha hb hc z u v w hz (by linear_combination h))


private theorem sign_sq {a : ℤ} (ha : a ≠ 0) : a.sign*a.sign = 1 := by
  rcases lt_or_gt_of_ne ha with h | h
  · simp [Int.sign_eq_neg_one_of_neg h]
  · simp [Int.sign_eq_one_of_pos h]

private theorem reciprocal_abs {a : ℤ} (ha : a ≠ 0) :
    (1:ℚ)/a = (a.sign:ℚ)/a.natAbs := by
  have hd : (a.natAbs : ℚ) ≠ 0 :=
    Nat.cast_ne_zero.mpr (Int.natAbs_pos.mpr ha).ne'
  have ha' : (a:ℚ) ≠ 0 := Int.cast_ne_zero.mpr ha
  have he : (a.sign:ℚ)*(a.natAbs:ℚ) = a := by
    simpa only [Int.cast_mul, Int.cast_natCast] using
      congrArg (fun z : ℤ => (z:ℚ)) (Int.sign_mul_natAbs a)
  have hs : (a.sign:ℚ)*(a.sign:ℚ) = 1 := by exact_mod_cast sign_sq ha
  apply (div_eq_div_iff ha' hd).mpr
  rw [← he, ← mul_assoc, hs, one_mul]

/-- The arithmetic core of 575 §2 for ordered reciprocal energy, including
negative integer l_i.  The diagonal pairs are not excluded. -/
theorem lcm_square_dvd {a b c d : ℤ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hc : c ≠ 0) (hd : d ≠ 0)
    (h : (1:ℚ)/a-1/b = 1/c-1/d) :
    (a.natAbs.lcm (b.natAbs.lcm (c.natAbs.lcm d.natAbs)))^2 ∣
      a.natAbs*b.natAbs*c.natAbs*d.natAbs := by
  rw [reciprocal_abs ha, reciprocal_abs hb, reciprocal_abs hc, reciprocal_abs hd] at h
  have h' : (a.sign:ℚ)/a.natAbs + ((-b.sign:ℤ):ℚ)/b.natAbs +
      ((-c.sign:ℤ):ℚ)/c.natAbs + (d.sign:ℚ)/d.natAbs = 0 := by
    push_cast
    simp only [neg_div]
    linear_combination h
  exact lcm_sq_of_balance (Int.natAbs_pos.mpr ha).ne' (Int.natAbs_pos.mpr hb).ne'
    (Int.natAbs_pos.mpr hc).ne' (Int.natAbs_pos.mpr hd).ne'
    a.sign (-b.sign) (-c.sign) d.sign (sign_sq ha) (by simpa only [neg_mul_neg] using sign_sq hb)
    (by simpa only [neg_mul_neg] using sign_sq hc) (sign_sq hd) h'

/-- LCM size bound used before counting signed divisors. -/
theorem lcm_le_square_of_bound {a b c d : ℤ} {B : ℕ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hc : c ≠ 0) (hd : d ≠ 0)
    (ba : a.natAbs ≤ B) (bb : b.natAbs ≤ B) (bc : c.natAbs ≤ B) (bd : d.natAbs ≤ B)
    (h : (1:ℚ)/a-1/b = 1/c-1/d) :
    a.natAbs.lcm (b.natAbs.lcm (c.natAbs.lcm d.natAbs)) ≤ B^2 := by
  have hp := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (Int.natAbs_pos.mpr ha)
    (Int.natAbs_pos.mpr hb)) (Int.natAbs_pos.mpr hc)) (Int.natAbs_pos.mpr hd)
  have hm := Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul ba bb) bc) bd
  have he : B*B*B*B = (B^2)^2 := by ring
  apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
  rw [← he]
  exact (Nat.le_of_dvd hp (lcm_square_dvd ha hb hc hd h)).trans hm

open Finset

abbrev Four := (ℤ × ℤ) × (ℤ × ℤ)
def pairDiff (p : ℤ × ℤ) : ℚ := 1/(p.1:ℚ)-1/(p.2:ℚ)
def box (B : ℕ) : Finset ℤ := (Icc (-(B:ℤ)) (B:ℤ)).erase 0
def quadruples (F : Finset ℤ) : Finset Four := (F ×ˢ F) ×ˢ (F ×ˢ F)
def matching (B : ℕ) : Finset Four :=
  (quadruples (box B)).filter fun p => pairDiff p.1 = pairDiff p.2

private theorem box_limit {a : ℤ} {B : ℕ} (h : a ∈ box B) :
    a ≠ 0 ∧ a.natAbs ≤ B := by
  simp only [box, mem_erase, mem_Icc] at h
  omega

private theorem mem_quadruples {F : Finset ℤ} {a b c d : ℤ} :
    ((a,b),(c,d)) ∈ quadruples F ↔ a ∈ F ∧ b ∈ F ∧ c ∈ F ∧ d ∈ F := by
  simp [quadruples, and_assoc]

private theorem card_quadruples (F : Finset ℤ) :
    (quadruples F).card = F.card^4 := by
  simp only [quadruples, card_product]
  ring

private theorem signed_divisors_card (j : ℕ) : (Int.divisors (j:ℤ)).card =
      2 * j.divisors.card := by
  simp only [Int.divisors, card_disjUnion, card_map, Int.natAbs_natCast]
  omega

private theorem mem_signed_divisors {x : ℤ} {j : ℕ} (h : x.natAbs ∣ j) (hj : j ≠ 0) :
    x ∈ Int.divisors (j:ℤ) := by
  rw [Int.mem_divisors_iff_natAbs_mem_divisors_natAbs, Int.natAbs_natCast, Nat.mem_divisors]
  exact ⟨h,hj⟩

private def assign (p : Four) : Σ _ : ℕ, Four :=
  ⟨p.1.1.natAbs.lcm (p.1.2.natAbs.lcm (p.2.1.natAbs.lcm p.2.2.natAbs)), p⟩

/-- Exact ordered reciprocal-energy count before applying the divisor bound.
No choice of prime powers or removal of diagonal terms enters this audit. -/
theorem energy_card (B : ℕ) : (matching B).card ≤
      ∑ j ∈ Icc 1 (B^2), (2 * j.divisors.card)^4 := by
  let S := (Icc 1 (B^2)).sigma fun j => quadruples (Int.divisors (j:ℤ))
  have hcard : (matching B).card ≤ S.card := by
    apply Finset.card_le_card_of_injOn assign
    · rintro ⟨⟨a,b⟩,⟨c,d⟩⟩ hp
      obtain ⟨hm,hr⟩ := mem_filter.mp hp
      obtain ⟨ha,hb,hc,hd⟩ := mem_quadruples.mp hm
      obtain ⟨ha,ba⟩ := box_limit ha
      obtain ⟨hb,bb⟩ := box_limit hb
      obtain ⟨hc,bc⟩ := box_limit hc
      obtain ⟨hd,bd⟩ := box_limit hd
      have hpos {x : ℤ} (hx : x ≠ 0) : 0 < x.natAbs := Int.natAbs_pos.mpr hx
      have jpos := Nat.lcm_pos (hpos ha) (Nat.lcm_pos (hpos hb) (Nat.lcm_pos (hpos hc) (hpos hd)))
      refine mem_sigma.mpr ⟨mem_Icc.mpr ⟨jpos,lcm_le_square_of_bound ha hb hc hd ba bb bc bd hr⟩,
        mem_quadruples.mpr ⟨?_,?_,?_,?_⟩⟩
      · exact mem_signed_divisors (Nat.dvd_lcm_left _ _) jpos.ne'
      · exact mem_signed_divisors ((Nat.dvd_lcm_left _ _).trans (Nat.dvd_lcm_right _ _)) jpos.ne'
      · exact mem_signed_divisors
          ((Nat.dvd_lcm_left _ _).trans ((Nat.dvd_lcm_right _ _).trans (Nat.dvd_lcm_right _ _))) jpos.ne'
      · exact mem_signed_divisors
          ((Nat.dvd_lcm_right _ _).trans ((Nat.dvd_lcm_right _ _).trans (Nat.dvd_lcm_right _ _))) jpos.ne'
    · intro p _ q _ h
      exact congrArg (fun s : Σ _ : ℕ, Four => s.2) h
  simpa only [S, card_sigma, card_quadruples, signed_divisors_card] using hcard

/-- Dilation of the difference values does not increase overlap energy.
The row indexed by rho maps the finite support injectively; no finite
ambient field or surjectivity is required. -/
theorem overlap_le_energy {T : Type*} [DecidableEq T] (S : Finset T)
    (a : T → ℕ) (ha : ∀ t ∉ S, a t = 0) (rho : T → T)
    (hinj : Function.Injective rho) :
    (∑ t ∈ S, a t * a (rho t)) ≤ ∑ t ∈ S, a t ^ 2 := by
  have hr : (∑ t ∈ S, a (rho t)^2) ≤ ∑ t ∈ S, a t ^ 2 := by
    rw [← sum_image (f := fun t => a t ^ 2) (hinj.injOn)]
    calc
      _ = ∑ t ∈ (S.image rho) ∩ S, a t^2 := by
        rw [← Finset.filter_mem_eq_inter, sum_filter]
        apply sum_congr rfl
        intro t _
        by_cases h : t ∈ S <;> simp [h, ha t]
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg inter_subset_right (by intros; omega)
  have hs : (∑ t ∈ S, 2*(a t*a (rho t))) ≤
      ∑ t ∈ S, (a t^2 + a (rho t)^2) := by
    apply sum_le_sum
    intro t _
    have hn : (0:ℤ) ≤ ((a t : ℤ) - (a (rho t) : ℤ))^2 := sq_nonneg _
    have hq : (2:ℤ)*(a t : ℤ)*(a (rho t) : ℤ) ≤
        (a t : ℤ)^2 + (a (rho t) : ℤ)^2 := by nlinarith
    exact_mod_cast (show (2:ℤ)*((a t : ℤ)*(a (rho t) : ℤ)) ≤
        (a t : ℤ)^2 + (a (rho t) : ℤ)^2 from by simpa [mul_assoc] using hq)
  rw [← mul_sum, sum_add_distrib] at hs
  omega


private def tally {X T : Type*} [DecidableEq T] (P : Finset X) (f : X → T) (t : T) : ℕ :=
  (P.filter fun x => f x = t).card

private def comparisonCount {X T : Type*} [DecidableEq T] (P : Finset X) (f : X → T)
    (rho : T → T) : ℕ :=
  ((P ×ˢ P).filter fun z => f z.2 = rho (f z.1)).card

private theorem comparison_eq {X T : Type*} [DecidableEq T] (P : Finset X) (f : X → T)
    (rho : T → T) :
    comparisonCount P f rho =
      ∑ t ∈ P.image f, tally P f t * tally P f (rho t) := by
  have hm : ∀ x ∈ P, f x ∈ P.image f := fun x hx => mem_image_of_mem f hx
  unfold comparisonCount
  rw [card_filter, sum_product]
  simp only [← card_filter]
  have hfold := (sum_fiberwise_of_maps_to hm (fun x => tally P f (rho (f x)))).symm
  change (∑ x ∈ P, tally P f (rho (f x))) = _
  refine hfold.trans ?_
  apply sum_congr rfl
  intro t _
  calc
    _ = ∑ _ ∈ P with _ = t, tally P f (rho t) := by
      apply sum_congr rfl
      intro x hx
      simp [(mem_filter.mp hx).2]
    _ = _ := by simp [tally, sum_const]

/-- The exact mixed-count version of the Cauchy step. -/
theorem comparison_le_identity {X T : Type*} [DecidableEq T] (P : Finset X) (f : X → T)
    (rho : T → T) (hrho : Function.Injective rho) :
    comparisonCount P f rho ≤ comparisonCount P f id := by
  rw [comparison_eq, comparison_eq]
  simp only [id_eq, ← pow_two]
  apply overlap_le_energy (P.image f) (tally P f) ?_ rho hrho
  intro t ht
  unfold tally
  apply Finset.card_eq_zero.mpr
  apply eq_empty_iff_forall_notMem.mpr
  intro x hx
  exact ht (mem_image.mpr ⟨x,(mem_filter.mp hx).1,(mem_filter.mp hx).2⟩)

/-- Number of quadruples with the two reciprocal differences rescaled by
any fixed nonzero rational factor. The bound is uniform in that factor. -/
theorem dilated_energy_card (B : ℕ) (lambda : ℚ) (hl : lambda ≠ 0) :
    ((((box B ×ˢ box B) ×ˢ (box B ×ˢ box B))).filter
        fun z => pairDiff z.2 = lambda * pairDiff z.1).card ≤
      ∑ j ∈ Icc 1 (B^2), (2 * j.divisors.card)^4 := by
  have h := comparison_le_identity (box B ×ˢ box B) pairDiff (fun t => lambda*t)
    (fun _ _ he => mul_left_cancel₀ hl he)
  have hId : comparisonCount (box B ×ˢ box B) pairDiff id = (matching B).card := by
    unfold comparisonCount matching quadruples
    congr 1
    apply filter_congr
    intro z _
    exact eq_comm
  exact (h.trans_eq hId).trans (energy_card B)

#print axioms denominator_divides
#print axioms lcm_sq_of_each_divides
#print axioms lcm_sq_of_balance
#print axioms lcm_square_dvd
#print axioms lcm_le_square_of_bound
#print axioms energy_card
#print axioms overlap_le_energy
#print axioms comparison_le_identity
#print axioms dilated_energy_card

end GoldbachCollab.ReciprocalEnergyLCM

