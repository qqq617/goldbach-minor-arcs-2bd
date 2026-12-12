import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Nat.Factorization.PrimePow
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.NumberTheory.ArithmeticFunction.VonMangoldt
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
Exact split of a19f at the integer cutoffs of moments/002.
This file proves a conditional equivalence and keeps all estimates explicit.
-/

noncomputable section
namespace GoldbachCollab.Moments.A19

def powerFloor (A : ℕ) (t : ℝ) : ℕ := ⌊(A : ℝ)^t⌋₊
def U (A : ℕ) := powerFloor A (1/16)
def edge (A : ℕ) := powerFloor A (63/64)
def X (A : ℕ) := powerFloor A (1/4)
def Z (A : ℕ) := powerFloor A (1/32)
def Y (A : ℕ) := powerFloor A (127/1000)

def muPrefix (A a : ℕ) : ℂ :=
  ∑ d ∈ Finset.Icc 1 (U A) with d ∣ a, (ArithmeticFunction.moebius d : ℂ)

def left (A n : ℕ) : Finset ℕ :=
  n.divisors.filter (fun a => U A < a ∧ a ≤ X A ∧ U A < n/a)

def primes (A : ℕ) : Finset ℕ :=
  (Finset.Ioc (powerFloor A (111/256)) (powerFloor A (1/2))).filter
    (fun b => b.Prime ∧ ¬ b ∣ A)

def right (A n : ℕ) : ℂ :=
  ∑ b ∈ primes A, if b ∣ A-n then
    (ArithmeticFunction.vonMangoldt b : ℂ) * muPrefix A ((A-n)/b) else 0

def aggregate (f : ℕ → ℕ → ℕ → ℂ) (A : ℕ) : ℂ :=
  ∑ n ∈ Finset.Ioo (edge A) (A-edge A),
    (∑ a ∈ left A n, f A n a) * right A n

def original (A n a : ℕ) : ℂ :=
  muPrefix A a * (ArithmeticFunction.vonMangoldt (n/a) : ℂ)

def small (A n a : ℕ) : ℂ :=
  if a.minFac ≤ Z A then original A n a else 0

def middle (A n a : ℕ) : ℂ :=
  if Z A < a.minFac ∧ a.minFac ≤ Y A then original A n a else 0

def exceptional (A n a : ℕ) : ℂ :=
  if Y A < a.minFac ∧ ¬ ((n/a).Prime ∧ Nat.Coprime n A) then original A n a else 0

def primeRow (A n a : ℕ) : ℂ :=
  if a.Prime ∧ Y A < a ∧ (n/a).Prime ∧ Nat.Coprime n A then
    (Real.log (n/a : ℕ) : ℂ) else 0

def smallOnEven (f : ℕ → ℂ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ A : ℕ, N ≤ A → Even A → |(f A).re| ≤ ε * A

/-- Public statement of L-goldbach-cut-a19faddad0588bddb9af2f0e.
Its arithmetic expression and all quantifiers are retained. -/
def target : Prop :=
  have x1 : ℕ → ℝ → ℕ := fun (x1 : ℕ) (x2 : ℝ) => ⌊(↑x1 : ℝ) ^ x2⌋₊; have x2 : ℕ → ℕ := fun (x2 : ℕ) => x1 x2 (1 / 16 : ℝ); have x3 : ℕ → ℕ := fun (x3 : ℕ) => x1 x3 (63 / 64 : ℝ); have x4 : ℕ → ℕ → ℂ := fun (x4 x5 : ℕ) => ∑ x6 ∈ Finset.Icc (1 : ℕ) (x2 x4) with x6 ∣ x5, (↑((ArithmeticFunction.moebius : ℕ → ℤ) x6) : ℂ); have x5 : ℕ → ℕ → ℂ := fun (x5 x6 : ℕ) => ∑ x7 ∈ x6.divisors with x2 x5 < x7 ∧ x7 ≤ x1 x5 (1 / 4 : ℝ) ∧ x2 x5 < x6 / x7, x4 x5 x7 * (↑((ArithmeticFunction.vonMangoldt : ℕ → ℝ) (x6 / x7)) : ℂ); have x6 : ℕ → Finset ℕ := fun (x6 : ℕ) => {x7 ∈ Finset.Ioc (x1 x6 (111 / 256 : ℝ)) (x1 x6 (1 / 2 : ℝ)) | Nat.Prime x7 ∧ ¬x7 ∣ x6}; ∀ (x7 : ℝ), (0 : ℝ) < x7 → ∃ (x9 : ℕ), ∀ (x10 : ℕ), x9 ≤ x10 → Even x10 → |(∑ x13 ∈ Finset.Ioo (x3 x10) (x10 - x3 x10), x5 x10 x13 * ∑ x14 ∈ x6 x10, if x14 ∣ x10 - x13 then (↑((ArithmeticFunction.vonMangoldt : ℕ → ℝ) x14) : ℂ) * x4 x10 ((x10 - x13) / x14) else (0 : ℂ)).re| ≤ x7 * (↑x10 : ℝ)

theorem target_def : target ↔ smallOnEven (aggregate original) := Iff.rfl

theorem cutoffs {A : ℕ} (hA : 1 ≤ A) :
    1 ≤ U A ∧ Z A ≤ Y A ∧ X A < (Y A + 1)^2 := by
  have hx : (1 : ℝ) ≤ A := by exact_mod_cast hA
  refine ⟨?_, ?_, ?_⟩
  · unfold U powerFloor
    apply Nat.le_floor
    rw [Nat.cast_one]
    exact Real.one_le_rpow hx (by norm_num)
  · exact Nat.floor_mono (Real.rpow_le_rpow_of_exponent_le hx
      (show (1/32 : ℝ) ≤ 127/1000 by norm_num))
  · have h : (A : ℝ)^(127/1000 : ℝ) < ((Y A + 1 : ℕ) : ℝ) :=
      Nat.lt_of_floor_lt (Nat.lt_succ_self (Y A))
    unfold X powerFloor
    apply (Nat.floor_lt (by positivity)).mpr
    rw [Nat.cast_pow]
    calc
      _ ≤ (A : ℝ)^((127/1000 : ℝ) * (2 : ℕ)) :=
        Real.rpow_le_rpow_of_exponent_le hx (by norm_num)
      _ = ((A : ℝ)^(127/1000 : ℝ))^2 :=
        Real.rpow_mul_natCast (by positivity) _ _
      _ < _ := pow_lt_pow_left₀ h (by positivity) (by decide)

theorem prime_of_high {A n a : ℕ} (hA : 1 ≤ A)
    (ha : a ∈ left A n) (h : Y A < a.minFac) : a.Prime := by
  obtain ⟨_, hu, hx, _⟩ := Finset.mem_filter.mp ha
  by_contra hnp
  have h1 := Nat.minFac_sq_le_self (Nat.zero_le _ |>.trans_lt hu) hnp
  have h2 : (Y A+1)^2 ≤ a.minFac^2 := Nat.pow_le_pow_left h _
  exact (not_le.mpr (cutoffs hA).2.2) (h2.trans (h1.trans hx))

theorem prime_prefix {A a : ℕ} (hA : 1 ≤ A)
    (ha : a.Prime) (hu : U A < a) : muPrefix A a = 1 := by
  have he : (Finset.Icc 1 (U A)).filter (fun i => i ∣ a) = {1} := by
    ext i
    rw [Finset.mem_filter, Finset.mem_Icc, Nat.dvd_prime ha, Finset.mem_singleton]
    have := (cutoffs hA).1
    omega
  unfold muPrefix
  rw [he, Finset.sum_singleton, ArithmeticFunction.moebius_apply_one, Int.cast_one]

theorem row_split {A n a : ℕ} (hA : 1 ≤ A) (ha : a ∈ left A n) :
    original A n a = small A n a + middle A n a + exceptional A n a + primeRow A n a := by
  have hzy := (cutoffs hA).2.1
  by_cases h : Y A < a.minFac
  · have hp := prime_of_high hA ha h
    have hh : Y A < a := h.trans_le (Nat.minFac_le hp.pos)
    have hu := (Finset.mem_filter.mp ha).2.1
    have hz : ¬ a.minFac ≤ Z A := not_le.mpr (hzy.trans_lt h)
    have hmid : ¬ (Z A < a.minFac ∧ a.minFac ≤ Y A) := fun e => (not_le.mpr h) e.2
    unfold small middle exceptional primeRow
    rw [ite_eq_right hz, ite_eq_right hmid, zero_add, zero_add]
    by_cases hgood : (n/a).Prime ∧ Nat.Coprime n A
    · rw [ite_eq_right (fun hbad => hbad.2 hgood), ite_eq_left ⟨hp, hh, hgood⟩, zero_add]
      unfold original
      rw [prime_prefix hA hp hu, one_mul, ArithmeticFunction.vonMangoldt_apply_prime hgood.1]
    · rw [ite_eq_left ⟨h, hgood⟩, ite_eq_right (fun hrow => hgood hrow.2.2), add_zero]
  · have hfalse : ¬ (a.Prime ∧ Y A < a ∧ (n/a).Prime ∧ Nat.Coprime n A) := by
      intro hrow
      exact h (by rw [hrow.1.minFac_eq]; exact hrow.2.1)
    rcases le_or_gt a.minFac (Z A) with hz|hz
    · simp [small, middle, exceptional, primeRow, h, hz, hfalse, not_lt.mpr hz]
    · simp [small, middle, exceptional, primeRow, h, hz, hfalse, not_le.mpr hz, le_of_not_gt h]

theorem exact_split {A : ℕ} (hA : 1 ≤ A) :
    aggregate original A = aggregate small A + aggregate middle A +
      aggregate exceptional A + aggregate primeRow A := by
  unfold aggregate
  simp only [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun n _ => ?_
  rw [← add_mul, ← add_mul, ← add_mul]
  simp only [← Finset.sum_add_distrib]
  congr 1
  exact Finset.sum_congr rfl fun a ha => row_split hA ha

theorem small_add {f g : ℕ → ℂ} (hf : smallOnEven f) (hg : smallOnEven g) :
    smallOnEven (fun A => f A + g A) := by
  intro ε hε
  obtain ⟨N, hf⟩ := hf (ε/2) (by linarith)
  obtain ⟨M, hg⟩ := hg (ε/2) (by linarith)
  refine ⟨max N M, fun A hA he => ?_⟩
  rw [Complex.add_re]
  apply le_trans (abs_add_le ..)
  linarith [hf A (le_of_max_le_left hA) he, hg A (le_of_max_le_right hA) he]

/-- Under the three discarded-sum estimates, the target and the remaining
prime-only estimate are logically equivalent, with the original even quantifier. -/
theorem target_iff_primeRow
    (hs : smallOnEven (aggregate small))
    (hm : smallOnEven (aggregate middle))
    (hx : smallOnEven (aggregate exceptional)) :
    target ↔ smallOnEven (aggregate primeRow) := by
  rw [target_def]
  have hrest := small_add (small_add hs hm) hx
  constructor
  · intro ht ε hε
    obtain ⟨N, hN⟩ := ht (ε/2) (by linarith)
    obtain ⟨M, hM⟩ := hrest (ε/2) (by linarith)
    refine ⟨max 1 (max N M), fun A hA he => ?_⟩
    have hOne := le_of_max_le_left hA
    have hNM := le_of_max_le_right hA
    have hid := (sub_eq_of_eq_add' (exact_split hOne)).symm
    rw [hid, Complex.sub_re]
    apply le_trans (abs_sub ..)
    linarith [hN A (le_of_max_le_left hNM) he, hM A (le_of_max_le_right hNM) he]
  · intro hp ε hε
    obtain ⟨N, hN⟩ := small_add hrest hp ε hε
    refine ⟨max 1 N, fun A hA he => ?_⟩
    rw [exact_split (le_of_max_le_left hA)]
    exact hN A (le_of_max_le_right hA) he

#print axioms target_def
#print axioms cutoffs
#print axioms prime_of_high
#print axioms prime_prefix
#print axioms row_split
#print axioms exact_split
#print axioms small_add
#print axioms target_iff_primeRow

open Finset Filter

/-- A superset of the exceptional support. The first image covers a
proper power in the v slot. The second covers a factor shared with A. -/
def bad (A : ℕ) : Finset ℕ :=
  (((Icc 1 (X A)) ×ˢ ((Icc 1 A.sqrt) ×ˢ (Icc 1 (Nat.log 2 A)))).image
    (fun t => t.1 * t.2.1 ^ t.2.2)) ∪
  ((A.primeFactors ×ˢ (Icc 1 (powerFloor A (7/8)))).image (fun t => t.1 * t.2))

theorem card_primes {x A : ℕ} (hx : 0 < x) (hxA : x ≤ A) :
    x.primeFactors.card ≤ Nat.log 2 A := by
  apply Nat.le_log_of_pow_le (by decide)
  calc
    _ = ∏ _p ∈ x.primeFactors, (2 : ℕ) := by rw [Finset.prod_const]
    _ ≤ ∏ p ∈ x.primeFactors, p :=
      Finset.prod_le_prod (fun p hp => (Nat.prime_of_mem_primeFactors hp).two_le)
    _ ≤ x := Nat.le_of_dvd hx (Nat.prod_primeFactors_dvd _)
    _ ≤ A := hxA

theorem quotient_small {A a v : ℕ} (hA : 1 ≤ A) (h : Y A < a) (hm : a*v ≤ A) :
    v ≤ powerFloor A (7/8) := by
  have hx : (1 : ℝ) ≤ A := by exact_mod_cast hA
  have hp := lt_of_lt_of_le zero_lt_one hx
  have ha : (A : ℝ)^(1/8 : ℝ) ≤ (a : ℝ) :=
    le_trans (Real.rpow_le_rpow_of_exponent_le hx (by norm_num : (1/8:ℝ) ≤ 127/1000))
      (Nat.lt_of_floor_lt h).le
  apply Nat.le_floor
  apply le_of_mul_le_mul_left _ (Real.rpow_pos_of_pos hp (1/8:ℝ))
  calc
    _ ≤ (a : ℝ) * v := mul_le_mul_of_nonneg_right ha (by positivity)
    _ ≤ (A : ℝ) := by exact_mod_cast hm
    _ = _ := by rw [← Real.rpow_add hp]; norm_num

theorem exceptional_support {A n a : ℕ} (hA : 1 ≤ A) (hn : n ≤ A)
    (ha : a ∈ left A n) (hne : exceptional A n a ≠ 0) : n ∈ bad A := by
  have ha' := Finset.mem_filter.mp ha
  have hx := ha'.2.2.1
  have had := (Nat.mem_divisors.mp ha'.1).1
  have hvpos : 1 ≤ n/a := by have := ha'.2.2.2; omega
  have hid := Nat.mul_div_cancel' had
  have hcond : Y A < a.minFac ∧ ¬ ((n/a).Prime ∧ Nat.Coprime n A) := by
    by_contra h
    exact hne (ite_eq_right h)
  have hp := prime_of_high hA ha hcond.1
  have hm : a*(n/a) ≤ A := hid.trans_le hn
  by_cases hv : (n/a).Prime
  · apply Finset.mem_union.mpr
    right
    have hnot : ¬n.Coprime A := fun hc => hcond.2 ⟨hv, hc⟩
    obtain ⟨p, hpp, hpn, hpa⟩ := Nat.Prime.not_coprime_iff_dvd.mp hnot
    have hmem := Nat.mem_primeFactors.mpr ⟨hpp,hpa,show A ≠ 0 by omega⟩
    rw [← hid] at hpn
    rcases hpp.dvd_mul.mp hpn with h|h
    · have heq := (hp.dvd_iff_eq hpp.ne_one).mp h
      have hsmall := quotient_small hA (hcond.1.trans_le (Nat.minFac_le hp.pos)) hm
      exact Finset.mem_image.mpr ⟨(p,n/a), mem_product.mpr
        ⟨hmem, mem_Icc.mpr ⟨hvpos,hsmall⟩⟩, by dsimp; rw [← heq]; exact hid⟩
    · have heq := (hv.dvd_iff_eq hpp.ne_one).mp h
      have hx' : X A ≤ powerFloor A (7/8) :=
        Nat.floor_mono (Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hA)
          (by norm_num : (1/4:ℝ) ≤ 7/8))
      exact Finset.mem_image.mpr ⟨(p,a), mem_product.mpr
        ⟨hmem, mem_Icc.mpr ⟨hp.pos,hx.trans hx'⟩⟩, by dsimp; rw [← heq, mul_comm]; exact hid⟩
  · apply Finset.mem_union.mpr
    left
    have hvn : ArithmeticFunction.vonMangoldt (n/a) ≠ 0 := by
      intro hz
      apply hne
      simp [exceptional, original, hz]
    obtain ⟨p,k,hp',hk,hpk⟩ :=
      (isPrimePow_nat_iff _).mp (ArithmeticFunction.vonMangoldt_ne_zero_iff.mp hvn)
    have h2 : 2 ≤ k := by
      by_contra h
      have he : k = 1 := by omega
      rw [he, pow_one] at hpk
      exact hv (hpk ▸ hp')
    have hh : p^k ≤ A := hpk.trans_le ((Nat.div_le_self _ _).trans hn)
    have hs := Nat.le_sqrt'.mpr ((Nat.pow_le_pow_right hp'.pos h2).trans hh)
    have hl := Nat.le_log_of_pow_le (by decide : 1 < 2)
      ((Nat.pow_le_pow_left hp'.two_le k).trans hh)
    exact Finset.mem_image.mpr ⟨(a,p,k), mem_product.mpr
      ⟨mem_Icc.mpr ⟨hp.pos,hx⟩, mem_product.mpr
        ⟨mem_Icc.mpr ⟨hp'.pos,hs⟩,mem_Icc.mpr ⟨hk,hl⟩⟩⟩, by dsimp; rw [hpk, hid]⟩

#print axioms exceptional_support

theorem card_bad {A : ℕ} (hA : 1 ≤ A) :
    ((bad A).card : ℝ) ≤ 2 * (A:ℝ)^(7/8:ℝ) * Nat.log 2 A := by
  have h1 : (1:ℝ) ≤ A := by exact_mod_cast hA
  have hp := zero_lt_one.trans_le h1
  have hc : (bad A).card ≤ X A * (A.sqrt * Nat.log 2 A) +
      A.primeFactors.card * powerFloor A (7/8) := by
    unfold bad
    refine (Finset.card_union_le _ _).trans
      ((Nat.add_le_add Finset.card_image_le Finset.card_image_le).trans ?_)
    simp only [card_product, Nat.card_Icc, Nat.add_sub_cancel]
    exact le_rfl
  have hx : (X A : ℝ) ≤ (A:ℝ)^(1/4:ℝ) := Nat.floor_le (by positivity)
  have hy : (powerFloor A (7/8) : ℝ) ≤ (A:ℝ)^(7/8:ℝ) := Nat.floor_le (by positivity)
  have hs : (A.sqrt : ℝ) ≤ (A:ℝ)^(1/2:ℝ) := by
    rw [← Real.sqrt_eq_rpow]
    apply Real.le_sqrt_of_sq_le
    exact_mod_cast (Nat.le_sqrt'.mp (le_rfl : A.sqrt ≤ A.sqrt))
  have hz : (X A : ℝ) * A.sqrt ≤ (A:ℝ)^(7/8:ℝ) := by
    refine (mul_le_mul hx hs (by positivity) (by positivity)).trans ?_
    rw [← Real.rpow_add hp]
    exact Real.rpow_le_rpow_of_exponent_le h1 (by norm_num)
  have hcard : (A.primeFactors.card:ℝ) ≤ Nat.log 2 A := by
    exact_mod_cast card_primes hA (le_refl A)
  calc
    _ ≤ (X A:ℝ) * ((A.sqrt:ℝ) * Nat.log 2 A) +
        (A.primeFactors.card:ℝ) * powerFloor A (7/8) := by exact_mod_cast hc
    _ = (X A:ℝ) * A.sqrt * Nat.log 2 A +
        (A.primeFactors.card:ℝ) * powerFloor A (7/8) := by ring
    _ ≤ (A:ℝ)^(7/8:ℝ) * Nat.log 2 A +
        (Nat.log 2 A:ℝ) * (A:ℝ)^(7/8:ℝ) :=
          add_le_add (mul_le_mul_of_nonneg_right hz (by positivity))
            (mul_le_mul hcard hy (by positivity) (by positivity))
    _ = _ := by ring

theorem prefix_norm (A c : ℕ) : ‖muPrefix A c‖ ≤ (U A : ℝ) := by
  let S := (Finset.Icc 1 (U A)).filter (fun d => d ∣ c)
  have hc : S.card ≤ U A := by
    exact (card_filter_le _ _).trans (by simp [Nat.card_Icc])
  calc
    _ ≤ ∑ _d ∈ S, (1:ℝ) := by
      apply norm_sum_le_of_le
      intro d _
      rw [Complex.norm_intCast, ← Int.cast_abs]
      exact_mod_cast (ArithmeticFunction.abs_moebius_le_one (n := d))
    _ = (S.card:ℝ) := by simp
    _ ≤ _ := by exact_mod_cast hc

theorem mangoldt_norm {x A : ℕ} (hx : 1 ≤ x) (hxA : x ≤ A) :
    ‖(ArithmeticFunction.vonMangoldt x : ℂ)‖ ≤ Real.log A := by
  rw [Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg ArithmeticFunction.vonMangoldt_nonneg]
  exact ArithmeticFunction.vonMangoldt_le_log.trans
    (Real.log_le_log (by positivity) (by exact_mod_cast hxA))

theorem supported_norm {s t : Finset ℕ} (f : ℕ → ℂ) {B : ℝ} (hB : 0 ≤ B)
    (h : ∀ i ∈ s, f i ≠ 0 → i ∈ t ∧ ‖f i‖ ≤ B) :
    ‖∑ i ∈ s, f i‖ ≤ (t.card:ℝ) * B := by
  let u := s.filter (fun i => f i ≠ 0)
  have hsub : u ⊆ t := by
    intro i hi
    obtain ⟨hi', hn⟩ := mem_filter.mp hi
    exact (h i hi' hn).1
  have heq : ∑ i ∈ u, f i = ∑ i ∈ s, f i := by
    apply sum_subset (filter_subset _ _)
    intro i hi hn
    by_contra hne
    exact hn (mem_filter.mpr ⟨hi,hne⟩)
  rw [← heq]
  calc
    _ ≤ ∑ _i ∈ u, B := norm_sum_le_of_le _ (fun i hi =>
      (h i (mem_filter.mp hi).1 (mem_filter.mp hi).2).2)
    _ = (u.card:ℝ)*B := by simp
    _ ≤ _ := mul_le_mul_of_nonneg_right (by exact_mod_cast card_le_card hsub) hB

theorem left_exception_norm {A n : ℕ} (hA : 1 ≤ A) (hn : 1 ≤ n) (hnA : n ≤ A) :
    ‖∑ a ∈ left A n, exceptional A n a‖ ≤ (Nat.log 2 A : ℝ) * Real.log A := by
  have hlog := Real.log_nonneg (by exact_mod_cast hA : (1:ℝ) ≤ A)
  have hcount : (n.primeFactors.card:ℝ) ≤ Nat.log 2 A := by
    exact_mod_cast card_primes hn hnA
  refine le_trans (supported_norm (exceptional A n) hlog ?_)
    (mul_le_mul_of_nonneg_right hcount hlog)
  intro a ha hne
  have hc : Y A < a.minFac ∧ ¬ ((n/a).Prime ∧ Nat.Coprime n A) := by
    by_contra h
    exact hne (ite_eq_right h)
  have hp := prime_of_high hA ha hc.1
  obtain ⟨hd,hu,_,hv⟩ := mem_filter.mp ha
  refine ⟨Nat.mem_primeFactors.mpr ⟨hp, (Nat.mem_divisors.mp hd).1, by omega⟩, ?_⟩
  unfold exceptional
  rw [ite_eq_left hc, original, prime_prefix hA hp hu, one_mul]
  exact mangoldt_norm (by omega) ((Nat.div_le_self n a).trans hnA)

theorem right_norm {A n : ℕ} (hA : 1 ≤ A) (hn : n < A) :
    ‖right A n‖ ≤ (Nat.log 2 A : ℝ) * (Real.log A * (U A:ℝ)) := by
  have hlog := Real.log_nonneg (by exact_mod_cast hA : (1:ℝ) ≤ A)
  have hcount : ((A-n).primeFactors.card:ℝ) ≤ Nat.log 2 A := by
    exact_mod_cast card_primes (Nat.sub_pos_of_lt hn) (Nat.sub_le A n)
  have hb := mul_nonneg hlog (Nat.cast_nonneg (α := ℝ) (U A))
  unfold right
  refine le_trans (supported_norm _ hb ?_) (mul_le_mul_of_nonneg_right hcount hb)
  intro b hmem hne
  have hd : b ∣ A-n := by
    by_contra h
    exact hne (ite_eq_right h)
  have hp := (mem_filter.mp hmem).2.1
  refine ⟨Nat.mem_primeFactors.mpr ⟨hp,hd,by omega⟩, ?_⟩
  rw [ite_eq_left hd, norm_mul]
  have hba := (Nat.le_of_dvd (Nat.sub_pos_of_lt hn) hd).trans (Nat.sub_le A n)
  exact mul_le_mul (mangoldt_norm hp.pos hba) (prefix_norm _ _) (norm_nonneg _) hlog

#print axioms card_bad
#print axioms left_exception_norm
#print axioms right_norm

theorem exceptional_finite {A : ℕ} (hA : 1 ≤ A) :
    ‖aggregate exceptional A‖ ≤
      2 * (A:ℝ)^(15/16:ℝ) * (Nat.log 2 A:ℝ)^3 * (Real.log A)^2 := by
  have h1 : (1:ℝ) ≤ A := by exact_mod_cast hA
  have hlog := Real.log_nonneg h1
  let B := ((Nat.log 2 A:ℝ)*Real.log A)*((Nat.log 2 A:ℝ)*(Real.log A*(U A:ℝ)))
  have hb : 0 ≤ B := by unfold B; positivity
  have hbound : ‖aggregate exceptional A‖ ≤ ((bad A).card:ℝ)*B := by
    unfold aggregate
    apply supported_norm _ hb
    intro n hn hne
    obtain ⟨hl, hu⟩ := mem_Ioo.mp hn
    have hn' : n < A := hu.trans_le (Nat.sub_le _ _)
    have hn0 : 1 ≤ n := by omega
    constructor
    · by_contra hbad
      have hzero : ∑ a ∈ left A n, exceptional A n a = 0 := by
        apply sum_eq_zero
        intro a ha
        by_contra hneq
        exact hbad (exceptional_support hA hn'.le ha hneq)
      exact hne (by rw [hzero, zero_mul])
    · rw [norm_mul]
      exact mul_le_mul (left_exception_norm hA hn0 hn'.le) (right_norm hA hn')
        (norm_nonneg _) (by positivity)
  have hU : (U A:ℝ) ≤ (A:ℝ)^(1/16:ℝ) := Nat.floor_le (by positivity)
  calc
    _ ≤ (2*(A:ℝ)^(7/8:ℝ)*Nat.log 2 A)*B :=
      hbound.trans (mul_le_mul_of_nonneg_right (card_bad hA) hb)
    _ = 2*((A:ℝ)^(7/8:ℝ)*(U A:ℝ))*(Nat.log 2 A:ℝ)^3*(Real.log A)^2 := by
      unfold B
      ring
    _ ≤ 2*((A:ℝ)^(7/8:ℝ)*(A:ℝ)^(1/16:ℝ))*(Nat.log 2 A:ℝ)^3*(Real.log A)^2 := by
      gcongr
    _ = _ := by
      rw [← Real.rpow_add (zero_lt_one.trans_le h1)]
      norm_num

theorem natlog_real {A : ℕ} (hA : 1 ≤ A) :
    (Nat.log 2 A:ℝ) ≤ Real.log A / Real.log 2 := by
  rw [le_div_iff₀ (Real.log_pos (by norm_num : (1:ℝ) < 2)), ← Real.log_pow]
  exact Real.log_le_log (by positivity)
    (by exact_mod_cast (Nat.pow_log_le_self 2 (show A ≠ 0 by omega)))

/-- No hypotheses: the exceptional contribution is o(A) at all integer targets. -/
theorem exceptional_small : smallOnEven (aggregate exceptional) := by
  intro ε hε
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hlim := isLittleO_log_rpow_rpow_atTop (5:ℝ) (by norm_num : (0:ℝ) < 1/16)
  have hbound := (hlim.comp_tendsto
    (tendsto_natCast_atTop_atTop (R := ℝ))).bound
    (by positivity : 0 < ε*(Real.log 2)^3/2)
  obtain ⟨N, hN⟩ := eventually_atTop.mp hbound
  refine ⟨max 1 N, fun A hA _he => ?_⟩
  have ha := le_of_max_le_left hA
  have h1 : (1:ℝ) ≤ A := by exact_mod_cast ha
  have hp := zero_lt_one.trans_le h1
  have hlog := Real.log_nonneg h1
  have h5 := hN A (le_of_max_le_right hA)
  change ‖(Real.log A) ^ (5:ℝ)‖ ≤ ε*(Real.log 2)^3/2 * ‖(A:ℝ)^(1/16:ℝ)‖ at h5
  rw [show (5:ℝ) = ((5:ℕ) : ℝ) by norm_num, Real.rpow_natCast,
      Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (by positivity),
      abs_of_nonneg (by positivity)] at h5
  calc
    _ ≤ ‖aggregate exceptional A‖ := Complex.abs_re_le_norm _
    _ ≤ _ := exceptional_finite ha
    _ ≤ 2*(A:ℝ)^(15/16:ℝ)*(Real.log A / Real.log 2)^3*(Real.log A)^2 := by
      gcongr
      exact natlog_real ha
    _ = (2*(A:ℝ)^(15/16:ℝ)/(Real.log 2)^3)*(Real.log A)^5 := by ring
    _ ≤ (2*(A:ℝ)^(15/16:ℝ)/(Real.log 2)^3)*
        (ε*(Real.log 2)^3/2 * (A:ℝ)^(1/16:ℝ)) :=
      mul_le_mul_of_nonneg_left h5 (by positivity)
    _ = ε * ((A:ℝ)^(15/16:ℝ)*(A:ℝ)^(1/16:ℝ)) := by field_simp
    _ = _ := by rw [← Real.rpow_add hp]; norm_num

/-- The only analytic premises here are the short-prime estimate
and the middle-prime estimate. The exceptional input is discharged. -/
theorem reduce_to_primes
    (hs : smallOnEven (aggregate small))
    (hm : smallOnEven (aggregate middle)) :
    target ↔ smallOnEven (aggregate primeRow) :=
  target_iff_primeRow hs hm exceptional_small

#print axioms card_primes
#print axioms quotient_small
#print axioms prefix_norm
#print axioms mangoldt_norm
#print axioms supported_norm
#print axioms exceptional_finite
#print axioms natlog_real
#print axioms exceptional_small
#print axioms reduce_to_primes

end GoldbachCollab.Moments.A19
end
