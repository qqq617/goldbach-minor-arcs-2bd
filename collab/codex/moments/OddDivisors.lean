import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open Finset Nat ArithmeticFunction
open scoped ArithmeticFunction ArithmeticFunction.Omega Classical
open scoped ArithmeticFunction.Moebius ArithmeticFunction.zeta

/-! Exact square-root Möbius cutoff for the odd-factor reduction of 007. -/
noncomputable section
namespace GoldbachCollab.Moments.Odd

def half (v : ℕ) : ℤ :=
  ∑ d ∈ v.divisors, if d^2 ≤ v then μ d else 0

def pairs (v : ℕ) : ℕ :=
  (v.divisors.filter (fun d => Ω d = 2 ∧ v < d^2)).card

theorem full_mobius {v : ℕ} (h : v ≠ 1) : ∑ d ∈ v.divisors, μ d = 0 := by
  rw [← coe_mul_zeta_apply, moebius_mul_coe_zeta, one_apply_ne h]

theorem half_prime {v : ℕ} (hp : v.Prime) : half v = 1 := by
  have h : v < v^2 := by nlinarith [hp.two_le]
  unfold half
  rw [Finset.sum_eq_single 1]
  · simp [hp.one_lt.le]
  · intro d hd hd'
    have hdeq := (Nat.dvd_prime hp).mp (Nat.mem_divisors.mp hd).1
    rw [hdeq.resolve_left hd', ite_eq_right (not_le.mpr h)]
  · exact fun h => False.elim (h (Nat.one_mem_divisors.mpr hp.ne_zero))

theorem half_dominant {p m : ℕ} (hp : p.Prime) (hm : 1 < m) (hlt : m < p) :
    half (p*m) = 0 := by
  have hm0 : 0 < m := by omega
  have pm0 : p*m ≠ 0 := (mul_pos hp.pos hm0).ne'
  have he : ((p*m).divisors.filter fun d => d^2 ≤ p*m) = m.divisors := by
    ext d
    rw [Finset.mem_filter, Nat.mem_divisors, Nat.mem_divisors]
    constructor
    · rintro ⟨⟨hd, _⟩, hs⟩
      have h0 : 0 < d := Nat.pos_of_dvd_of_pos hd (by omega)
      have hpd : ¬p ∣ d := by
        intro h
        have h1 := Nat.pow_le_pow_left (Nat.le_of_dvd h0 h) 2
        nlinarith [Nat.mul_lt_mul_of_pos_left hlt hp.pos]
      exact ⟨(hp.coprime_iff_not_dvd.mpr hpd).symm.dvd_of_dvd_mul_left hd, hm0.ne'⟩
    · rintro ⟨hd, _⟩
      have h := Nat.le_of_dvd hm0 hd
      exact ⟨⟨dvd_mul_of_dvd_right hd p, pm0⟩, by
        rw [pow_two]
        exact Nat.mul_le_mul (h.trans hlt.le) h⟩
  unfold half
  rw [← Finset.sum_filter, he, full_mobius hm.ne']

theorem card_eq {v : ℕ} (hs : Squarefree v) :
    v.primeFactors.card = Ω v := by
  rw [← cardDistinctFactors_eq_card_primeFactors]
  exact (cardDistinctFactors_eq_cardFactors_iff_squarefree hs.ne_zero).mpr hs

theorem divisor_count {v : ℕ} (hs : Squarefree v) (j : ℕ) :
    (v.divisors.filter (fun d => Ω d = j)).card = Nat.choose (Ω v) j := by
  have he : ∑ d ∈ v.divisors, (if Ω d = j then (1 : ℕ) else 0) =
      ∑ s ∈ v.primeFactors.powerset, (if s.card = j then (1 : ℕ) else 0) := by
    rw [← Nat.divisors_filter_squarefree_of_squarefree hs,
      Nat.sum_divisors_filter_squarefree hs.ne_zero, Nat.factors_eq]
    refine Finset.sum_congr rfl ?_
    intro s hs'
    have hsub : s ⊆ v.primeFactors := Finset.mem_powerset.mp hs'
    have hp : ∀ p ∈ s, p.Prime := fun p h =>
      Nat.prime_of_mem_primeFactors (hsub h)
    have hd : (∏ p ∈ s, p) ∣ v :=
      (Finset.prod_dvd_prod_of_subset s v.primeFactors id hsub).trans
        (Nat.prod_primeFactors_dvd v)
    have hc := card_eq (hs.squarefree_of_dvd hd)
    rw [Nat.primeFactors_prod hp] at hc
    rw [s.prod_val, Function.id_def, hc]
  have hf : v.primeFactors.powerset.filter (fun s => s.card = j) =
      Finset.powersetCard j v.primeFactors := by
    ext s
    rw [Finset.mem_filter, Finset.mem_powerset, Finset.mem_powersetCard]
  simpa only [Finset.sum_boole, Nat.cast_id, hf, Finset.card_powersetCard,
    card_eq hs] using he

theorem sum_pair (v : ℕ) (f : ℕ → ℤ) :
    ∑ x ∈ v.divisorsAntidiagonal, (f x.1 + f x.2) =
      2 * ∑ d ∈ v.divisors, f d := by
  rw [Finset.sum_add_distrib, Nat.sum_divisorsAntidiagonal (fun a _ => f a),
    Nat.sum_divisorsAntidiagonal' (fun _ b => f b), two_mul]

theorem split_square {v d e : ℕ} (hs : Squarefree v) (hv : 1 < v)
    (he : d*e = v) : (d^2 ≤ v ∧ v < e^2) ∨ (e^2 ≤ v ∧ v < d^2) := by
  subst v
  have h := Nat.squarefree_mul_iff.mp hs
  have h0 := hs.ne_zero
  have hd : 0 < d := Nat.pos_of_ne_zero (left_ne_zero_of_mul h0)
  have he' : 0 < e := Nat.pos_of_ne_zero (right_ne_zero_of_mul h0)
  rcases lt_trichotomy d e with hlt|heq|hgt
  · left
    rw [pow_two, pow_two]
    exact ⟨Nat.mul_le_mul_left _ hlt.le, Nat.mul_lt_mul_of_pos_right hlt he'⟩
  · subst e
    have := (Nat.coprime_self d).mp h.1
    simp [this] at hv
  · right
    rw [pow_two, pow_two]
    exact ⟨Nat.mul_le_mul_right _ hgt.le, Nat.mul_lt_mul_of_pos_left hgt hd⟩

theorem half_even {v : ℕ} (hs : Squarefree v) (hv : 1 < v) (heven : Even (Ω v)) :
    half v = 0 := by
  have hm : μ v = 1 := by
    rw [moebius_apply_of_squarefree hs, heven.neg_one_pow]
  let f (d : ℕ) : ℤ := if d^2 ≤ v then μ d else 0
  have hi : (∑ x ∈ v.divisorsAntidiagonal, (f x.1 + f x.2)) =
      ∑ x ∈ v.divisorsAntidiagonal, μ x.1 := by
    refine Finset.sum_congr rfl ?_
    rintro ⟨d,e⟩ h
    have hx : d*e = v := (Nat.mem_divisorsAntidiagonal.mp h).1
    have hde := Nat.squarefree_mul_iff.mp (hx.symm ▸ hs : Squarefree (d*e))
    have heq : μ e = μ d := by
      have hmul := isMultiplicative_moebius.map_mul_of_coprime hde.1
      rw [hx, hm] at hmul
      have hsqd := moebius_sq_eq_one_of_squarefree hde.2.1
      calc
        μ e = (μ d)^2 * μ e := by rw [hsqd, one_mul]
        _ = μ d * (μ d * μ e) := by ring
        _ = μ d := by rw [← hmul, mul_one]
    rcases split_square hs hv hx with ⟨h1,h2⟩|⟨h1,h2⟩ <;>
      simp [f,h1, not_le.mpr h2,heq]
  rw [sum_pair, Nat.sum_divisorsAntidiagonal (fun d _ => μ d), full_mobius hv.ne'] at hi
  change 2 * half v = 0 at hi
  omega

def credit (v d : ℕ) : ℤ :=
  (if Ω d = 0 then 1 else 0) - (if Ω d = 1 then 1 else 0)
    + (if Ω v = 5 then (if Ω d = 2 then 1 else 0)
       - 2 * (if Ω d = 2 ∧ v < d^2 then 1 else 0) else 0)

def Balanced (v : ℕ) : Prop := ∀ p ∈ v.primeFactors, p^2 ≤ v

theorem pair_cases {z x y : ℕ} (h : z = 3 ∨ z = 5) (hs : z = x+y) (hy : 2 ≤ y) :      (z = 3 ∧ x = 0 ∧ y = 3) ∨ (z = 3 ∧ x = 1 ∧ y = 2) ∨
      (z = 5 ∧ x = 0 ∧ y = 5) ∨ (z = 5 ∧ x = 1 ∧ y = 4) ∨
      (z = 5 ∧ x = 2 ∧ y = 3) ∨ (z = 5 ∧ x = 3 ∧ y = 2) := by omega

set_option maxHeartbeats 600000 in
theorem credit_pair {v d e : ℕ} (hs : Squarefree v) (hb : Balanced v)
    (hc : Ω v = 3 ∨ Ω v = 5) (he : d*e = v) (hd : d^2 ≤ v) (hl : v < e^2) :
    μ d = credit v d + credit v e := by
  have hp : d*e ≠ 0 := he.symm ▸ hs.ne_zero
  have hd0 := left_ne_zero_of_mul hp
  have he0 := right_ne_zero_of_mul hp
  have hv : 1 < v := cardFactors_pos_iff_one_lt.mp (by omega)
  have hsum : Ω v = Ω d + Ω e := he ▸ cardFactors_mul hd0 he0
  have he2 : 2 ≤ Ω e := by
    by_contra h
    have hor : Ω e = 0 ∨ Ω e = 1 := by omega
    rcases hor with h0|h1
    · have := (cardFactors_eq_zero_iff_eq_zero_or_one.mp h0).resolve_left he0
      simp [this] at hl
      omega
    · have hprime := cardFactors_eq_one_iff_prime.mp h1
      have hm : e ∈ v.primeFactors :=
        Nat.mem_primeFactors.mpr ⟨hprime, ⟨d, by rw [mul_comm,he]⟩, hs.ne_zero⟩
      exact (not_le.mpr hl) (hb e hm)
  have hsd := hs.squarefree_of_dvd (show d ∣ v from ⟨e,he.symm⟩)
  rw [moebius_apply_of_squarefree hsd]
  have hcases := pair_cases hc hsum he2
  rcases hcases with ⟨a,b,c⟩|⟨a,b,c⟩|⟨a,b,c⟩|⟨a,b,c⟩|⟨a,b,c⟩|⟨a,b,c⟩ <;>
    norm_num [credit,a,b,c,hl,not_lt.mpr hd]

theorem half_credit {v : ℕ} (hs : Squarefree v) (hb : Balanced v)
    (hc : Ω v = 3 ∨ Ω v = 5) :
    half v = ∑ d ∈ v.divisors, credit v d := by
  have hv : 1 < v := cardFactors_pos_iff_one_lt.mp (by omega)
  apply mul_left_cancel₀ (show (2 : ℤ) ≠ 0 by norm_num)
  unfold half
  rw [← sum_pair, ← sum_pair]
  refine Finset.sum_congr rfl ?_
  rintro ⟨d,e⟩ hx
  have he : d*e = v := (Nat.mem_divisorsAntidiagonal.mp hx).1
  rcases split_square hs hv he with ⟨hd,hl⟩|⟨hd,hl⟩
  · simpa only [ite_eq_left hd, ite_eq_right (not_le.mpr hl), add_zero] using
      credit_pair hs hb hc he hd hl
  · simp only [ite_eq_left hd, ite_eq_right (not_le.mpr hl), zero_add]
    rw [add_comm]
    exact credit_pair hs hb hc (by rw [mul_comm,he]) hd hl

theorem half_three {v : ℕ} (hs : Squarefree v) (hb : Balanced v) (hc : Ω v = 3) :
    half v = -2 := by
  rw [half_credit hs hb (.inl hc)]
  simp only [credit, hc, show (3:ℕ) ≠ 5 by decide, ite_false, add_zero,
    Finset.sum_sub_distrib, Finset.sum_boole, divisor_count hs]
  norm_num [Nat.choose]

theorem half_five {v : ℕ} (hs : Squarefree v) (hb : Balanced v) (hc : Ω v = 5) :
    half v = 6 - 2 * (pairs v : ℤ) := by
  rw [half_credit hs hb (.inr hc)]
  simp only [credit,hc,ite_true,Finset.sum_sub_distrib,Finset.sum_add_distrib,
    ← Finset.mul_sum, Finset.sum_boole, divisor_count hs, pairs]
  norm_num [Nat.choose]
  ring

theorem half_unbalanced {v : ℕ} (hv : 1 < v) (hp : ¬v.Prime) (hu : ¬Balanced v) :
    half v = 0 := by
  unfold Balanced at hu
  obtain ⟨p, hp'⟩ := not_forall.mp hu
  obtain ⟨hm, hg⟩ := not_imp.mp hp'
  obtain ⟨hpr, ⟨m, rfl⟩, -⟩ := Nat.mem_primeFactors.mp hm
  have hm0 : m ≠ 0 := by
    intro hm0
    simp [hm0] at hv
  have hm1 : m ≠ 1 := by
    intro hm1
    rw [hm1,mul_one] at hp
    exact hp hpr
  apply half_dominant hpr (by omega)
  by_contra h
  exact hg (by rw [pow_two]; exact Nat.mul_le_mul_left _ (by omega))

/-- Signed row identity used in equation (1) of 007, before summing the analytic weight. -/
theorem row_identity {v : ℕ} (hs : Squarefree v) (hv : 1 < v) (hc : Ω v ≤ 6) :
    (if v.Prime then (1:ℤ) else 0) =
      half v + (if Balanced v ∧ Ω v = 3 then 2 else 0) +
        (if Balanced v ∧ Ω v = 5 then 2 * ((pairs v : ℤ) - 3) else 0) := by
  by_cases hp : v.Prime
  · simp [half_prime hp, hp, cardFactors_eq_one_iff_prime.mpr hp]
  by_cases hb : Balanced v
  · have hh : 0 < Ω v := cardFactors_pos_iff_one_lt.mpr hv
    have hn : Ω v ≠ 1 := fun h => hp (cardFactors_eq_one_iff_prime.mp h)
    by_cases h3 : Ω v = 3
    · simp [hp,hb,h3,half_three hs hb h3]
    by_cases h5 : Ω v = 5
    · simp [hp,hb,h5,half_five hs hb h5]
      ring
    have hev : Even (Ω v) := ⟨Ω v/2, by omega⟩
    simp [hp,h3,h5,half_even hs hv hev]
  · simp [hp,hb,half_unbalanced hv hp hb]

#print axioms full_mobius
#print axioms half_prime
#print axioms half_dominant
#print axioms card_eq
#print axioms divisor_count
#print axioms sum_pair
#print axioms split_square
#print axioms half_even
#print axioms pair_cases
#print axioms credit_pair
#print axioms half_credit
#print axioms half_three
#print axioms half_five
#print axioms half_unbalanced
#print axioms row_identity

end GoldbachCollab.Moments.Odd
