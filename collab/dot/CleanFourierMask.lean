import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.ZMod.Units

import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Ring

open Finset
open scoped ComplexConjugate
namespace GoldbachCollab.CleanFourierMask
variable {c : ℕ} [NeZero c]

private lemma phase_conj (t : ZMod c) :
    conj (ZMod.stdAddChar t) = ZMod.stdAddChar (-t) := by
  have hc : 0 < ringChar (ZMod c) := by rw [ZMod.ringChar_zmod_n]; exact NeZero.pos c
  rw [AddChar.starComp_apply hc t, AddChar.inv_apply]

private lemma char_norm (t : ZMod c) : ‖ZMod.stdAddChar t‖ = 1 := by
  rw [ZMod.stdAddChar_apply, Circle.norm_coe]

noncomputable def eval (A : ZMod c) (f : ZMod c → ℂ) (x : ZMod c) : ℂ :=
  ∑ v, f v * ZMod.stdAddChar (x*(A*v))

private lemma cross_phase (A v w x : ZMod c) :
    ZMod.stdAddChar (x*(A*v)) * conj (ZMod.stdAddChar (x*(A*w))) =
      ZMod.stdAddChar (x*(A*(v-w))) := by
  rw [phase_conj, ← AddChar.map_add_eq_mul]
  congr 1
  ring

/-- Finite unnormalized Parseval works at composite c as well.  Multiplying
the sample by A preserves it exactly when A is a unit. -/
theorem parseval (A : ZMod c) (hA : IsUnit A) (f : ZMod c → ℂ) :
    (∑ x, ‖eval A f x‖^2) = (c:ℝ) * ∑ v, ‖f v‖^2 := by
  apply Complex.ofReal_inj.mp
  simp only [Complex.ofReal_sum, Complex.ofReal_mul, Complex.ofReal_natCast,
    ← Complex.normSq_eq_norm_sq, ← Complex.mul_conj]
  unfold eval
  simp only [map_sum, map_mul, sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro v _
  rw [sum_comm]
  have e (v w : ZMod c) :
      (∑ x, f v * ZMod.stdAddChar (x*(A*v)) *
          (conj (f w) * conj (ZMod.stdAddChar (x*(A*w))))) =
        if v = w then (c:ℂ) * (f v * conj (f v)) else 0 := by
      calc
        _ = f v * conj (f w) * ∑ x, ZMod.stdAddChar (x*(A*(v-w))) := by
          rw [mul_sum]
          apply sum_congr rfl
          intro x _
          rw [← cross_phase]
          ring
        _ = _ := by
          rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar c), ZMod.card]
          by_cases h : v = w
          · subst w
            simp
            ring
          · have hn : A*(v-w) ≠ 0 := by
              intro h0
              have h1 : A*(v-w)=A*0 := by simpa only [mul_zero] using h0
              exact h (sub_eq_zero.mp (hA.mul_left_cancel h1))
            simp [h, hn]
  simp_rw [e]
  simp

/-- All coefficients of each pair of frequencies are retained. β and γ can
be the extensions by zero of different sparse coefficient tables. -/
noncomputable def joint (A : ZMod c) (β γ : ZMod c → ℂ) (eta delta : ZMod c) : ℂ :=
  eval A (fun v => β v * conj (γ (v-eta))) delta

/-- Complete two-frequency shear, including the residual phase that depends
on the second sample y itself. This is not equal to a single-frequency row. -/
theorem two_frequency (A x y : ZMod c) (β γ : ZMod c → ℂ) :
    eval A β x * conj (eval A γ y) =
      ∑ eta, ZMod.stdAddChar (y*(A*eta)) * joint A β γ eta (x-y) := by
  let term := fun v w : ZMod c => β v * ZMod.stdAddChar (x*(A*v)) *
    (conj (γ w) * ZMod.stdAddChar (-(y*(A*w))))
  calc
    _ = ∑ v, ∑ w, term v w := by
      unfold eval term
      simp only [map_sum, map_mul, sum_mul, mul_sum, phase_conj]
      rw [sum_comm]
    _ = ∑ v, ∑ eta, term v (v-eta) := by
      apply sum_congr rfl
      intro v _
      exact ((Equiv.subLeft v).sum_comp (term v)).symm
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro eta _
      rw [joint, eval, mul_sum]
      apply sum_congr rfl
      intro v _
      dsimp [term]
      have hphase : x*(A*v) + -(y*(A*(v-eta))) = y*(A*eta)+(x-y)*(A*v) := by ring
      calc
        _ = (β v * conj (γ (v-eta))) *
            (ZMod.stdAddChar (x*(A*v)) * ZMod.stdAddChar (-(y*(A*(v-eta))))) := by ring
        _ = (β v * conj (γ (v-eta))) *
            (ZMod.stdAddChar (y*(A*eta)) * ZMod.stdAddChar ((x-y)*(A*v))) := by
          rw [← AddChar.map_add_eq_mul, ← AddChar.map_add_eq_mul, hphase]
        _ = _ := by ring

theorem joint_parseval (A : ZMod c) (hA : IsUnit A) (β γ : ZMod c → ℂ) :
    (∑ eta, ∑ delta, ‖joint A β γ eta delta‖^2) =
      (c:ℝ) * (∑ v, ‖β v‖^2) * (∑ w, ‖γ w‖^2) := by
  simp only [joint, parseval A hA, Complex.norm_mul, Complex.norm_conj, mul_pow]
  rw [← mul_sum, sum_comm]
  simp_rw [← mul_sum]
  have h (v : ZMod c) : (∑ eta, ‖γ (v-eta)‖^2) = ∑ w, ‖γ w‖^2 :=
    (Equiv.subLeft v).sum_comp (fun w : ZMod c => ‖γ w‖^2)
  simp_rw [h, ← sum_mul]
  ring


/-- This may use a different shape and sign for the mask at each sample. -/
noncomputable def masked (A : ZMod c) (β γ M : ZMod c → ℂ)
    (y delta : ZMod c) : ℂ :=
  ∑ eta, M eta * ZMod.stdAddChar (y*(A*eta)) * joint A β γ eta delta

theorem masked_pointwise (A y delta : ZMod c) (β γ M : ZMod c → ℂ) :
    ‖masked A β γ M y delta‖^2 ≤
      (∑ eta, ‖M eta‖^2) * ∑ eta, ‖joint A β γ eta delta‖^2 := by
  have h := norm_sum_le univ
    (fun eta => M eta * ZMod.stdAddChar (y*(A*eta)) * joint A β γ eta delta)
  simp only [Complex.norm_mul, char_norm, mul_one] at h
  exact (pow_le_pow_left₀ (norm_nonneg _) h 2).trans
    (sum_mul_sq_le_sq_mul_sq univ _ _)

/-- Exact finite estimate behind the sparse two-frequency strip.
The total mask energy appears, not a support common to every pair.
Injectivity is only required for the difference coordinate. -/
theorem masked_L1_sq {I : Type*} (P : Finset I) (delta y : I → ZMod c)
    (inj : Set.InjOn delta (↑P : Set I)) (A : ZMod c) (hA : IsUnit A)
    (β γ : ZMod c → ℂ) (M : I → ZMod c → ℂ) :
    (∑ p ∈ P, ‖masked A β γ (M p) (y p) (delta p)‖)^2 ≤
      (∑ p ∈ P, ∑ eta, ‖M p eta‖^2) *
        ((c:ℝ) * (∑ v, ‖β v‖^2) * ∑ w, ‖γ w‖^2) := by
  let f := fun p => ∑ eta, ‖M p eta‖^2
  let W := fun d : ZMod c => ∑ eta, ‖joint A β γ eta d‖^2
  have f0 (p : I) : 0 ≤ f p := sum_nonneg fun _ _ => sq_nonneg _
  have W0 (d : ZMod c) : 0 ≤ W d := sum_nonneg fun _ _ => sq_nonneg _
  have h := sum_sq_le_sum_mul_sum_of_sq_le_mul P
    (fun p _ => f0 p) (fun p _ => W0 (delta p))
    (r := fun p => ‖masked A β γ (M p) (y p) (delta p)‖)
    (fun p _ => masked_pointwise A (y p) (delta p) β γ (M p))
  apply h.trans
  apply mul_le_mul_of_nonneg_left _ (sum_nonneg fun p _ => f0 p)
  rw [← sum_image (f := W) inj, ← joint_parseval A hA]
  calc
    _ ≤ ∑ d, W d :=
      sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun d _ _ => W0 d)
    _ = _ := sum_comm


/-- Restrict *before* Parseval to keep the exact ℓ² mass of an allowed
common eta set. This is not valid for a different chosen set per sample
unless one enlarges all of them to one common finite set. -/
theorem joint_parseval_on (S : Finset (ZMod c)) (A : ZMod c) (hA : IsUnit A)
    (β γ : ZMod c → ℂ) :
    (∑ eta ∈ S, ∑ d, ‖joint A β γ eta d‖^2) =
      (c:ℝ) * ∑ eta ∈ S, ∑ v, ‖β v‖^2 * ‖γ (v-eta)‖^2 := by
  simp only [joint, parseval A hA, Complex.norm_mul, Complex.norm_conj, mul_pow, mul_sum]

noncomputable def maskedOn (S : Finset (ZMod c)) (A : ZMod c) (β γ M : ZMod c → ℂ)
    (y delta : ZMod c) : ℂ :=
  ∑ eta ∈ S, M eta * ZMod.stdAddChar (y*(A*eta)) * joint A β γ eta delta

theorem maskedOn_pointwise (S : Finset (ZMod c)) (A y delta : ZMod c) (β γ M : ZMod c → ℂ) :
    ‖maskedOn S A β γ M y delta‖^2 ≤
      (∑ eta ∈ S, ‖M eta‖^2) * ∑ eta ∈ S, ‖joint A β γ eta delta‖^2 := by
  have h := norm_sum_le S
    (fun eta => M eta * ZMod.stdAddChar (y*(A*eta)) * joint A β γ eta delta)
  simp only [Complex.norm_mul, char_norm, mul_one] at h
  exact (pow_le_pow_left₀ (norm_nonneg _) h 2).trans
    (sum_mul_sq_le_sq_mul_sq S _ _)

theorem maskedOn_L1_sq {I : Type*} (P : Finset I) (delta y : I → ZMod c)
    (inj : Set.InjOn delta (↑P : Set I)) (S : Finset (ZMod c)) (A : ZMod c)
    (hA : IsUnit A) (β γ : ZMod c → ℂ) (M : I → ZMod c → ℂ) :
    (∑ p ∈ P, ‖maskedOn S A β γ (M p) (y p) (delta p)‖)^2 ≤
      (∑ p ∈ P, ∑ eta ∈ S, ‖M p eta‖^2) *
      ((c:ℝ) * ∑ eta ∈ S, ∑ v, ‖β v‖^2 * ‖γ (v-eta)‖^2) := by
  let f := fun p => ∑ eta ∈ S, ‖M p eta‖^2
  let W := fun d : ZMod c => ∑ eta ∈ S, ‖joint A β γ eta d‖^2
  have f0 (p : I) : 0 ≤ f p := sum_nonneg fun _ _ => sq_nonneg _
  have W0 (d : ZMod c) : 0 ≤ W d := sum_nonneg fun _ _ => sq_nonneg _
  have h := sum_sq_le_sum_mul_sum_of_sq_le_mul P
    (fun p _ => f0 p) (fun p _ => W0 (delta p))
    (r := fun p => ‖maskedOn S A β γ (M p) (y p) (delta p)‖)
    (fun p _ => maskedOn_pointwise S A (y p) (delta p) β γ (M p))
  apply h.trans
  apply mul_le_mul_of_nonneg_left _ (sum_nonneg fun p _ => f0 p)
  rw [← sum_image (f := W) inj, ← joint_parseval_on S A hA]
  calc
    _ ≤ ∑ d, W d :=
      sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun d _ _ => W0 d)
    _ = _ := sum_comm

/-- Given a common set of classes under an additive projection, the
joint spectral mass is controlled by the maximum mass in a projection
fibre. It is the same set of classes for all spatial sample pairs. -/
theorem projection_energy {G : Type*} [DecidableEq G] [AddCommGroup G]
    (pi : ZMod c →+ G) (J : Finset G) (S : Finset (ZMod c))
    (hS : ∀ eta ∈ S, pi eta ∈ J) (β γ : ZMod c → ℂ)
    (K : ℝ) (bound : ∀ z : G, ∑ w ∈ univ with pi w = z, ‖γ w‖^2 ≤ K) :
    (∑ eta ∈ S, ∑ v, ‖β v‖^2 * ‖γ (v-eta)‖^2) ≤
      (∑ v, ‖β v‖^2) * (J.card:ℝ) * K := by
  rw [sum_comm, mul_assoc, sum_mul]
  apply sum_le_sum
  intro v _
  rw [← mul_sum]
  apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
  calc
    _ = ∑ j ∈ J, ∑ eta ∈ S with pi eta = j, ‖γ (v-eta)‖^2 :=
      (sum_fiberwise_of_maps_to hS _).symm
    _ ≤ ∑ _ ∈ J, K := by
      apply sum_le_sum
      intro j _
      let Q := S.filter fun eta => pi eta = j
      have hinj : Function.Injective (fun eta : ZMod c => v-eta) := (Equiv.subLeft v).injective
      change (∑ eta ∈ Q, ‖γ (v-eta)‖^2) ≤ K
      rw [← sum_image (f := fun w => ‖γ w‖^2) hinj.injOn]
      apply (sum_le_sum_of_subset_of_nonneg ?_ (by intros; exact sq_nonneg _)).trans
        (bound (pi v-j))
      intro w hw
      obtain ⟨eta,heta,rfl⟩ := mem_image.mp hw
      exact mem_filter.mpr ⟨mem_univ _, by rw [map_sub, (mem_filter.mp heta).2]⟩
    _ = _ := by simp only [sum_const, nsmul_eq_mul]

omit [NeZero c] in
private theorem eq_of_small_cast {a b : ℤ} (h : (a : ZMod c) = b)
    (hs : (a-b).natAbs < c) : a = b := by
  have hd : (c:ℤ) ∣ a-b := by
    apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
    simp [Int.cast_sub, h]
  by_contra hne
  exact (not_le_of_gt hs) (Nat.le_of_dvd
    (Int.natAbs_pos.mpr (sub_ne_zero.mpr hne)) (Int.natCast_dvd.mp hd))

omit [NeZero c] in
/-- A first-box frequency determines the signed integer frequency and
the prime denominator. The small-cross-product hypothesis is the exact
place where the asymptotic H*S<c is used. -/
theorem unique_prime_frequency {a b : ℤ} {s t : ℕ} (hs : s.Prime) (ht : t.Prime)
    (as0 : a ≠ 0) (has : a.natAbs < s)
    (hsu : IsUnit (s:ZMod c)) (htu : IsUnit (t:ZMod c))
    (size : (a*t-b*s).natAbs < c)
    (h : (a:ZMod c)*(s:ZMod c)⁻¹ = (b:ZMod c)*(t:ZMod c)⁻¹) :
    s = t ∧ a = b := by
  have hs' := ZMod.mul_inv_of_unit _ hsu
  have ht' := ZMod.mul_inv_of_unit _ htu
  have he := congrArg (fun x : ZMod c => x*((s:ZMod c)*(t:ZMod c))) h
  have hcast : ((a*(t:ℤ) : ℤ):ZMod c) = ((b*(s:ℤ) : ℤ):ZMod c) := by
    simp only [Int.cast_mul, Int.cast_natCast]
    calc
      _ = ((a:ZMod c)*(s:ZMod c)⁻¹)*((s:ZMod c)*(t:ZMod c)) := by
        linear_combination -(a:ZMod c)*(t:ZMod c)*hs'
      _ = _ := he
      _ = _ := by linear_combination (b:ZMod c)*(s:ZMod c)*ht'
  have hZ := eq_of_small_cast hcast size
  have hf : Fact s.Prime := ⟨hs⟩
  have hz := congrArg (Int.castRingHom (ZMod s)) hZ
  simp only [map_mul, map_natCast, ZMod.natCast_self, mul_zero] at hz
  have ha : (a:ZMod s) ≠ 0 := by
    intro h0
    have hdiv := Int.natCast_dvd.mp ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h0)
    exact (not_le_of_gt has) (Nat.le_of_dvd (Int.natAbs_pos.mpr as0) hdiv)
  have ht0 : (t:ZMod s) = 0 := (mul_eq_zero.mp hz).resolve_left ha
  have hst := (ZMod.natCast_eq_zero_iff _ _).mp ht0
  have eq := ((Nat.dvd_prime ht).mp hst).resolve_left hs.ne_one
  subst t
  exact ⟨rfl, mul_right_cancel₀ (Int.natCast_ne_zero.mpr hs.ne_zero) hZ⟩


/-- A common projected support, with row-dependent weights. The exact
restricted Parseval mass and the actual mask energy are both retained. -/
theorem projected_mask_L1_sq {I G : Type*} [DecidableEq G] [AddCommGroup G]
    (P : Finset I) (delta y : I → ZMod c)
    (inj : Set.InjOn delta (↑P : Set I))
    (pi : ZMod c →+ G) (J : Finset G) (S : Finset (ZMod c))
    (hS : ∀ eta ∈ S, pi eta ∈ J)
    (A : ZMod c) (hA : IsUnit A) (β γ : ZMod c → ℂ) (M : I → ZMod c → ℂ)
    (K : ℝ) (bound : ∀ z : G, ∑ w ∈ univ with pi w = z, ‖γ w‖^2 ≤ K) :
    (∑ p ∈ P, ‖maskedOn S A β γ (M p) (y p) (delta p)‖)^2 ≤
      (∑ p ∈ P, ∑ eta ∈ S, ‖M p eta‖^2) *
      ((c:ℝ) * ((∑ v, ‖β v‖^2) * (J.card:ℝ) * K)) := by
  apply (maskedOn_L1_sq P delta y inj S A hA β γ M).trans
  gcongr
  exact projection_energy pi J S hS β γ K bound

#print axioms parseval
#print axioms two_frequency
#print axioms joint_parseval
#print axioms masked_pointwise
#print axioms masked_L1_sq
#print axioms joint_parseval_on
#print axioms maskedOn_pointwise
#print axioms maskedOn_L1_sq
#print axioms projection_energy
#print axioms unique_prime_frequency
#print axioms projected_mask_L1_sq

end GoldbachCollab.CleanFourierMask
