import LowArithmetic

/-! Size of the marked prime and of the actual collision denominator, after
removing any common divisor with n. -/

noncomputable section
open Finset Filter
open scoped Classical
namespace GoldbachB13Mid.Low

theorem high_support {n : ℕ} {hn : 1 ≤ n} {i : Item} (hi : i ∈ (highZone hn).items)
    {D x q : ℕ} (hD : modeCap n ≤ D) (hq : q ∈ highDivisors D x i) :
    movingCap n < itemStep i ∧ modeCap n < q ∧ i.1 ∣ q ∧ q ∣ itemStep i ∧
    q.gcd n ≤ gcdCap n ∧ n.gcd (itemStep i) ≤ gcdCap n := by
  have hg := (mem_filter.mp hi).2
  have hv := (mem_filter.mp (mem_filter.mp hi).1).2
  obtain ⟨hm,hgt,hb⟩ := mem_filter.mp hq
  have hqv : q ∣ itemStep i :=
    (Nat.dvd_of_mem_divisors hm).trans (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left ..))
  have hpos := Nat.gcd_pos_of_pos_left (itemStep i) hn
  have hle := Nat.le_of_dvd hpos (Nat.gcd_dvd_gcd_of_dvd_right n hqv)
  rw [Nat.gcd_comm q n]
  exact ⟨hv, hD.trans_lt hgt, hb, hqv, hle.trans hg, hg⟩

theorem marked_prime_lower {n : ℕ} {hn : 1 ≤ n} {i : Item} (hi : i ∈ (highZone hn).items)
    {δ : ℝ} (hv : floorPow n (1/2-δ) ≤ movingCap n) :
    floorPow n (7/16-δ) < i.1 := by
  have hs := (highZone hn).sub hi
  have hp := low_pow_lt (hv.trans_lt (mem_filter.mp (mem_filter.mp hi).1).2)
  have hd : (i.2 : ℝ) ≤ (n : ℝ)^(1/16 : ℝ) := low_le_pow (largeStepItem_data hs).2.2
  have hnR : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  rw [itemStep, Nat.cast_mul] at hp
  by_contra! h
  have hM := mul_le_mul hd (low_le_pow h) (Nat.cast_nonneg _) (by positivity)
  rw [← Real.rpow_add hnR, show 1/16+(7/16-δ) = 1/2-δ by ring] at hM
  exact hp.not_ge hM

theorem reduced_lower {n q : ℕ} (hn : 1 ≤ n) {δ : ℝ}
    (hCap : floorPow n (1/2-δ/2) ≤ modeCap n)
    (hF : modulusLoss n ≤ (n : ℝ)^(δ/2))
    (hq : modeCap n < q) (hg : q.gcd n ≤ gcdCap n) :
    floorPow n (1/2-δ) < q / q.gcd n := by
  have hnR : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hG : (q.gcd n : ℝ) ≤ (n : ℝ)^(δ/2) :=
    (Nat.cast_le.mpr hg).trans ((Nat.floor_le (zero_le_one.trans (loss_one n))).trans hF)
  have hqR := low_pow_lt (hCap.trans_lt hq)
  by_contra! h
  have hm := mul_le_mul (low_le_pow h) hG (Nat.cast_nonneg _) (by positivity)
  rw [← Nat.cast_mul, Nat.div_mul_cancel (Nat.gcd_dvd_left q n), ← Real.rpow_add hnR,
    show 1/2-δ+δ/2 = 1/2-δ/2 by ring] at hm
  exact hqR.not_ge hm

/-- The same N works for every row, argument and retained denominator. -/
theorem effective_support {δ : ℝ} (hδ : 0 < δ) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ (hn : 1 ≤ n) (i : Item), i ∈ (highZone hn).items →
      floorPow n (7/16-δ) < i.1 ∧
      ∀ D ≥ modeCap n, ∀ x q, q ∈ highDivisors D x i →
        floorPow n (1/2-δ) < q / q.gcd n := by
  obtain ⟨N₁,h₁⟩ := movingCap_dominates hδ
  obtain ⟨N₂,h₂⟩ := modeCap_dominates (half_pos hδ)
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop N₁, eventually_ge_atTop N₂,
    loss_small (half_pos hδ) 1 zero_le_one] with n hn₁ hn₂ hF
  rw [one_mul] at hF
  intro hn i hi
  refine ⟨marked_prime_lower hi (h₁ n hn₁), fun D hD x q hq => ?_⟩
  obtain ⟨_,hl,_,_,hg,_⟩ := high_support hi hD hq
  exact reduced_lower hn (h₂ n hn₂) hF hl hg

end GoldbachB13Mid.Low
end
#print axioms GoldbachB13Mid.Low.high_support
#print axioms GoldbachB13Mid.Low.effective_support
