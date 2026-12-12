import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Int.ModEq
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Finite checks of 002–004 and 010. None of the analytic estimates are assumed here.
-/
namespace GoldbachCollab.ShiftArithmetic

/-- A prime exceeding the short cutoff can be cancelled from every divisor test. -/
theorem short_test {b e c : ℕ} (hb : b.Prime) (he : 0 < e) (hlt : e < b) :
    e ∣ b*c ↔ e ∣ c := by
  have hc := hb.coprime_iff_not_dvd.mpr (fun h => (not_le.mpr hlt) (Nat.le_of_dvd he h))
  exact ⟨hc.symm.dvd_of_dvd_mul_left, fun h => dvd_mul_of_dvd_right h _⟩

/-- No factor of the marked prime can be extracted in a compatible gcd. -/
theorem common_short {b e q k : ℕ} (hc : b.Coprime k)
    (hk : Nat.gcd (b*e) q ∣ k) : Nat.gcd (b*e) q ∣ e := by
  have h : (Nat.gcd (b*e) q).Coprime b := (hc.of_dvd_right hk).symm
  exact h.dvd_of_dvd_mul_left (Nat.gcd_dvd_left _ _)

theorem reduced_gcd {δ F w : ℕ} (hd : 0 < δ) :
    Nat.gcd (δ * F) (δ * w) = δ ↔ Nat.Coprime F w := by
  rw [Nat.gcd_mul_left, Nat.coprime_iff_gcd_eq_one]
  constructor
  · intro h
    exact Nat.eq_of_mul_eq_mul_left hd (h.trans (mul_one δ).symm)
  · intro h
    rw [h,mul_one]

def densityNum (e q k : ℕ) : ℕ :=
  if Nat.gcd e q ∣ k then Nat.gcd e q else 0

theorem cancel_centre {b e q k : ℕ} (hb : b.Prime) (hq : ¬ b ∣ q) :
    densityNum (b*e) q k = densityNum e q k := by
  unfold densityNum
  rw [Nat.Coprime.gcd_mul_left_cancel e (hb.coprime_iff_not_dvd.mpr hq)]

theorem retained_centre {b e r k : ℕ} (hc : b.Coprime e) :
    densityNum (b*e) (b*r) k =
      (if b * Nat.gcd e r ∣ k then b * Nat.gcd e r else 0) ∧
    densityNum e (b*r) k = densityNum e r k := by
  have h : Nat.gcd e (b*r) = Nat.gcd e r := by
    rw [Nat.gcd_comm, Nat.Coprime.gcd_mul_left_cancel r hc, Nat.gcd_comm]
  unfold densityNum
  rw [Nat.gcd_mul_left, h]
  exact ⟨rfl,rfl⟩

theorem shift_residue {δ F w a p z σ : ℤ} (hd : δ ≠ 0)
    (heq : δ*w*z = σ*(δ*F*p) + δ*a) :
    w*z ≡ a [ZMOD F] ∧ (σ^2 = 1 → F*p ≡ -σ*a [ZMOD w]) := by
  have ht : w*z = σ*(F*p) + a := by
    apply mul_left_cancel₀ hd
    linear_combination heq
  constructor
  · rw [Int.modEq_iff_dvd]
    exact ⟨-σ*p, by rw [ht]; ring⟩
  · intro hs
    rw [Int.modEq_iff_dvd]
    refine ⟨-σ*z, ?_⟩
    linear_combination σ * ht + (F*p) * hs

/-- A common inverse modulo u₁u₂d serves both original moduli even if u₁,u₂
    are not coprime. -/
theorem phase_merge {w d u₁ u₂ x : ℤ}
    (hx : w*x ≡ 1 [ZMOD u₁*u₂*d]) (a h₁ h₂ : ℤ) :
    w*x ≡ 1 [ZMOD u₁*d] ∧ w*x ≡ 1 [ZMOD u₂*d] ∧
    (a*h₁*x)*u₂ - (a*h₂*x)*u₁ = a*(h₁*u₂-h₂*u₁)*x := by
  exact ⟨hx.of_dvd ⟨u₂, by ring⟩, hx.of_dvd ⟨u₁, by ring⟩, by ring⟩

/-- The common factor of the two denominator labels divides the difference. -/
theorem difference_divisible {u₁ u₂ g : ℤ} (h₁ h₂ : ℤ)
    (hg₁ : g ∣ u₁) (hg₂ : g ∣ u₂) : g ∣ h₁*u₂-h₂*u₁ :=
  dvd_sub (dvd_mul_of_dvd_right hg₂ _) (dvd_mul_of_dvd_right hg₁ _)

theorem difference_step {v₁ v₂ h₁ h₂ j₁ j₂ : ℤ}
    (hc : IsCoprime v₁ v₂)
    (hy : h₁*v₂-h₂*v₁ = j₁*v₂-j₂*v₁) :
    v₁ ∣ h₁-j₁ ∧ v₂ ∣ h₂-j₂ := by
  obtain ⟨r,s,hrs⟩ := hc
  refine ⟨⟨r*(h₁-j₁)+s*(h₂-j₂), ?_⟩, ⟨r*(h₁-j₁)+s*(h₂-j₂), ?_⟩⟩
  · linear_combination s * hy - (h₁-j₁) * hrs
  · linear_combination -r * hy - (h₂-j₂) * hrs

/-- Rate in 001, with p encoding the relative size of a fixed spectral
    index and y the exponent of the exceptional weight. -/
theorem weighted_index {p y : ℚ} (hy : 0 ≤ y) :
    max 0 p + (2*(7/64)) * max 0 (y-max 0 (-2*p)) ≤ max 0 (p + y/2) := by
  rcases le_total p 0 with hp | hp
  · rw [max_eq_left hp, max_eq_right (by linarith : 0 ≤ -2*p)]
    rcases le_total (y- -2*p) 0 with h|h
    · rw [max_eq_left h]
      linarith [le_max_left 0 (p+y/2)]
    · rw [max_eq_right h]
      linarith [le_max_right 0 (p+y/2)]
  · rw [max_eq_right hp, max_eq_left (by linarith : -2*p ≤ 0), sub_zero,
        max_eq_right hy]
    linarith [le_max_right 0 (p+y/2)]

/-- The normalized squared exponent before discarding the two small scales. -/
theorem scale_identity (u d w δ r ξ : ℚ) :
    let p := δ+u+d
    let q := δ+w
    let h := r+δ+u+d+w-1
    let m := ξ+2*u+d-w
    2*h+m-2*d = -2+2*r+ξ+3*u+p+q ∧ m-u = ξ+p-q ∧
    2*h-d = -2+2*r+p+2*q+u-δ ∧ h+u+m-2*(2*u+d) = r+ξ+δ-1 := by
  dsimp
  exact ⟨by ring, by ring, by ring, by ring⟩

theorem small_frequencies {j l : ℚ} (hj : j ≤ 0) (hl : l ≤ 0) :
    (1-7/64-1/4)*(j+l) ≤ 0 := by linarith

theorem spectral_margin {β η u p q r ξ : ℚ}
    (hb : 9/16 ≤ β) (he : 4*η ≤ 23/40-β) (hx : 0 ≤ ξ) (hr : r ≤ η+ξ)
    (hu : u ≤ 1/4) (hp : p ≤ 9/16) (hq : q ≤ β) :
    -2+3*r+2*ξ+7/64+3*u+p+q+max 0 (1/4-u)+max 0 (ξ+p-q)
    ≤ 2*r-4*η+4*ξ := by
  rw [max_eq_right (by linarith : 0 ≤ 1/4-u)]
  rcases le_total 0 (ξ+p-q) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem ramanujan_margin {β η u p q δ r ξ : ℚ}
    (hb : β ≤ 23/40) (he : η ≤ 1/320) (hu : u ≤ 1/4) (hp : p ≤ 9/16)
    (hq : q ≤ β) (hd : 0 ≤ δ) (hx : ξ ≤ η/10) (hr : r ≤ η+ξ) :
    -2+p+2*q+u-δ ≤ -(3/80) ∧ -2+2*r+p+2*q+u-δ < r-2*η := by
  constructor <;> linarith

theorem grouping_margin {β η : ℚ} (he : 4*η ≤ 23/40-β) (he' : 0 ≤ η) :
    15/100+1/16 ≤ (1:ℚ)/4 ∧
    1/2-75/1000+β-1+η ≤ -3*η ∧
    9/16+β-1-15/100 ≤ -3*η := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem free_margin {β η r ξ : ℚ} (hb : 9/16 ≤ β) (he : 4*η ≤ 23/40-β)
    (he' : 0 < η) (hx : ξ ≤ η/10) (hr : r ≤ η+ξ) :
    r+75/1000+1/16+3*β/2-1 < -η ∧ r+9/16+β/2-1 < -η := by
  constructor <;> linarith

theorem root_and_sample {lam Δ : ℚ} (hl : 2*lam < Δ) (hd : Δ < 1/320) :
    (-2+7/64+3/4+2*(9/16) : ℚ) = -(1/64) ∧
    (23/40-9/16)/4 = (1:ℚ)/320 ∧
    lam < 1/640 ∧ 2*(9/10 : ℚ)+Δ < 2 := by
  refine ⟨by norm_num, by norm_num, ?_, ?_⟩ <;> linarith

#print axioms short_test
#print axioms common_short
#print axioms reduced_gcd
#print axioms cancel_centre
#print axioms retained_centre
#print axioms shift_residue
#print axioms phase_merge
#print axioms difference_divisible
#print axioms difference_step
#print axioms weighted_index
#print axioms scale_identity
#print axioms small_frequencies
#print axioms spectral_margin
#print axioms ramanujan_margin
#print axioms grouping_margin
#print axioms free_margin
#print axioms root_and_sample

/-- At the two exceptional lattice points in 010 exactly one factor
    vanishes. The divisor on the other side must divide the shift. -/
theorem extended_zero {y z k p q : ℤ} (hk : k ≠ 0) (hz : z = y+k)
    (hp : p ∣ y) (hq : q ∣ z) :
    (y = 0 → z ≠ 0 ∧ q ∣ k) ∧ (z = 0 → y ≠ 0 ∧ p ∣ k) := by
  constructor
  · intro hy
    rw [hy, zero_add] at hz
    exact ⟨hz.symm ▸ hk, hz ▸ hq⟩
  · intro hzero
    have hy : y = -k := by omega
    rw [hy] at hp ⊢
    exact ⟨neg_ne_zero.mpr hk, (dvd_neg.mp hp)⟩

theorem reflected_gate {A n l : ℤ} :
    (l < n ∧ n < A-l) ↔ (l < A-n ∧ A-n < A-l) := by omega

/-- The small-factor and zero-frequency budgets before the spectral step. -/
theorem smooth_zero_margins {p q u g c : ℚ}
    (hp : p ≤ 9/16) (hq : q ≤ 9/16) (hu : u ≤ 1/4) (hg : g ≤ 1/256)
    (hc : c ≤ 75/1000) :
    c+1/16+3*q/2-1 ≤ -(3/160) ∧ p+q/2-1 ≤ -(5/32) ∧
    1/2-75/1000+q-1+g ≤ -(11/1280) ∧ p+q-1-15/100 ≤ -(1/40) ∧
    -2+p+2*q+u ≤ -(1/16) ∧ -(11/1280 : ℚ) < -2/256 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem smooth_spectral_margin {p q u r ξ : ℚ} (hp : p ≤ 9/16)
    (hq : q ≤ 9/16) (hu : u ≤ 1/4) (hx : 0 ≤ ξ) (hr : r ≤ ξ) :
    -2+3*r+2*ξ+7/64+3*u+p+q+max 0 (1/4-u)+max 0 (ξ+p-q)
    ≤ -(1/64)+6*ξ := by
  rw [max_eq_right (by linarith : 0 ≤ 1/4-u)]
  rcases le_total 0 (ξ+p-q) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem smooth_roots {lam ε m : ℚ} (he : 0 < ε)
    (hl : lam ≤ 1/512-ε) (hm : m ≤ 1/2) :
    -(1/64 : ℚ)/4 = -(1/256) ∧ 2*lam-1/256+ε ≤ -ε ∧
    2*lam < 1/2 ∧ m+2*(1/16) < 1 := by
  refine ⟨by norm_num, ?_, ?_, ?_⟩ <;> linarith

#print axioms extended_zero
#print axioms reflected_gate
#print axioms smooth_zero_margins
#print axioms smooth_spectral_margin
#print axioms smooth_roots

end GoldbachCollab.ShiftArithmetic
