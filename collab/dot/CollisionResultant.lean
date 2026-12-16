import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Algebra.MvPolynomial.SchwartzZippel
import Mathlib.NumberTheory.Divisors
import Mathlib.Data.Finset.Sigma

import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

open Finset
namespace GoldbachCollab.CollisionResultant
variable {R : Type*} [CommRing R]

def s₃ (a₁ a₂ a₃ : R) := a₁+a₂+a₃
def s₂ (a₁ a₂ a₃ : R) := a₁*a₂+a₁*a₃+a₂*a₃

def E (k₁ k₂ k₃ k₄ l₁ l₂ l₃ l₄ : R) :=
  k₁*l₂*l₃*l₄ - k₂*l₁*l₃*l₄ - k₃*l₁*l₂*l₄ + k₄*l₁*l₂*l₃

def D (U k₁ k₂ k₃ k₄ l₁ l₂ l₃ l₄ g₁ g₂ g₃ g₄ : R) :=
  let d₁ := U-l₁*g₁; let d₂ := U-l₂*g₂; let d₃ := U-l₃*g₃; let d₄ := U-l₄*g₄
  k₁*g₁*d₂*d₃*d₄ - k₂*g₂*d₁*d₃*d₄ - k₃*g₃*d₁*d₂*d₄ + k₄*g₄*d₁*d₂*d₃

def polynomialCoeffs (a₁ a₂ a₃ a₄ b₁ b₂ b₃ b₄ : R) : R × R × R :=
  (a₁-a₂-a₃+a₄,
    -(a₁*s₃ b₂ b₃ b₄-a₂*s₃ b₁ b₃ b₄-a₃*s₃ b₁ b₂ b₄+a₄*s₃ b₁ b₂ b₃),
    a₁*s₂ b₂ b₃ b₄-a₂*s₂ b₁ b₃ b₄-a₃*s₂ b₁ b₂ b₄+a₄*s₂ b₁ b₂ b₃)

def Q (A B C x : R) := A*x^2+B*x+C

/-- D(U)+g₁g₂g₃g₄ E carries an explicit factor U.
Applies to independent positive dilates as well as signed ones. -/
theorem cubic_identity (U k₁ k₂ k₃ k₄ l₁ l₂ l₃ l₄ g₁ g₂ g₃ g₄ : R) :
    let abc := polynomialCoeffs (k₁*g₁) (k₂*g₂) (k₃*g₃) (k₄*g₄) (l₁*g₁) (l₂*g₂) (l₃*g₃) (l₄*g₄)
    D U k₁ k₂ k₃ k₄ l₁ l₂ l₃ l₄ g₁ g₂ g₃ g₄ +
        (g₁*g₂*g₃*g₄)*E k₁ k₂ k₃ k₄ l₁ l₂ l₃ l₄ =
      U * Q abc.1 abc.2.1 abc.2.2 U := by
  simp only [D, E, Q, polynomialCoeffs, s₃, s₂]
  ring

/-- Over a field, a genuine nonzero quadratic yields at most two roots.
This proof requires neither Polynomial nor decidable polynomial roots. -/
theorem quadratic_two_roots {K : Type*} [Field K] [DecidableEq K]
    (A B C : K) (S : Finset K) (h0 : A ≠ 0 ∨ B ≠ 0 ∨ C ≠ 0)
    (h : ∀ x ∈ S, Q A B C x = 0) : S.card ≤ 2 := by
  classical
  by_contra hn
  have h₁ : 0 < S.card := by omega
  obtain ⟨x,hx⟩ := card_pos.mp h₁
  have h₂ : 0 < (S.erase x).card := by rw [card_erase_of_mem hx]; omega
  obtain ⟨y,hy⟩ := card_pos.mp h₂
  have h₃ : 0 < ((S.erase x).erase y).card := by
    rw [card_erase_of_mem hy, card_erase_of_mem hx]; omega
  obtain ⟨z,hz⟩ := card_pos.mp h₃
  have nz₁ := (mem_erase.mp hy).1
  have nz₂ := (mem_erase.mp hz).1
  have nz₃ := (mem_erase.mp (mem_erase.mp hz).2).1
  have hhx := h x hx
  have hhy := h y (mem_of_mem_erase hy)
  have hhz := h z (mem_of_mem_erase (mem_of_mem_erase hz))
  have hxy : (y-x)*(A*(y+x)+B) = 0 := by
    unfold Q at hhx hhy
    linear_combination hhy-hhx
  have hxz : (z-x)*(A*(z+x)+B) = 0 := by
    unfold Q at hhx hhz
    linear_combination hhz-hhx
  have hz1 := (mul_eq_zero.mp hxy).resolve_left (sub_ne_zero.mpr nz₁)
  have hz2 := (mul_eq_zero.mp hxz).resolve_left (sub_ne_zero.mpr nz₃)
  have hlin : A*(z-y)=0 := by linear_combination hz2-hz1
  have ha := (mul_eq_zero.mp hlin).resolve_right (sub_ne_zero.mpr nz₂)
  have hb : B = 0 := by simpa [ha] using hz1
  have hc : C = 0 := by simpa [Q,ha,hb] using hhx
  tauto

/-- The fixed resultant-sized integer for two reduced quadratics. -/
def res (A B C A' B' C' : R) :=
  (A*C'-C*A')^2 - (A*B'-B*A')*(B*C'-C*B')

/-- A common root forces this resultant to vanish. Only this necessary
direction is used; leading coefficients may vanish in the target ring. -/
theorem resultant_zero {A B C A' B' C' x : R} (h : Q A B C x = 0)
    (h' : Q A' B' C' x = 0) : res A B C A' B' C' = 0 := by
  unfold Q at h h'
  have h1 : A*C'-C*A'=-(A*B'-B*A')*x := by linear_combination A*h'-A'*h
  have h2 : B*C'-C*B'=(A*B'-B*A')*x^2 := by linear_combination B*h'-B'*h
  rw [res, h1,h2]
  ring

theorem resultant_divisor {r : ℕ} (A B C A' B' C' : ℤ) (x : ZMod r)
    (h : Q (A:ZMod r) B C x = 0) (h' : Q (A':ZMod r) B' C' x = 0) :
    r ∣ (res A B C A' B' C').natAbs := by
  have hr := resultant_zero h h'
  apply Int.natCast_dvd.mp
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
  simpa only [res, Int.cast_sub, Int.cast_mul, Int.cast_pow] using hr


/-- An E=0 congruence can be divided by U in the r-field when r∤U. -/
theorem reduce_mod {K : Type*} [Field K]
    {U k₁ k₂ k₃ k₄ l₁ l₂ l₃ l₄ g₁ g₂ g₃ g₄ : K}
    (hu : U ≠ 0) (hD : D U k₁ k₂ k₃ k₄ l₁ l₂ l₃ l₄ g₁ g₂ g₃ g₄ = 0)
    (hE : E k₁ k₂ k₃ k₄ l₁ l₂ l₃ l₄ = 0) :
    let abc := polynomialCoeffs (k₁*g₁) (k₂*g₂) (k₃*g₃) (k₄*g₄) (l₁*g₁) (l₂*g₂) (l₃*g₃) (l₄*g₄)
    Q abc.1 abc.2.1 abc.2.2 U = 0 := by
  have h := cubic_identity U k₁ k₂ k₃ k₄ l₁ l₂ l₃ l₄ g₁ g₂ g₃ g₄
  dsimp only at h ⊢
  rw [hD,hE,mul_zero,add_zero] at h
  exact (mul_eq_zero.mp h.symm).resolve_left hu

private def nonzeroCoeffs (r : ℕ) (A B C : ℤ) :=
  (A : ZMod r) ≠ 0 ∨ (B : ZMod r) ≠ 0 ∨ (C : ZMod r) ≠ 0

/-- Simultaneous E=0 collision slice. Once the input labels are fixed,
a nonzero resultant offers only its divisor-prime possibilities for r.
For each such r, there are at most two u<r with a common root, provided
the two reduced polynomials are not both identically zero modulo r. -/
theorem common_roots_fibre (W : Finset (ℕ × ℕ)) (A B C A' B' C' : ℤ)
    (hn : (res A B C A' B' C').natAbs ≠ 0)
    (hp : ∀ z ∈ W, z.2.Prime ∧ z.1 < z.2)
    (h₁ : ∀ z ∈ W, Q (A:ZMod z.2) B C (z.1:ZMod z.2) = 0)
    (h₂ : ∀ z ∈ W, Q (A':ZMod z.2) B' C' (z.1:ZMod z.2) = 0)
    (hnz : ∀ z ∈ W, nonzeroCoeffs z.2 A B C ∨ nonzeroCoeffs z.2 A' B' C') :
    W.card ≤ 2 * (res A B C A' B' C').natAbs.divisors.card := by
  let Div := (res A B C A' B' C').natAbs.divisors
  let S := fun r : ℕ => ((W.filter fun p => p.2=r).image Prod.fst)
  have into : W.card ≤ (Div.sigma S).card := by
    apply card_le_card_of_injOn (fun z : ℕ × ℕ => (⟨z.2,z.1⟩ : Σ _ : ℕ, ℕ))
    · intro z hz
      have hm := resultant_divisor A B C A' B' C' (z.1:ZMod z.2) (h₁ z hz) (h₂ z hz)
      exact mem_sigma.mpr ⟨Nat.mem_divisors.mpr ⟨hm,hn⟩,
        mem_image.mpr ⟨z,mem_filter.mpr ⟨hz,rfl⟩,rfl⟩⟩
    · intro x _ y _ he
      exact congrArg (fun z : Σ _ : ℕ, ℕ => (z.2,z.1)) he
  have get {r u : ℕ} (hu : u ∈ S r) : (u,r) ∈ W := by
    obtain ⟨⟨x,y⟩,h₁,h₂⟩ := mem_image.mp hu
    obtain ⟨hW,ey⟩ := mem_filter.mp h₁
    dsimp only at h₂ ey
    rwa [h₂,ey] at hW
  have two (r : ℕ) : (S r).card ≤ 2 := by
    by_cases he : S r = ∅
    · simp [he]
    obtain ⟨u,hu⟩ := nonempty_iff_ne_empty.mpr he
    have huW := get hu
    have : Fact r.Prime := ⟨(hp (u,r) huW).1⟩
    let f : ℕ → ZMod r := fun x => x
    have hi : Set.InjOn f (↑(S r) : Set ℕ) := by
      intro x hx y hy hxy
      have hx' := (hp (x,r) (get hx)).2
      have hy' := (hp (y,r) (get hy)).2
      exact ((ZMod.natCast_eq_natCast_iff x y r).mp hxy).eq_of_lt_of_lt hx' hy'
    rw [← card_image_of_injOn hi]
    rcases hnz (u,r) huW with h | h
    · apply quadratic_two_roots _ _ _ _ h
      intro z hz
      obtain ⟨x,hx,rfl⟩ := mem_image.mp hz
      exact h₁ (x,r) (get hx)
    · apply quadratic_two_roots _ _ _ _ h
      intro z hz
      obtain ⟨x,hx,rfl⟩ := mem_image.mp hz
      exact h₂ (x,r) (get hx)
  apply into.trans
  rw [card_sigma]
  simpa only [Div, sum_const, nsmul_eq_mul, mul_comm, Nat.cast_id] using
    (sum_le_sum (s := Div) (f := fun r => (S r).card) (g := fun _ => 2) fun r _ => two r)


/-- Explicit six-pole specialization for the all-E-equal triple case.
The u-quotients of the two collision cubics become -β·x² and
-α·(x−1)². Their resultant proves the full six-variable polynomial
is not identically zero after rationally fixing the l and k labels. -/
theorem specialized_resultant {K : Type*} [Field K]
    (α β α' β' : K) (he : α'-β' = α-β) :
    let xyz := polynomialCoeffs (0:K) β 0 0 0 1 0 0
    let xyz' := polynomialCoeffs (0:K) β α' β' 0 1 1 1
    res xyz.1 xyz.2.1 xyz.2.2 xyz'.1 xyz'.2.1 xyz'.2.2 = (α*β)^2 := by
  have h : β' = α' - α + β := by linear_combination -he
  rw [h]
  simp only [polynomialCoeffs, s₃, s₂, res]
  ring

theorem specialized_nonzero {K : Type*} [Field K]
    (α β α' β' : K) (he : α'-β' = α-β) (ha : α ≠ 0) (hb : β ≠ 0) :
    let xyz := polynomialCoeffs (0:K) β 0 0 0 1 0 0
    let xyz' := polynomialCoeffs (0:K) β α' β' 0 1 1 1
    res xyz.1 xyz.2.1 xyz.2.2 xyz'.1 xyz'.2.1 xyz'.2.2 ≠ 0 := by
  dsimp only
  rw [specialized_resultant α β α' β' he]
  exact pow_ne_zero _ (mul_ne_zero ha hb)


section SixVariables
open MvPolynomial Fintype
abbrev Poly := MvPolynomial (Fin 6) ℚ

private noncomputable def P (α β α' β' : ℚ) (i j a b : Fin 6) : Poly × Poly × Poly :=
  polynomialCoeffs (MvPolynomial.C α * X i) (MvPolynomial.C β * X j)
    (MvPolynomial.C α' * X a) (MvPolynomial.C β' * X b) (X i) (X j) (X a) (X b)

/-- Inputs are pole coordinates t_i=l_i g_i; the coefficient parameter for
each position is k_i/l_i. -/
noncomputable def sexticTable (α β α₂ β₂ α₃ β₃ : ℚ) : Poly :=
  let p := P α β α₂ β₂ 0 1 2 3
  let q := P α β α₃ β₃ 0 1 4 5
  res p.1 p.2.1 p.2.2 q.1 q.2.1 q.2.2

private theorem td_add_le {f g : Poly} {b : ℕ} (hf : f.totalDegree ≤ b)
    (hg : g.totalDegree ≤ b) : (f+g).totalDegree ≤ b :=
  (totalDegree_add _ _).trans (max_le hf hg)

private theorem td_sub_le {f g : Poly} {b : ℕ} (hf : f.totalDegree ≤ b)
    (hg : g.totalDegree ≤ b) : (f-g).totalDegree ≤ b :=
  (totalDegree_sub _ _).trans (max_le hf hg)

private theorem td_mul_le {f g : Poly} {a b : ℕ} (hf : f.totalDegree ≤ a)
    (hg : g.totalDegree ≤ b) : (f*g).totalDegree ≤ a+b :=
  (totalDegree_mul _ _).trans (Nat.add_le_add hf hg)

private theorem td_x (i : Fin 6) : (X i : Poly).totalDegree ≤ 1 := by simp
private theorem td_ax (a : ℚ) (i : Fin 6) :
    (MvPolynomial.C a * X i : Poly).totalDegree ≤ 1 := by
  simpa only [Nat.zero_add] using td_mul_le (f := MvPolynomial.C a)
    (by rw [totalDegree_C]) (td_x i)

private theorem td_s3 (i j k : Fin 6) : (s₃ (X i) (X j) (X k) : Poly).totalDegree ≤ 1 :=
  td_add_le (td_add_le (td_x i) (td_x j)) (td_x k)

private theorem td_s2 (i j k : Fin 6) : (s₂ (X i) (X j) (X k) : Poly).totalDegree ≤ 2 :=
  td_add_le (td_add_le (td_mul_le (td_x i) (td_x j)) (td_mul_le (td_x i) (td_x k)))
    (td_mul_le (td_x j) (td_x k))

private theorem coefficients_degree (α β α' β' : ℚ) (i j a b : Fin 6) :
    let p := P α β α' β' i j a b
    p.1.totalDegree ≤ 1 ∧ p.2.1.totalDegree ≤ 2 ∧ p.2.2.totalDegree ≤ 3 := by
  simp only [P, polynomialCoeffs, totalDegree_neg]
  exact ⟨td_add_le (td_sub_le (td_sub_le (td_ax α i) (td_ax β j)) (td_ax α' a)) (td_ax β' b),
    td_add_le (td_sub_le
      (td_sub_le (td_mul_le (td_ax α i) (td_s3 j a b)) (td_mul_le (td_ax β j) (td_s3 i a b)))
      (td_mul_le (td_ax α' a) (td_s3 i j b))) (td_mul_le (td_ax β' b) (td_s3 i j a)),
    td_add_le (td_sub_le
      (td_sub_le (td_mul_le (td_ax α i) (td_s2 j a b)) (td_mul_le (td_ax β j) (td_s2 i a b)))
      (td_mul_le (td_ax α' a) (td_s2 i j b))) (td_mul_le (td_ax β' b) (td_s2 i j a))⟩

theorem six_degree (α β α₂ β₂ α₃ β₃ : ℚ) :
    (sexticTable α β α₂ β₂ α₃ β₃).totalDegree ≤ 8 := by
  obtain ⟨h1,h2,h3⟩ := coefficients_degree α β α₂ β₂ 0 1 2 3
  obtain ⟨h4,h5,h6⟩ := coefficients_degree α β α₃ β₃ 0 1 4 5
  simp only [sexticTable, res, pow_two]
  have h₁ : (_ - _ : Poly).totalDegree ≤ 4 :=
    td_sub_le (td_mul_le h1 h6) (td_mul_le h3 h4)
  have h₂ : (_ - _ : Poly).totalDegree ≤ 3 :=
    td_sub_le (td_mul_le h1 h5) (td_mul_le h2 h4)
  have h₃ : (_ - _ : Poly).totalDegree ≤ 5 :=
    td_sub_le (td_mul_le h2 h6) (td_mul_le h3 h5)
  exact td_sub_le (td_mul_le h₁ h₁) (td_mul_le h₂ h₃)

private def specialization (i : Fin 6) : ℚ :=
  if i = 1 ∨ i = 4 ∨ i = 5 then 1 else 0

theorem table_nonzero (α β α₂ β₂ α₃ β₃ : ℚ) (he : α₃ - β₃ = α - β)
    (ha : α ≠ 0) (hb : β ≠ 0) : sexticTable α β α₂ β₂ α₃ β₃ ≠ 0 := by
  intro h
  have H := congrArg (MvPolynomial.eval specialization) h
  have hs := specialized_nonzero α β α₃ β₃ he ha hb
  apply hs
  norm_num [specialization, sexticTable, P, polynomialCoeffs, res, s₃, s₂] at H ⊢
  exact H

/-- Exact grid-count bound controlling the exceptional resultant-zero
fibre, from Mathlib's Schwartz–Zippel theorem. To use different l_i-scaled
integer boxes, take their union as S, of size at most 6 times a common
box size. Thus the constant-factor enlargement preserves the F⁵ gain. -/
theorem zero_resultant_card (α β α₂ β₂ α₃ β₃ : ℚ)
    (he : α₃ - β₃ = α - β) (ha : α ≠ 0) (hb : β ≠ 0) (S : Finset ℚ) :
    ({f ∈ piFinset fun (_ : Fin 6) => S |
      MvPolynomial.eval f (sexticTable α β α₂ β₂ α₃ β₃) = 0}).card ≤
      8 * S.card^5 := by
  let p := sexticTable α β α₂ β₂ α₃ β₃
  let D := ({f ∈ piFinset fun (_ : Fin 6) => S | MvPolynomial.eval f p = 0}).card
  change D ≤ _
  by_cases heS : S = ∅
  · simp [D, heS]
  have hS := card_pos.mpr (nonempty_iff_ne_empty.mpr heS)
  have hpos : (0:ℚ≥0) < S.card := by exact_mod_cast hS
  have hz : (D:ℚ≥0) / (S.card:ℚ≥0)^6 ≤ (p.totalDegree:ℚ≥0) / S.card :=
    schwartz_zippel_totalDegree (table_nonzero α β α₂ β₂ α₃ β₃ he ha hb) S
  have hmul := (div_le_div_iff₀ (pow_pos hpos _) hpos).mp hz
  have hN : D * S.card ≤ p.totalDegree * S.card^6 := by exact_mod_cast hmul
  have hN' : D * S.card ≤ (p.totalDegree * S.card^5) * S.card := by
    rw [mul_assoc, ← pow_succ]
    exact hN
  exact (Nat.le_of_mul_le_mul_right hN' hS).trans (Nat.mul_le_mul_right _ (six_degree α β α₂ β₂ α₃ β₃))

/-- The six independent signed l_i scales do not change the exponent of
the exceptional grid. The explicit 6 is just the common union cover. -/
theorem zero_scaled_card (α β α₂ β₂ α₃ β₃ : ℚ)
    (he : α₃ - β₃ = α - β) (ha : α ≠ 0) (hb : β ≠ 0)
    (S : Finset ℚ) (l : Fin 6 → ℚ) (hl : ∀ i, l i ≠ 0) :
    ({f ∈ piFinset fun (_ : Fin 6) => S |
      MvPolynomial.eval (fun i => l i*f i) (sexticTable α β α₂ β₂ α₃ β₃) = 0}).card ≤
      8 * (6*S.card)^5 := by
  let C := (univ : Finset (Fin 6)).biUnion (fun i => S.image (fun x => l i*x))
  let p := sexticTable α β α₂ β₂ α₃ β₃
  have hC : C.card ≤ 6*S.card := by
    apply card_biUnion_le.trans
    calc
      _ ≤ ∑ _i : Fin 6, S.card := sum_le_sum (fun _ _ => card_image_le)
      _ = _ := by simp [sum_const]
  have hinj : Function.Injective (fun (f : Fin 6 → ℚ) i => l i * f i) := by
    intro f g h
    funext i
    exact mul_left_cancel₀ (hl i) (congrFun h i)
  have hh :
      ({f ∈ piFinset fun (_ : Fin 6) => S | MvPolynomial.eval (fun i => l i*f i) p = 0}).card ≤
      ({f ∈ piFinset fun (_ : Fin 6) => C | MvPolynomial.eval f p = 0}).card := by
    apply card_le_card_of_injOn _ _ hinj.injOn
    intro f hf
    obtain ⟨hf, heq⟩ := mem_filter.mp hf
    apply mem_filter.mpr
    refine ⟨mem_piFinset.mpr fun i => ?_, heq⟩
    exact mem_biUnion.mpr ⟨i,mem_univ _,mem_image_of_mem _ (mem_piFinset.mp hf i)⟩
  exact (hh.trans (zero_resultant_card α β α₂ β₂ α₃ β₃ he ha hb C)).trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hC _))

private def fCoeffs (l k g : Fin 6 → ℚ) (i j a b : Fin 6) :=
  polynomialCoeffs (k i*g i) (k j*g j) (k a*g a) (k b*g b)
    (l i*g i) (l j*g j) (l a*g a) (l b*g b)

/-- The polynomial used for counting evaluates to the actual rationalized
integer resultant; this closes the bridge to the integer collision fibre. -/
theorem eval_scaled_actual (l k g : Fin 6 → ℚ) (hl : ∀ i, l i ≠ 0) :
    let x := fCoeffs l k g 0 1 2 3
    let y := fCoeffs l k g 0 1 4 5
    MvPolynomial.eval (fun i => l i*g i)
      (sexticTable (k 0/l 0) (k 1/l 1) (k 2/l 2) (k 3/l 3) (k 4/l 4) (k 5/l 5)) =
        res x.1 x.2.1 x.2.2 y.1 y.2.1 y.2.2 := by
  have h (i : Fin 6) : k i / l i * (l i * g i) = k i * g i := by
    rw [← mul_assoc, div_mul_cancel₀ _ (hl i)]
  simp only [sexticTable, P, fCoeffs, res, polynomialCoeffs, s₃, s₂, map_mul,
    map_add, map_sub, map_neg, map_pow, eval_C, eval_X, h]
end SixVariables

#print axioms cubic_identity
#print axioms quadratic_two_roots
#print axioms resultant_zero
#print axioms resultant_divisor
#print axioms reduce_mod
#print axioms common_roots_fibre
#print axioms specialized_resultant
#print axioms specialized_nonzero
#print axioms six_degree
#print axioms table_nonzero
#print axioms zero_resultant_card
#print axioms zero_scaled_card
#print axioms eval_scaled_actual

end GoldbachCollab.CollisionResultant
