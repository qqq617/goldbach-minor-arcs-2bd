import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Note 319. The admissible range in the lower six-prime case. -/
noncomputable section
open Finset ArithmeticFunction
namespace GoldbachCollab.MajorBridge

def sixAllowance (w q : ℝ) : ℝ :=
  min ((1+w-2*q)/3) (min (1-q-3*w/2) (4/5*(3/4-q-w/2))) - 0.0001

theorem six_allowance_lower {w q : ℝ}
    (hq : q ≤ 0.5625) (hw : q/2 - 0.0626 ≤ w) (hw' : w ≤ 0.27118) :
    0.03063 ≤ sixAllowance w q := by
  unfold sixAllowance
  rw [le_sub_iff_add_le, le_min_iff, le_min_iff]
  exact ⟨by linarith, by linarith, by linarith⟩

theorem six_allowance_bounds {f w q : ℝ} (hf : f ≤ sixAllowance w q) :
    3*f+2*q-1-w ≤ -0.0003 ∧ q+f+3*w/2-1 ≤ -0.0001 ∧
    q+f+3*w/2-1+(1/4+f/4-w) ≤ -0.000125 := by
  unfold sixAllowance at hf
  rw [le_sub_iff_add_le, le_min_iff, le_min_iff] at hf
  obtain ⟨h₁,h₂,h₃⟩ := hf
  exact ⟨by linarith, by linarith, by linarith⟩

theorem six_frequency_ranges {f w q : ℝ}
    (h₀ : 0.5495 ≤ q) (hq : q ≤ 0.5625)
    (hw : q/2 - 0.0626 ≤ w) (hw' : w ≤ 0.27118)
    (hf : 0.0001 ≤ f) (hf' : f ≤ sixAllowance w q) :
    let h := 2*q+f-1
    0.099 ≤ h ∧ h ≤ 0.174 ∧ f ≤ 0.058 ∧
    f+h ≤ w-0.0004 ∧ 3/2*(q+f)-1 ≤ -0.07 ∧ 2*h-q ≤ -0.2 ∧
    q+f+3*w/2-1+7/64+f+h/2-w ≤ -0.0001 := by
  dsimp
  obtain ⟨h₁,h₂,h₃⟩ := six_allowance_bounds hf'
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem six_prime_spectrum {f w q : ℝ}
    (h₀ : 0.5495 ≤ q) (hw' : w ≤ 0.27118)
    (hf : 0.0001 ≤ f) (hf' : f ≤ sixAllowance w q) :
    let h := 2*q+f-1
    q+f+3*w/2-1+max 0 (1/4+f/4-w) +
      max 0 ((10*w-27*h+40*max 0 (w/4-h))/134) ≤ -0.0001 := by
  dsimp
  obtain ⟨h₁,h₂,h₃⟩ := six_allowance_bounds hf'
  rw [max_eq_left (show w/4-(2*q+f-1) ≤ 0 by linarith)]
  rcases le_total (1/4+f/4-w) 0 with hs | hs
  · rw [max_eq_left hs]
    rcases le_total ((10*w-27*(2*q+f-1)+40*0)/134) 0 with hh | hh
    · rw [max_eq_left hh]
      linarith
    · rw [max_eq_right hh]
      linarith
  · rw [max_eq_right hs]
    rcases le_total ((10*w-27*(2*q+f-1)+40*0)/134) 0 with hh | hh
    · rw [max_eq_left hh]
      linarith
    · rw [max_eq_right hh]
      linarith

theorem six_divisor_scales {w q η ν : ℝ}
    (hη : η ≤ 0.0625) (hν : ν ≤ q+0.0002)
    (hq : q ≤ 0.5625) (hw : q/2 - 0.0626 ≤ w) (hw' : w ≤ 0.27118) :
    let B := ν-q+η-sixAllowance w q
    let C := ν-q+η-0.0001
    B+0.03053 ≤ C ∧ B+0.03043 ≤ η ∧ B ≤ 0.03207 := by
  dsimp
  have ht := six_allowance_lower hq hw hw'
  exact ⟨by linarith, by linarith, by linarith⟩
theorem six_upper_pair {w q η ν : ℝ}
    (hq : q ≤ 0.5625) (hp : q-η ≤ 0.5) (hw : q/2-0.0626 ≤ w)
    (hν : w + 0.2672 ≤ ν)
    (hb : 0 < ν-q+η-sixAllowance w q) (hc : ν-q+η-0.0001 < 0.03125) :
    0.562 < q ∧ w < 0.21935 := by
  have hv : sixAllowance w q < 0.03135 := by linarith
  unfold sixAllowance at hv
  rw [sub_lt_iff_lt_add, min_lt_iff, min_lt_iff] at hv
  rcases hv with hv | hv | hv
  · exact ⟨by linarith, by linarith⟩
  · linarith
  · linarith

theorem six_lower_pair {w q η ν : ℝ}
    (hQ : q ≤ 0.5625) (he : η ≤ 0.0625) (hν : 5*ν ≤ 2+3*w)
    (hr : 2*0.99999+3*w ≤ 5*(q+0.0002))
    (hb : 0.0305 < ν-q+η-sixAllowance w q) :
    0.562 < q ∧ 0.2704 < w := by
  have hv : sixAllowance w q < ν-q+η-0.0305 := by linarith
  unfold sixAllowance at hv
  rw [sub_lt_iff_lt_add, min_lt_iff, min_lt_iff] at hv
  rcases hv with hv | hv | hv
  · linarith
  · exact ⟨by linarith, by linarith⟩
  · linarith

theorem six_no_mixed_pair {a b B C : ℝ} (ha : 0.0305 < a) (hab : a+b ≤ 0.0625)
    (hs : B+0.03053 ≤ C) (hl : a < B) (hr : C < b) : False := by
  linarith

theorem six_small_cofactor {ι : Type*} (s : Finset ι) (x : ι → ℝ) {B C : ℝ}
    (hb : 0 < B) (hc : B+0.03053 ≤ C)
    (hx : ∀ i ∈ s, x i ≤ 0.0305)
    (he : ∀ t ⊆ s, (∑ i ∈ t, x i) < B ∨ C < ∑ i ∈ t, x i) :
    ∑ i ∈ s, x i < B := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using hb
  | @insert i s hi ih =>
    have hs : s ⊆ insert i s := subset_insert _ _
    have ht := ih (fun a ha => hx a (hs ha)) (fun t h => he t (h.trans hs))
    rcases he _ (Subset.refl (insert i s)) with h | h
    · exact h
    rw [sum_insert hi] at h
    linarith [hx i (mem_insert_self i s)]

theorem six_large_cardinality {ι : Type*} (s : Finset ι) (x : ι → ℝ)
    (hx : ∀ i ∈ s, 0.0305 < x i) (he : ∑ i ∈ s, x i ≤ 0.0625) :
    s.card ≤ 2 := by
  have h : ∑ _i ∈ s, (0.0305:ℝ) ≤ ∑ i ∈ s, x i :=
    Finset.sum_le_sum fun i hi => (hx i hi).le
  rw [sum_const, nsmul_eq_mul] at h
  by_contra! ht
  have hv : (3:ℝ) ≤ s.card := by exact_mod_cast (show 3 ≤ s.card from ht)
  linarith

def sixMu2 : ArithmeticFunction ℤ := moebius * moebius

def sixPrefix (n B : ℕ) : ℤ :=
  ∑ d ∈ n.divisors with d < B, sixMu2 d

theorem six_mu2_sum (n : ℕ) : ∑ d ∈ n.divisors, sixMu2 d = moebius n := by
  rw [← coe_mul_zeta_apply, sixMu2, mul_assoc, moebius_mul_coe_zeta, mul_one]

theorem six_mu2_mult : sixMu2.IsMultiplicative :=
  isMultiplicative_moebius.mul isMultiplicative_moebius

theorem six_mu2_prime {p : ℕ} (hp : p.Prime) : sixMu2 p = -2 := by
  have h := six_mu2_sum p
  rw [hp.divisors, sum_insert (by simpa using hp.ne_one.symm), sum_singleton,
    six_mu2_mult.map_one, moebius_apply_prime hp] at h
  linarith

theorem six_mu2_square {p : ℕ} (hp : p.Prime) : sixMu2 (p*p) = 1 := by
  have h := six_mu2_sum (p^2)
  rw [Nat.divisors_prime_pow hp, sum_map, moebius_apply_prime_pow hp (by norm_num)] at h
  simp only [sum_range_succ, sum_range_zero, zero_add, Function.Embedding.coeFn_mk,
    pow_zero, pow_one, six_mu2_mult.map_one, six_mu2_prime hp] at h
  norm_num at h
  rw [← sq]
  linarith

theorem six_mu_prime_pair {p r : ℕ} (hp : p.Prime) (hr : r.Prime) :
    moebius (p*r) = (if p = r then 0 else 1) ∧
    sixMu2 (p*r) = (if p = r then 1 else 4) := by
  by_cases h : p = r
  · subst r
    refine ⟨?_, by simpa using six_mu2_square hp⟩
    rw [← sq, moebius_apply_prime_pow hp (by norm_num)]
    norm_num
  · have hh := (Nat.coprime_primes hp hr).mpr h
    rw [isMultiplicative_moebius.map_mul_of_coprime hh, six_mu2_mult.map_mul_of_coprime hh,
      moebius_apply_prime hp, moebius_apply_prime hr, six_mu2_prime hp, six_mu2_prime hr]
    norm_num [h]

theorem six_prefix_small {a g B : ℕ} (ha : 0 < a) (hg : 0 < g) (hh : g < B)
    (hc : ∀ d : ℕ, d < B → d ∣ a*g → d.Coprime a) :
    sixPrefix (a*g) B = moebius g := by
  have h : ((a*g).divisors.filter fun d => d < B) = g.divisors := by
    ext d
    rw [Finset.mem_filter, Nat.mem_divisors, Nat.mem_divisors]
    constructor
    · rintro ⟨⟨hd,_⟩, hB⟩
      exact ⟨(hc d hB hd).dvd_of_dvd_mul_left hd, hg.ne'⟩
    · rintro ⟨hd,_⟩
      exact ⟨⟨dvd_mul_of_dvd_right hd a, (mul_pos ha hg).ne'⟩,
        (Nat.le_of_dvd hg hd).trans_lt hh⟩
  unfold sixPrefix
  rw [h, six_mu2_sum]

theorem six_prefix_tail {a g B : ℕ} (ha : 0 < a) (hg : 0 < g) (hc : a.Coprime g)
    (hb : B ≤ a) (hd : ∀ d : ℕ, B ≤ d → d ∣ a*g → a ∣ d) :
    sixPrefix (a*g) B = moebius (a*g) - sixMu2 a * moebius g := by
  have hs : (∑ d ∈ (a*g).divisors with ¬d < B, sixMu2 d) =
      ∑ j ∈ g.divisors, sixMu2 a * sixMu2 j := by
    symm
    apply sum_bij (fun j _ => a*j)
    · intro j hj
      have hj' := (Nat.mem_divisors.mp hj).1
      have hpos := Nat.pos_of_mem_divisors hj
      rw [Finset.mem_filter, Nat.mem_divisors, not_lt]
      exact ⟨⟨Nat.mul_dvd_mul_left _ hj', (mul_pos ha hg).ne'⟩,
        hb.trans (Nat.le_mul_of_pos_right a hpos)⟩
    · intro i _ j _ h
      exact Nat.eq_of_mul_eq_mul_left ha h
    · intro d h
      rw [Finset.mem_filter, Nat.mem_divisors, not_lt] at h
      obtain ⟨j,rfl⟩ := hd d h.2 h.1.1
      exact ⟨j, Nat.mem_divisors.mpr ⟨Nat.dvd_of_mul_dvd_mul_left ha h.1.1, hg.ne'⟩,rfl⟩
    · intro j hj
      exact (six_mu2_mult.map_mul_of_coprime
        (hc.of_dvd_right (Nat.mem_divisors.mp hj).1)).symm
  rw [← Finset.mul_sum, six_mu2_sum] at hs
  unfold sixPrefix
  rw [eq_sub_iff_add_eq, ← hs, Finset.sum_filter_add_sum_filter_not, six_mu2_sum]

theorem six_prefix_one {p g B : ℕ} (hp : p.Prime) (hg : 0 < g)
    (h₁ : g < B) (h₂ : B ≤ p) :
    moebius (p*g) = -sixPrefix (p*g) B := by
  have hc : ∀ d : ℕ, d < B → d ∣ p*g → d.Coprime p := by
    intro d hd hd'
    have hdpos : 0 < d := Nat.pos_of_dvd_of_pos hd' (mul_pos hp.pos hg)
    apply Nat.Coprime.symm
    exact hp.coprime_iff_not_dvd.mpr fun h => (hd.trans_le h₂).not_ge (Nat.le_of_dvd hdpos h)
  have hc' := (hc g h₁ (dvd_mul_left g p)).symm
  rw [six_prefix_small hp.pos hg h₁ hc, isMultiplicative_moebius.map_mul_of_coprime hc',
    moebius_apply_prime hp, neg_one_mul]

theorem six_prefix_pair {p r g B : ℕ} (hp : p.Prime) (hr : r.Prime)
    (hc : (p*r).Coprime g) (ε : ℤ)
    (h : (ε = 1 ∧ sixPrefix (p*r*g) B = moebius g) ∨
      (ε = -1 ∧ sixPrefix (p*r*g) B = moebius (p*r*g) - sixMu2 (p*r) * moebius g)) :
    moebius (p*r*g) = -sixPrefix (p*r*g) B +
      ε * (if p = r then 1 else 2) * moebius g := by
  obtain ⟨hm,ht⟩ := six_mu_prime_pair hp hr
  rcases h with ⟨rfl,h⟩ | ⟨rfl,h⟩
  · rw [h, isMultiplicative_moebius.map_mul_of_coprime hc, hm]
    split <;> ring
  · rw [h, isMultiplicative_moebius.map_mul_of_coprime hc, hm, ht]
    split <;> ring

def sixMu3 : ArithmeticFunction ℤ := sixMu2 * moebius

theorem six_mu3_sum (n : ℕ) :
    (∑ a ∈ n.divisors, ∑ d ∈ a.divisors, sixMu3 d) = moebius n := by
  have h (a : ℕ) : (∑ d ∈ a.divisors, sixMu3 d) = sixMu2 a := by
    rw [← coe_mul_zeta_apply, sixMu3, mul_assoc, moebius_mul_coe_zeta, mul_one]
  simp only [h, six_mu2_sum]

theorem six_prefix_no_double {η B C p u v : ℝ} (he : η ≤ 0.0625)
    (hs : B+0.03053 ≤ C) (hp : C < p) (hg : η-p < B)
    (hr : C < 0.03125 ∨ 0.0305 < B)
    (hu : 0.0305 < u) (hv : 0.0305 < v)
    (h : p+u ≤ η ∨ p+v ≤ η) : False := by
  rcases hr with hr|hr <;> rcases h with h|h <;> linarith

end GoldbachCollab.MajorBridge
end
