import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Nat.Totient
import Mathlib.Data.ZMod.Units
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

open Finset
namespace GoldbachCollab.SignedPrimeMatching

/-! For the clean-dilate interface of the first box, all denominator
multiplicities are retained until their signed numerators are combined. -/

private theorem clear {P : Finset ℕ} (pr : ∀ p ∈ P, Nat.Prime p)
    (n : ℕ → ℤ) (hz : (∑ p ∈ P, (n p : ℚ) / p) = 0) :
    (∑ p ∈ P, n p * (∏ q ∈ P.erase p, (q : ℤ))) = 0 := by
  have h := congrArg (fun z : ℚ => z * ∏ p ∈ P, (p : ℚ)) hz
  simp only [zero_mul, sum_mul] at h
  have hx : ∀ p ∈ P, ((n p : ℚ) / p) * (∏ q ∈ P, (q : ℚ)) =
      (n p : ℚ) * (∏ q ∈ P.erase p, (q : ℚ)) := by
    intro p hp
    rw [← Finset.mul_prod_erase P (fun x : ℕ => (x : ℚ)) hp,
      ← mul_assoc, div_mul_cancel₀ _ (show (p : ℚ) ≠ 0 by exact_mod_cast (pr p hp).ne_zero)]
  have hx' := Finset.sum_congr rfl hx
  rw [hx'] at h
  have ht := Int.cast_injective (α := ℚ)
  apply ht
  simpa only [Int.cast_sum, Int.cast_mul, Int.cast_prod, Int.cast_natCast, Int.cast_zero] using h

/-- The balance at one prime denominator is divisible by that prime, without
any condition that the original ungrouped list be squarefree. -/
theorem prime_dvd_balance {P : Finset ℕ} (pr : ∀ p ∈ P, Nat.Prime p)
    (n : ℕ → ℤ) (hz : (∑ p ∈ P, (n p : ℚ) / p) = 0)
    {p : ℕ} (hp : p ∈ P) : (p : ℤ) ∣ n p := by
  have e := clear pr n hz
  have : Fact p.Prime := ⟨pr p hp⟩
  have : NeZero p := ⟨(pr p hp).ne_zero⟩
  have e' := congrArg (fun z : ℤ => (z : ZMod p)) e
  simp only [Int.cast_sum, Int.cast_mul, Int.cast_prod, Int.cast_natCast, Int.cast_zero] at e'
  rw [sum_eq_single_of_mem p hp] at e'
  · have hp' : (∏ q ∈ P.erase p, (q : ZMod p)) ≠ 0 := by
      refine prod_ne_zero_iff.mpr fun q hq h => ?_
      have hdiv : p ∣ q := by
        apply Nat.modEq_zero_iff_dvd.mp
        exact (ZMod.natCast_eq_natCast_iff q 0 p).mp (by simpa using h)
      rcases (Nat.dvd_prime (pr q (mem_of_mem_erase hq))).mp hdiv with h1 | h2
      · exact (pr p hp).ne_one h1
      · exact (mem_erase.mp hq).1 h2.symm
    have hz' := (mul_eq_zero.mp e').resolve_right hp'
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd (n p) p).mp hz'
  · intro q hq hne
    have ht : p ∈ P.erase q := mem_erase.mpr ⟨Ne.symm hne, hp⟩
    rw [← mul_prod_erase (P.erase q) (fun x : ℕ => (x : ZMod p)) ht]
    simp

theorem balance_zero {P : Finset ℕ} (pr : ∀ p ∈ P, Nat.Prime p)
    (n : ℕ → ℤ) (hz : (∑ p ∈ P, (n p : ℚ) / p) = 0)
    {p : ℕ} (hp : p ∈ P) (hb : (n p).natAbs < p) : n p = 0 := by
  by_contra hn
  have h := Int.natCast_dvd.mp (prime_dvd_balance pr n hz hp)
  exact (not_le_of_gt hb) (Nat.le_of_dvd (Int.natAbs_pos.mpr hn) h)

/-- The signed numerator grouped by the prime denominator. The sign
order is exactly that of k·(p₁−p₂)−k'·(p₃−p₄). -/
def numerator (d₁ d₂ d₃ d₄ a₁ a₂ a₃ a₄ q : ℕ) : ℤ :=
  (if q=d₁ then (a₁ : ℤ) else 0) - (if q=d₂ then (a₂ : ℤ) else 0) -
  (if q=d₃ then (a₃ : ℤ) else 0) + (if q=d₄ then (a₄ : ℤ) else 0)

theorem termwise_of_eq {d₁ d₂ d₃ d₄ a₁ a₂ a₃ a₄ : ℕ}
    (p₁ : Nat.Prime d₁) (p₂ : Nat.Prime d₂) (p₃ : Nat.Prime d₃) (p₄ : Nat.Prime d₄)
    (hh : (a₁:ℚ)/d₁-(a₂:ℚ)/d₂ = (a₃:ℚ)/d₃-(a₄:ℚ)/d₄)
    (small : ∀ q ∈ ({d₁,d₂,d₃,d₄} : Finset ℕ), a₁+a₂+a₃+a₄ < q) :
    ∀ q, numerator d₁ d₂ d₃ d₄ a₁ a₂ a₃ a₄ q = 0 := by
  let P : Finset ℕ := {d₁,d₂,d₃,d₄}
  let n := numerator d₁ d₂ d₃ d₄ a₁ a₂ a₃ a₄
  have primeP : ∀ q ∈ P, q.Prime := by
    intro q hq
    simp only [P, mem_insert, mem_singleton] at hq
    rcases hq with rfl | rfl | rfl | rfl <;> assumption
  have hsum : (∑ q ∈ P, (n q : ℚ)/q) = 0 := by
    have h1 : d₁ ∈ P := by simp [P]
    have h2 : d₂ ∈ P := by simp [P]
    have h3 : d₃ ∈ P := by simp [P]
    have h4 : d₄ ∈ P := by simp [P]
    simp only [n, numerator, Int.cast_add, Int.cast_sub, Int.cast_ite, Int.cast_natCast,
      Int.cast_zero, add_div, sub_div, sum_add_distrib, sum_sub_distrib]
    simp_rw [ite_div, zero_div, sum_ite_eq', h1, h2, h3, h4, ite_true]
    linear_combination hh
  intro q
  by_cases hq : q ∈ P
  · apply balance_zero primeP n hsum hq
    have hb := small q hq
    unfold n numerator
    split <;> split <;> split <;> split <;> omega
  · have hn1 : q ≠ d₁ := fun h => hq (by simp [P,h])
    have hn2 : q ≠ d₂ := fun h => hq (by simp [P,h])
    have hn3 : q ≠ d₃ := fun h => hq (by simp [P,h])
    have hn4 : q ≠ d₄ := fun h => hq (by simp [P,h])
    simp [numerator, hn1, hn2, hn3, hn4]


/-- Full classification, including the genuine same-denominator case.
The second branch requires a₁≠a₂, which rules out a zero input pair. -/
theorem match_signed {d₁ d₂ d₃ d₄ a₁ a₂ a₃ a₄ : ℕ}
    (p₁ : Nat.Prime d₁) (p₂ : Nat.Prime d₂) (p₃ : Nat.Prime d₃) (p₄ : Nat.Prime d₄)
    (h₁ : 0 < a₁) (h₂ : 0 < a₂) (h₃ : 0 < a₃) (h₄ : 0 < a₄)
    (hnz : d₁ = d₂ → a₁ ≠ a₂)
    (hh : (a₁:ℚ)/d₁-(a₂:ℚ)/d₂ = (a₃:ℚ)/d₃-(a₄:ℚ)/d₄)
    (small : ∀ q ∈ ({d₁,d₂,d₃,d₄} : Finset ℕ), a₁+a₂+a₃+a₄ < q) :
    (d₁ ≠ d₂ ∧ d₁ = d₃ ∧ d₂ = d₄ ∧ a₁ = a₃ ∧ a₂ = a₄) ∨
    (d₁ = d₂ ∧ d₁ = d₃ ∧ d₁ = d₄ ∧ (a₁:ℤ)-a₂ = (a₃:ℤ)-a₄) := by
  have hz := termwise_of_eq p₁ p₂ p₃ p₄ hh small
  by_cases h12 : d₁ = d₂
  · right
    have e3 : d₁ = d₃ := by
      by_contra h13
      have h := hz d₃
      simp only [numerator, Ne.symm h13, ← h12, ite_false, ite_true, sub_zero,
        zero_sub] at h
      by_cases h34 : d₃ = d₄
      · have h' := hz d₁
        simp [numerator, ← h12, h13, ← h34] at h'
        exact (hnz h12) (by omega)
      · rw [ite_eq_right h34, add_zero] at h
        omega
    have e4 : d₁ = d₄ := by
      by_contra h14
      have h := hz d₄
      simp [numerator, ← h12, ← e3, Ne.symm h14] at h
      omega
    have h := hz d₁
    simp only [numerator, ← h12, ← e3, ← e4, ite_true] at h
    exact ⟨h12,e3,e4,by omega⟩
  · left
    have e3 : d₁ = d₃ := by
      by_contra h13
      have h := hz d₁
      simp only [numerator, h12, h13, ite_false, ite_true, sub_zero] at h
      split at h <;> omega
    have e4 : d₂ = d₄ := by
      by_contra h24
      have h := hz d₂
      simp only [numerator, ← e3, Ne.symm h12, h24, ite_false, ite_true,
        sub_zero, add_zero] at h
      omega
    have a := hz d₁
    have b := hz d₂
    simp only [numerator, ← e3, ← e4, h12, ite_false, ite_true, sub_zero,
      add_zero] at a
    simp only [numerator, ← e3, ← e4, Ne.symm h12, ite_false, ite_true,
      sub_zero] at b
    exact ⟨h12,e3,e4,by omega,by omega⟩


/-- In fixed ordered layers, denominator matching also matches g on each
side, so a rational collision of nonzero differences fixes the dilate. -/
theorem same_dilate {d₁ d₂ d₃ d₄ g₁ g₂ g₃ g₄ k k' : ℕ}
    (p₁ : Nat.Prime d₁) (p₂ : Nat.Prime d₂) (p₃ : Nat.Prime d₃) (p₄ : Nat.Prime d₄)
    (hg₁ : 0 < g₁) (hg₂ : 0 < g₂) (hg₃ : 0 < g₃) (hg₄ : 0 < g₄)
    (hk : 0 < k) (hk' : 0 < k')
    (hnz : d₁ = d₂ → g₁ ≠ g₂)
    (layer₁ : d₁ = d₃ → g₁ = g₃) (layer₂ : d₂ = d₄ → g₂ = g₄)
    (hh : (k*g₁:ℚ)/d₁-(k*g₂:ℚ)/d₂ = (k'*g₃:ℚ)/d₃-(k'*g₄:ℚ)/d₄)
    (small : ∀ q ∈ ({d₁,d₂,d₃,d₄} : Finset ℕ), k*g₁+k*g₂+k'*g₃+k'*g₄ < q) :
    d₁ = d₃ ∧ d₂ = d₄ ∧ g₁ = g₃ ∧ g₂ = g₄ ∧ k = k' := by
  have hne : d₁ = d₂ → k*g₁ ≠ k*g₂ := by
    intro h e
    exact hnz h (Nat.mul_left_cancel hk e)
  have hh' : ((k*g₁:ℕ):ℚ)/d₁-((k*g₂:ℕ):ℚ)/d₂ =
      ((k'*g₃:ℕ):ℚ)/d₃-((k'*g₄:ℕ):ℚ)/d₄ := by simpa only [Nat.cast_mul] using hh
  rcases match_signed p₁ p₂ p₃ p₄ (Nat.mul_pos hk hg₁) (Nat.mul_pos hk hg₂)
      (Nat.mul_pos hk' hg₃) (Nat.mul_pos hk' hg₄) hne hh' small with
      ⟨_, e₁, e₂, ea, _⟩ | ⟨e, e₁, e₂, ea⟩
  · obtain rfl := layer₁ e₁
    exact ⟨e₁,e₂,rfl,layer₂ e₂,Nat.mul_right_cancel hg₁ ea⟩
  · have e₂' := e.symm.trans e₂
    obtain rfl := layer₁ e₁
    obtain rfl := layer₂ e₂'
    refine ⟨e₁,e₂',rfl,rfl,?_⟩
    have hkz : ((k:ℤ)-(k':ℤ))*((g₁:ℤ)-(g₂:ℤ)) = 0 := by
      push_cast at ea
      linear_combination ea
    rcases mul_eq_zero.mp hkz with ha | hb
    · exact_mod_cast sub_eq_zero.mp ha
    · exact (hnz e (by exact_mod_cast sub_eq_zero.mp hb)).elim

section CoordinateRecovery
variable {K : Type*} [Field K]

/-- In the u-coordinate the term no longer contains g. -/
theorem residue_at_u {d g l : K} (hl : l ≠ 0) (hd : d ≠ 0)
    (he : d + l*g = 0) : g/d = -l⁻¹ := by
  field_simp
  linear_combination he

/-- In the r-coordinate the inverse difference remembers g. -/
theorem reciprocal_sample {u d g l : K} (hg : g ≠ 0) (_hd : d ≠ 0)
    (he : d + l*g = u) : (g/d)⁻¹ = u/g - l := by
  rw [inv_div]
  field_simp
  linear_combination he

/-- When x₁ and x₂ have equal samples and the l-coordinate is known,
u≠0 in the field recovers the g-coordinate without requiring r>u. -/
theorem recover_g {u d₁ d₂ g₁ g₂ l : K} (hu : u ≠ 0) (hd₁ : d₁ ≠ 0)
    (hd₂ : d₂ ≠ 0) (he₁ : d₁ + l*g₁ = u) (he₂ : d₂ + l*g₂ = u)
    (h : g₁/d₁ = g₂/d₂) : g₁ = g₂ := by
  have h' := (div_eq_div_iff hd₁ hd₂).mp h
  have h0 : u * (g₁-g₂) = 0 := by
    linear_combination h' - g₁*he₂ + g₂*he₁
  exact sub_eq_zero.mp ((mul_eq_zero.mp h0).resolve_left hu)
end CoordinateRecovery

/-- A multiple of u smaller than u in magnitude is zero. This accepts
negative l values on either side, unlike the unsigned representative lemma. -/
theorem int_eq_of_small_cast {u : ℕ} {l₁ l₂ : ℤ}
    (h : (l₁ : ZMod u) = (l₂ : ZMod u))
    (hs : (l₁-l₂).natAbs < u) : l₁ = l₂ := by
  have hd : (u : ℤ) ∣ l₁ - l₂ := by
    apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
    simp [Int.cast_sub, h]
  by_contra hne
  exact (not_le_of_gt hs) (Nat.le_of_dvd
    (Int.natAbs_pos.mpr (sub_ne_zero.mpr hne)) (Int.natCast_dvd.mp hd))

/-- Exact recovery from the two field coordinates. The assumptions are
local and do not require squarefree composite-modulus API. When a single
equality mod c=ur is given, both congruences follow by restriction. -/
theorem recover_l_g {u r d₁ d₂ g₁ g₂ : ℕ} [Fact u.Prime] [Fact r.Prime]
    {l₁ l₂ : ℤ}
    (hd₁ : u = (d₁:ℤ)+l₁*g₁) (hd₂ : u = (d₂:ℤ)+l₂*g₂)
    (hdu₁ : (d₁:ZMod u) ≠ 0) (hdu₂ : (d₂:ZMod u) ≠ 0)
    (hdr₁ : (d₁:ZMod r) ≠ 0) (hdr₂ : (d₂:ZMod r) ≠ 0)
    (hlu₁ : (l₁:ZMod u) ≠ 0) (hlu₂ : (l₂:ZMod u) ≠ 0)
    (hur : (u:ZMod r) ≠ 0)
    (hl : (l₁-l₂).natAbs < u) (hg₁ : g₁ < r) (hg₂ : g₂ < r)
    (hu : (g₁:ZMod u)/d₁ = (g₂:ZMod u)/d₂)
    (hr : (g₁:ZMod r)/d₁ = (g₂:ZMod r)/d₂) :
    l₁ = l₂ ∧ g₁ = g₂ ∧ d₁ = d₂ := by
  have hu₁ : (d₁:ZMod u)+(l₁:ZMod u)*g₁=0 := by
    simpa only [Int.cast_natCast, Int.cast_add, Int.cast_mul, ZMod.natCast_self] using
      (congrArg (fun z : ℤ => (z : ZMod u)) hd₁.symm)
  have hu₂ : (d₂:ZMod u)+(l₂:ZMod u)*g₂=0 := by
    simpa only [Int.cast_natCast, Int.cast_add, Int.cast_mul, ZMod.natCast_self] using
      (congrArg (fun z : ℤ => (z : ZMod u)) hd₂.symm)
  rw [residue_at_u hlu₁ hdu₁ hu₁, residue_at_u hlu₂ hdu₂ hu₂] at hu
  have el := int_eq_of_small_cast (inv_injective (neg_injective hu)) hl
  subst l₂
  have hr₁ : (d₁:ZMod r)+(l₁:ZMod r)*g₁=u := by
    exact_mod_cast
      (congrArg (fun z : ℤ => (z : ZMod r)) hd₁.symm)
  have hr₂ : (d₂:ZMod r)+(l₁:ZMod r)*g₂=u := by
    exact_mod_cast
      (congrArg (fun z : ℤ => (z : ZMod r)) hd₂.symm)
  have eg := ((ZMod.natCast_eq_natCast_iff g₁ g₂ r).mp
    (recover_g hur hdr₁ hdr₂ hr₁ hr₂ hr)).eq_of_lt_of_lt hg₁ hg₂
  subst g₂
  exact ⟨rfl,rfl,by omega⟩

section CleanDeletion
variable {P K Y : Type*} [DecidableEq P] [DecidableEq K] [DecidableEq Y]

/-- Count *ordered* pairs of distinct triples having the same image.
P already packages the ordered sample pair and, if necessary, the layer. -/
def collisions (pairs : Finset P) (dilates : Finset K) (F : P × K → Y) :
    Finset ((P × K) × (P × K)) :=
  ((pairs ×ˢ dilates) ×ˢ (pairs ×ˢ dilates)).filter fun e => e.1 ≠ e.2 ∧ F e.1 = F e.2

/-- Delete the entire ordered pair once it participates at any dilate.
One projection suffices because the collision relation is symmetric. -/
def badPairs (pairs : Finset P) (dilates : Finset K) (F : P × K → Y) : Finset P :=
  (collisions pairs dilates F).image (fun e => e.1.1)

theorem badPairs_card (pairs : Finset P) (dilates : Finset K) (F : P × K → Y) :
    (badPairs pairs dilates F).card ≤ (collisions pairs dilates F).card :=
  card_image_le

theorem badPairs_subset (pairs : Finset P) (dilates : Finset K) (F : P × K → Y) :
    badPairs pairs dilates F ⊆ pairs := by
  intro a ha
  obtain ⟨⟨x,y⟩, hm, rfl⟩ := mem_image.mp ha
  exact (mem_product.mp (mem_product.mp (mem_filter.mp hm).1).1).1

theorem goodPairs_injOn (pairs : Finset P) (dilates : Finset K) (F : P × K → Y) :
    Set.InjOn F (↑((pairs \ badPairs pairs dilates F) ×ˢ dilates) : Set (P × K)) := by
  intro x hx y hy hxy
  by_contra hne
  obtain ⟨hx₁,hx₂⟩ := mem_product.mp (show x ∈ _ from hx)
  obtain ⟨hy₁,hy₂⟩ := mem_product.mp (show y ∈ _ from hy)
  have hx' := mem_sdiff.mp hx₁
  have hy' := mem_sdiff.mp hy₁
  apply hx'.2
  apply mem_image.mpr
  refine ⟨(x,y), mem_filter.mpr ⟨?_, hne, hxy⟩, rfl⟩
  exact mem_product.mpr ⟨mem_product.mpr ⟨hx'.1,hx₂⟩, mem_product.mpr ⟨hy'.1,hy₂⟩⟩

/-- For every nonnegative test weight the clean sum, with *all* dilates,
costs one full-image sum, no factor |K|. The choice of test can follow the
construction of the clean set. -/
theorem goodPairs_weighted {R : Type*} [AddCommMonoid R] [PartialOrder R] [AddLeftMono R]
    (pairs : Finset P) (dilates : Finset K) (F : P × K → Y) (images : Finset Y)
    (hF : ∀ z ∈ pairs ×ˢ dilates, F z ∈ images)
    (w : Y → R) (hw : ∀ y ∈ images, 0 ≤ w y) :
    (∑ z ∈ ((pairs \ badPairs pairs dilates F) ×ˢ dilates), w (F z)) ≤
      ∑ y ∈ images, w y := by
  rw [← sum_image (goodPairs_injOn pairs dilates F)]
  apply sum_le_sum_of_subset_of_nonneg _ (fun y hy _ => hw y hy)
  intro y hy
  obtain ⟨z,hz,rfl⟩ := mem_image.mp hy
  obtain ⟨hp,hk⟩ := mem_product.mp hz
  exact hF z (mem_product.mpr ⟨(mem_sdiff.mp hp).1,hk⟩)
end CleanDeletion


/-- Restrict the actual modular inverse sample to any prime factor. -/
theorem restrict_sample {c p d g : ℕ} [Fact p.Prime] (hp : p ∣ c) (x : ZMod c)
    (hd : (d : ZMod p) ≠ 0) (hx : x * d = g) :
    (ZMod.castHom hp (ZMod p)) x = (g : ZMod p)/d := by
  let f := ZMod.castHom hp (ZMod p)
  have hh := congrArg f hx
  simp only [map_mul, map_natCast] at hh
  exact (eq_div_iff hd).mpr hh

/-- Two inverse constructions for c=u*r can agree only on the same l,g,d. -/
theorem recover_from_sample {u r d₁ d₂ g₁ g₂ : ℕ} [Fact u.Prime] [Fact r.Prime]
    {l₁ l₂ : ℤ} {x : ZMod (u*r)}
    (hd₁ : u = (d₁:ℤ)+l₁*g₁) (hd₂ : u = (d₂:ℤ)+l₂*g₂)
    (hdu₁ : (d₁:ZMod u) ≠ 0) (hdu₂ : (d₂:ZMod u) ≠ 0)
    (hdr₁ : (d₁:ZMod r) ≠ 0) (hdr₂ : (d₂:ZMod r) ≠ 0)
    (hlu₁ : (l₁:ZMod u) ≠ 0) (hlu₂ : (l₂:ZMod u) ≠ 0)
    (hur : (u:ZMod r) ≠ 0)
    (hl : (l₁-l₂).natAbs < u) (hg₁ : g₁ < r) (hg₂ : g₂ < r)
    (hx₁ : x * d₁ = g₁) (hx₂ : x * d₂ = g₂) :
    l₁ = l₂ ∧ g₁ = g₂ ∧ d₁ = d₂ := by
  exact recover_l_g hd₁ hd₂ hdu₁ hdu₂ hdr₁ hdr₂ hlu₁ hlu₂ hur hl hg₁ hg₂
    ((restrict_sample (dvd_mul_right u r) x hdu₁ hx₁).symm.trans
      (restrict_sample (dvd_mul_right u r) x hdu₂ hx₂))
    ((restrict_sample (dvd_mul_left r u) x hdr₁ hx₁).symm.trans
      (restrict_sample (dvd_mul_left r u) x hdr₂ hx₂))

section Shear
variable {R : Type*} [CommRing R]

/-- The new second frequency is λν−μ, not μ and not constrained to zero. -/
def shear (ell : R) : R × R ≃ R × R where
  toFun t := (t.1, ell*t.1 - t.2)
  invFun t := (t.1, ell*t.1 - t.2)
  left_inv := fun _ => Prod.ext rfl (sub_sub_cancel _ _)
  right_inv := fun _ => Prod.ext rfl (sub_sub_cancel _ _)

theorem shear_phase (ell x y ν μ : R) :
    ν*x - μ*y = ν*(x-ell*y) + (shear ell (ν,μ)).2*y := by
  change ν*x - μ*y = ν*(x-ell*y) + (ell*ν-μ)*y
  ring
end Shear


#print axioms prime_dvd_balance
#print axioms balance_zero
#print axioms termwise_of_eq
#print axioms match_signed
#print axioms same_dilate
#print axioms residue_at_u
#print axioms reciprocal_sample
#print axioms recover_g
#print axioms int_eq_of_small_cast
#print axioms recover_l_g
#print axioms restrict_sample
#print axioms recover_from_sample
#print axioms badPairs_card
#print axioms badPairs_subset
#print axioms goodPairs_injOn
#print axioms goodPairs_weighted
#print axioms shear_phase

end GoldbachCollab.SignedPrimeMatching
