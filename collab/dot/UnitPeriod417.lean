import Mathlib.Data.Nat.Totient
import Mathlib.Data.ZMod.Units
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
# The complete period of the lifted dispersion kernel

For the labelled square in Notes 409 §3 and 417 §2, the common modulus
need not be coprime to the shift. We keep the label in the square, then
reindex the *entire* period by units at the full modulus. No squarefree
hypothesis, analytic input, or GRH is used.
-/
noncomputable section
open Finset
namespace GoldbachCollab.UnitPeriod417

/-- Reduced representatives modulo q, including 0 for q = 1. -/
def residues (q : ℕ) : Finset ℕ :=
  (range q).filter fun x => x.Coprime q

@[simp] theorem mem_residues {q x : ℕ} :
    x ∈ residues q ↔ x < q ∧ x.Coprime q := by simp [residues]

@[simp] theorem card_residues (q : ℕ) : (residues q).card = q.totient := by
  simp only [residues, Nat.totient_eq_card_coprime]
  congr 1
  ext x
  simp only [mem_filter, Nat.coprime_comm]

private def inverse (x q : ℕ) : ℕ := ((x : ZMod q)⁻¹).val

private theorem inv_spec {x q : ℕ} (hq : 0 < q) (hx : x.Coprime q) :
    x * inverse x q ≡ 1 [MOD q] := by
  have : NeZero q := ⟨hq.ne'⟩
  rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_mul, Nat.cast_one]
  exact (congrArg ((x : ZMod q) * ·) (ZMod.natCast_zmod_val _)).trans
    (ZMod.mul_inv_of_unit _ ((ZMod.isUnit_iff_coprime _ _).2 hx))

private theorem cp {x y q : ℕ} (h : x ≡ y [MOD q]) (hy : y.Coprime q) :
    x.Coprime q := h.gcd_eq.trans hy

private theorem solve {m T : ℕ} (hT : 0 < T) (hm : m.Coprime T) (n : ℕ) :
    m * (inverse m T * n) ≡ n [MOD T] := by
  rw [← mul_assoc]
  simpa only [one_mul] using (inv_spec hT hm).mul_right n

/-- Knowing the label modulo l cancels m without asking that (m,l) = 1. -/
theorem labelled_cancel {m l t u v : ℕ} (hl : 0 < l) (hm : m.Coprime t)
    (hb : u ≡ v [MOD l]) (hp : m*u ≡ m*v [MOD l*t]) :
    u ≡ v [MOD l*t] := by
  suffices ∀ {u v : ℕ}, u ≤ v → u ≡ v [MOD l] → m*u ≡ m*v [MOD l*t] →
      u ≡ v [MOD l*t] by
    rcases le_total u v with h | h
    · exact this h hb hp
    · exact (this h hb.symm hp.symm).symm
  intro u v h hlb hmv
  obtain ⟨k, rfl⟩ := (Nat.modEq_iff_exists_eq_add h).mp hlb
  rw [mul_add, mul_left_comm m l] at hmv
  have hh : 0 ≡ m*k [MOD t] := by
    apply Nat.ModEq.mul_left_cancel' hl.ne'
    rw [mul_zero]
    simpa only [add_zero] using
      (Nat.ModEq.add_left_cancel' (m*u) (show m*u + 0 ≡ m*u + l*(m*k) [MOD l*t] by
        rwa [add_zero]))
  have hk : 0 ≡ k [MOD t] := Nat.ModEq.cancel_left_of_coprime hm.symm (by
    rwa [mul_zero])
  simpa only [mul_zero, add_zero] using (hk.mul_left' l).add_left u


/-- Lifting b to x = b + l*k uses only an inverse modulo T. -/
theorem lift_label {m b A l T : ℕ} (hl : 0 < l) (hT : 0 < T)
    (hm : m.Coprime T) (hb : b.Coprime l) (ha : A.Coprime T)
    (h : m*b ≡ A [MOD l]) :
    ∃ x ∈ residues (l*T), x ≡ b [MOD l] ∧ m*x ≡ A [MOD l*T] := by
  have hL := Nat.mul_pos hl hT
  have ha' : A + l*T*(m*b) ≡ A [MOD l*T] :=
    Nat.add_modulus_mul_modEq_iff.mpr (Nat.ModEq.refl _)
  have he := h.trans (ha'.of_dvd (dvd_mul_right l T)).symm
  have hle : m*b ≤ A + l*T*(m*b) :=
    le_trans (Nat.le_mul_of_pos_left _ hL) (Nat.le_add_left _ _)
  obtain ⟨d, hd⟩ := (Nat.modEq_iff_exists_eq_add hle).mp he
  let y := b + l * (inverse m T * d)
  have hy : m*y ≡ A [MOD l*T] := by
    apply Nat.ModEq.trans _ ha'
    rw [hd]
    dsimp [y]
    rw [mul_add, mul_left_comm m l]
    exact ((solve hT hm d).mul_left' l).add_left _
  have hx := Nat.mod_modEq y (l*T)
  have hxb : y % (l*T) ≡ b [MOD l] :=
    (hx.of_dvd (dvd_mul_right l T)).trans
      (Nat.add_modulus_mul_modEq_iff.mpr (Nat.ModEq.refl b))
  have hxa := (hx.mul_left m).trans hy
  have hcp := cp (hxa.of_dvd (dvd_mul_left T l)) ha
  refine ⟨_, mem_residues.mpr ⟨Nat.mod_lt y hL, ?_⟩, hxb, hxa⟩
  exact (cp hxb hb).mul_right (Nat.coprime_mul_iff_left.mp hcp).2

/-- All allowed (m,b) before restricting the two t coordinates. -/
def labels (A l T : ℕ) : Finset (ℕ × ℕ) :=
  ((range (l*T)) ×ˢ (residues l)).filter fun p => p.1 * p.2 ≡ A [MOD l]

@[simp] theorem mem_labels {A l T m b : ℕ} :
    (m,b) ∈ labels A l T ↔ m < l*T ∧ b < l ∧ b.Coprime l ∧ m*b ≡ A [MOD l] := by
  simp [labels, and_assoc]

def row (A l T x : ℕ) : ℕ × ℕ :=
  ((inverse x (l*T) * A) % (l*T), x % l)

private theorem row_spec {A l T x : ℕ} (hl : 0 < l) (hT : 0 < T) (ha : A.Coprime T)
    (hx : x ∈ residues (l*T)) :
    row A l T x ∈ labels A l T ∧ (row A l T x).1.Coprime T ∧
    (row A l T x).1*x ≡ A [MOD l*T] := by
  have hL := Nat.mul_pos hl hT
  have hxu := (mem_residues.mp hx).2
  have hm : (row A l T x).1 * x ≡ A [MOD l*T] := by
    rw [mul_comm _ x]
    exact ((Nat.mod_modEq _ _).mul_left x).trans (solve hL hxu A)
  have hmT := cp (hm.of_dvd (dvd_mul_left T l)) ha
  refine ⟨mem_labels.mpr ⟨Nat.mod_lt _ hL, Nat.mod_lt _ hl, ?_, ?_⟩,
    (Nat.coprime_mul_iff_left.mp hmT).1, hm⟩
  · exact cp (Nat.mod_modEq _ _) (Nat.coprime_mul_iff_right.mp hxu).1
  · exact ((Nat.mod_modEq x l).mul_left _).trans (hm.of_dvd (dvd_mul_right l T))

/-- The period with the joint unit restriction is parametrized without loss
by x in the full unit group.  This is valid even for (A,l) > 1. -/
theorem sum_labels {R : Type*} [AddCommMonoid R] {A l T : ℕ} (hl : 0 < l)
    (hT : 0 < T) (ha : A.Coprime T) (w : ℕ × ℕ → R) :
    (∑ p ∈ labels A l T with p.1.Coprime T, w p) =
      ∑ x ∈ residues (l*T), w (row A l T x) := by
  symm
  refine Finset.sum_bij (fun x _ => row A l T x) ?_ ?_ ?_ (by intros; rfl)
  · intro x hx
    obtain ⟨hm, ht, _⟩ := row_spec hl hT ha hx
    exact mem_filter.mpr ⟨hm, ht⟩
  · intro x hx y hy he
    obtain ⟨_, ht, hv⟩ := row_spec hl hT ha hx
    have hyv := (row_spec hl hT ha hy).2.2
    rw [← he] at hyv
    have hb : x ≡ y [MOD l] := congrArg Prod.snd he
    exact (labelled_cancel hl ht hb (hv.trans hyv.symm)).eq_of_lt_of_lt
      (mem_residues.mp hx).1 (mem_residues.mp hy).1
  · rintro ⟨m,b⟩ hp
    obtain ⟨hp,hm⟩ := mem_filter.mp hp
    obtain ⟨hml,hbl,hbu,hmb⟩ := mem_labels.mp hp
    obtain ⟨x,hx,hxb,hxa⟩ := lift_label hl hT hm hbu ha hmb
    refine ⟨x,hx,Prod.ext ?_ ((show x % l = b % l from hxb).trans (Nat.mod_eq_of_lt hbl))⟩
    have hc := (row_spec hl hT ha hx).2.2.trans hxa.symm
    exact (Nat.ModEq.cancel_right_of_coprime (mem_residues.mp hx).2.symm hc).eq_of_lt_of_lt
      (Nat.mod_lt _ (Nat.mul_pos hl hT)) hml


private theorem lift_unit {p L u : ℕ} (hL : 0 < L) (hp : p ∣ L) (hu : u.Coprime p) :
    ∃ v : ℕ, v.Coprime L ∧ v ≡ u [MOD p] := by
  have : NeZero L := ⟨hL.ne'⟩
  obtain ⟨v,hv⟩ := ZMod.unitsMap_surjective hp (ZMod.unitOfCoprime u hu)
  refine ⟨(v : ZMod L).val, ?_, ?_⟩
  · rw [← ZMod.isUnit_iff_coprime, ZMod.natCast_zmod_val]
    exact v.isUnit
  · rw [← ZMod.natCast_eq_natCast_iff, ← ZMod.cast_eq_val, ← ZMod.unitsMap_val hp, hv,
        ZMod.coe_unitOfCoprime]

/-- Multiplication by a lifted unit permutes the reduced representatives. -/
theorem sum_unit_mul {R : Type*} [AddCommMonoid R] {L v : ℕ} (hL : 0 < L)
    (hv : v.Coprime L) (w : ℕ → R) :
    (∑ x ∈ residues L, w (v*x % L)) = ∑ x ∈ residues L, w x := by
  refine Finset.sum_bij (fun x _ => v*x % L) ?_ ?_ ?_ (by intros; rfl)
  · intro x hx
    exact mem_residues.mpr ⟨Nat.mod_lt _ hL, cp (Nat.mod_modEq _ _)
      (hv.mul_left (mem_residues.mp hx).2)⟩
  · intro x hx y hy he
    exact (Nat.ModEq.cancel_left_of_coprime hv.symm he).eq_of_lt_of_lt
      (mem_residues.mp hx).1 (mem_residues.mp hy).1
  · intro y hy
    have hs := ((Nat.mod_modEq _ L).mul_left v).trans (solve hL hv y)
    have hyu := cp hs (mem_residues.mp hy).2
    refine ⟨_, mem_residues.mpr ⟨Nat.mod_lt _ hL, (Nat.coprime_mul_iff_left.mp hyu).2⟩, ?_⟩
    exact (show v * (inverse v L * y % L) % L = y % L from hs).trans
      (Nat.mod_eq_of_lt (mem_residues.mp hy).1)

variable {K : Type*} [Field K] [CharZero K]

/-- Indicator of the residue u modulo q. -/
def hit (q u x : ℕ) : K := if x ≡ u [MOD q] then 1 else 0

omit [CharZero K] in
private theorem fibre_eq {L p u : ℕ} (hL : 0 < L) (hp : p ∣ L) (hu : u.Coprime p) :
    (∑ x ∈ residues L, hit p u x : K) = ∑ x ∈ residues L, hit p 1 x := by
  obtain ⟨v,hv,hvu⟩ := lift_unit hL hp hu
  rw [← sum_unit_mul hL hv (hit p u)]
  apply sum_congr rfl
  intro x _
  have he : v*x % L ≡ u [MOD p] ↔ x ≡ 1 [MOD p] := by
    have hv1 : v*1 ≡ u [MOD p] := by simpa using hvu
    have h0 := (Nat.mod_modEq (v*x) L).of_dvd hp
    constructor
    · intro h
      exact Nat.ModEq.cancel_left_of_coprime (hv.of_dvd_right hp).symm
        (h0.symm.trans (h.trans hv1.symm))
    · intro h
      exact h0.trans ((h.mul_left v).trans hv1)
  simp only [hit, he]

theorem fibre_sum {L p u : ℕ} (hL : 0 < L) (hp : p ∣ L) (hu : u.Coprime p) :
    (∑ x ∈ residues L, hit p u x : K) = (L.totient : K) / p.totient := by
  have hp0 : 0 < p := Nat.pos_of_dvd_of_pos hp hL
  have hφ : (p.totient : K) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.totient_pos.mpr hp0).ne'
  rw [eq_div_iff hφ, mul_comm, fibre_eq hL hp hu]
  calc
    _ = ∑ _ ∈ residues p, ∑ x ∈ residues L, (hit p 1 x : K) := by
      rw [sum_const, nsmul_eq_mul, card_residues]
    _ = ∑ a ∈ residues p, ∑ x ∈ residues L, (hit p a x : K) := by
      exact sum_congr rfl fun a ha => (fibre_eq hL hp (mem_residues.mp ha).2).symm
    _ = ∑ _ ∈ residues L, (1 : K) := by
      rw [sum_comm]
      apply sum_congr rfl
      intro x hx
      have hxp := (mem_residues.mp hx).2.of_dvd_right hp
      have hm := mem_residues.mpr ⟨Nat.mod_lt x hp0, cp (Nat.mod_modEq x p) hxp⟩
      rw [sum_eq_single_of_mem (x % p) hm]
      · exact ite_eq_left (Nat.mod_modEq x p).symm
      intro a ha hne
      refine ite_eq_right fun h => hne ?_
      exact (h.symm.trans (Nat.mod_modEq x p).symm).eq_of_lt_of_lt
        (mem_residues.mp ha).1 (Nat.mod_lt x hp0)
    _ = _ := by simp


private theorem coprime_lcm {x p q : ℕ} :
    x.Coprime (p.lcm q) ↔ x.Coprime p ∧ x.Coprime q := by
  constructor
  · intro h
    exact ⟨h.of_dvd_right (Nat.dvd_lcm_left p q), h.of_dvd_right (Nat.dvd_lcm_right p q)⟩
  · rintro ⟨hp,hq⟩
    exact (hp.mul_right hq).of_dvd_right (Nat.lcm_dvd_mul p q)

omit [CharZero K] in
theorem double_hit {p q u v : ℕ} (hp : 0 < p) (hq : 0 < q)
    (hu : u.Coprime p) (hv : v.Coprime q) :
    (∑ x ∈ residues (p.lcm q), hit p u x * hit q v x : K) =
      if u ≡ v [MOD p.gcd q] then 1 else 0 := by
  by_cases h : u ≡ v [MOD p.gcd q]
  · rw [ite_eq_left h]
    obtain ⟨z, hz₁, hz₂⟩ := Nat.chineseRemainder' h
    have hL := Nat.lcm_pos hp hq
    let y := z % p.lcm q
    have hy₁ : y ≡ u [MOD p] :=
      ((Nat.mod_modEq z _).of_dvd (Nat.dvd_lcm_left p q)).trans hz₁
    have hy₂ : y ≡ v [MOD q] :=
      ((Nat.mod_modEq z _).of_dvd (Nat.dvd_lcm_right p q)).trans hz₂
    have hy : y ∈ residues (p.lcm q) := mem_residues.mpr
      ⟨Nat.mod_lt z hL, coprime_lcm.mpr ⟨cp hy₁ hu, cp hy₂ hv⟩⟩
    rw [sum_eq_single_of_mem y hy]
    · simp [hit, hy₁, hy₂]
    intro x hx hxy
    by_cases h₁ : x ≡ u [MOD p]
    · have h₂ : ¬ x ≡ v [MOD q] := by
        intro h₂
        have h₀ := Nat.modEq_and_modEq_iff_modEq_lcm.mp
          ⟨h₁.trans hy₁.symm, h₂.trans hy₂.symm⟩
        exact hxy (h₀.eq_of_lt_of_lt (mem_residues.mp hx).1 (mem_residues.mp hy).1)
      simp [hit, h₂]
    · simp [hit, h₁]
  · rw [ite_eq_right h]
    apply sum_eq_zero
    intro x _
    by_cases h₁ : x ≡ u [MOD p]
    · have h₂ : ¬ x ≡ v [MOD q] := by
        intro h₂
        exact h ((h₁.symm.of_dvd (Nat.gcd_dvd_left p q)).trans
          (h₂.of_dvd (Nat.gcd_dvd_right p q)))
      simp [hit, h₂]
    · simp [hit, h₁]

theorem totient_gcd_lcm {p q : ℕ} (hp : 0 < p) :
    (p.gcd q).totient * (p.lcm q).totient = p.totient * q.totient := by
  have h := Nat.totient_gcd_mul_totient_mul p q
  have hd := dvd_trans (Nat.gcd_dvd_left p q) (Nat.dvd_lcm_left p q)
  have he : (p*q).totient = p.gcd q * (p.lcm q).totient := by
    rw [← Nat.gcd_mul_lcm, Nat.totient_mul_of_dvd hd]
  rw [he, mul_left_comm, mul_comm _ (p.gcd q)] at h
  exact Nat.mul_left_cancel (Nat.gcd_pos_of_pos_left q hp) h

/-- Two arbitrary scalar subtractions track all four terms of the square. -/
theorem unit_product {p q u v : ℕ} (hp : 0 < p) (hq : 0 < q)
    (hu : u.Coprime p) (hv : v.Coprime q) (a b : K) :
    (∑ x ∈ residues (p.lcm q),
       (hit p u x - a / p.totient) * (hit q v x - b / q.totient)) =
      (if u ≡ v [MOD p.gcd q] then (1 : K) else 0) -
        (a + b - a*b) / (p.gcd q).totient := by
  have hL := Nat.lcm_pos hp hq
  have hpφ : (p.totient : K) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.totient_pos.mpr hp).ne'
  have hqφ : (q.totient : K) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.totient_pos.mpr hq).ne'
  have hgφ : ((p.gcd q).totient : K) ≠ 0 :=
    Nat.cast_ne_zero.mpr (Nat.totient_pos.mpr (Nat.gcd_pos_of_pos_left q hp)).ne'
  have hφ : ((p.gcd q).totient : K) * (p.lcm q).totient =
      (p.totient : K) * q.totient := by exact_mod_cast totient_gcd_lcm hp
  simp_rw [sub_mul, mul_sub, sum_sub_distrib, ← Finset.sum_mul, ← Finset.mul_sum]
  rw [double_hit hp hq hu hv, fibre_sum hL (Nat.dvd_lcm_left p q) hu,
    fibre_sum hL (Nat.dvd_lcm_right p q) hv, sum_const, card_residues, nsmul_eq_mul]
  have hLφ : ((p.lcm q).totient : K) = p.totient * (q.totient : K) / (p.gcd q).totient :=
    (eq_div_iff hgφ).mpr ((mul_comm _ _).trans hφ)
  rw [hLφ]
  field_simp
  ring


/-- A signed row for a fixed unit u modulo l*t. The input y is (m,b₀).
The scalar a = 1 recovers the centred quantity; a = 0 retains just the hit. -/
def entry (A l t u : ℕ) (a : K) (y : ℕ × ℕ) : K :=
  hit l u y.2 * hit (l*t) A (y.1*u) -
    (if y.1.Coprime t then a / (l*t).totient else 0)

omit [CharZero K] in
theorem off_support {A l t u : ℕ} (hat : A.Coprime t) (a : K) (y : ℕ × ℕ)
    (hy : ¬y.1.Coprime t) : entry A l t u a y = 0 := by
  have hn : ¬y.1*u ≡ A [MOD l*t] := by
    intro h
    exact hy (Nat.coprime_mul_iff_left.mp (cp (h.of_dvd (dvd_mul_left t l)) hat)).1
  simp [entry, hit, hn, hy]

omit [CharZero K] in
theorem entry_on_row {A l T t u x : ℕ} (hl : 0 < l) (hT : 0 < T)
    (ha : A.Coprime T) (ht : t ∣ T) (hx : x ∈ residues (l*T)) (a : K) :
    entry A l t u a (row A l T x) = hit (l*t) u x - a / (l*t).totient := by
  obtain ⟨_, hcop, hmx⟩ := row_spec hl hT ha hx
  let y := row A l T x
  have hm : y.1.Coprime t := hcop.of_dvd_right ht
  have hxA : y.1*x ≡ A [MOD l*t] := hmx.of_dvd (mul_dvd_mul_left l ht)
  have hxb : y.2 ≡ x [MOD l] := Nat.mod_modEq _ _
  change entry A l t u a y = _
  unfold entry
  rw [ite_eq_left hm]
  congr 1
  by_cases he : x ≡ u [MOD l*t]
  · have hbu := hxb.trans (he.of_dvd (dvd_mul_right l t))
    have hmu := (he.symm.mul_left y.1).trans hxA
    simp [hit, he, hbu, hmu]
  · by_cases hbu : y.2 ≡ u [MOD l]
    · have hmu : ¬ y.1*u ≡ A [MOD l*t] := by
        intro h
        exact he (labelled_cancel hl hm (hxb.symm.trans hbu) (hxA.trans h.symm))
      simp [hit, he, hmu]
    · simp [hit, he, hbu]

/-- Note 417 (3), jointly for both hits, both mixed terms, and the
double centre. This is a *sum* over the full period, not yet its average.
No condition on gcd(A,l) or gcd(t₁,t₂) is imposed. -/
theorem labelled_period {A l t₁ t₂ u v : ℕ} (hl : 0 < l)
    (ht₁ : 0 < t₁) (ht₂ : 0 < t₂) (ha₁ : A.Coprime t₁) (ha₂ : A.Coprime t₂)
    (hu : u.Coprime (l*t₁)) (hv : v.Coprime (l*t₂)) (a b : K) :
    (∑ y ∈ labels A l (t₁.lcm t₂), entry A l t₁ u a y * entry A l t₂ v b y) =
      (if u ≡ v [MOD l*t₁.gcd t₂] then (1 : K) else 0) -
        (a + b - a*b) / (l*t₁.gcd t₂).totient := by
  let T := t₁.lcm t₂
  have hT : 0 < T := Nat.lcm_pos ht₁ ht₂
  have ha : A.Coprime T := coprime_lcm.mpr ⟨ha₁,ha₂⟩
  have hprim := unit_product (Nat.mul_pos hl ht₁) (Nat.mul_pos hl ht₂) hu hv a b
  rw [Nat.lcm_mul_left, Nat.gcd_mul_left] at hprim
  refine Eq.trans ?_ hprim
  let W := fun y => entry A l t₁ u a y * entry A l t₂ v b y
  have hw : (∑ y ∈ labels A l T, W y) =
      ∑ y ∈ labels A l T with y.1.Coprime T, W y := by
    rw [sum_filter]
    apply sum_congr rfl
    intro y _
    by_cases h1 : y.1.Coprime t₁
    · by_cases h2 : y.1.Coprime t₂
      · rw [ite_eq_left (show y.1.Coprime T from coprime_lcm.mpr ⟨h1,h2⟩)]
      · simp [W, off_support ha₂ b y h2]
    · simp [W, off_support ha₁ a y h1]
  refine hw.trans ((sum_labels hl hT ha W).trans ?_)
  apply sum_congr rfl
  intro x hx
  dsimp only [W]
  rw [entry_on_row hl hT ha (Nat.dvd_lcm_left t₁ t₂) hx,
    entry_on_row hl hT ha (Nat.dvd_lcm_right t₁ t₂) hx]

/-- The complete-period *average* of the signed product in Note 417 §2. -/
theorem centred_mean {A l t₁ t₂ u v : ℕ} (hl : 0 < l)
    (ht₁ : 0 < t₁) (ht₂ : 0 < t₂) (ha₁ : A.Coprime t₁) (ha₂ : A.Coprime t₂)
    (hu : u.Coprime (l*t₁)) (hv : v.Coprime (l*t₂)) :
    (∑ y ∈ labels A l (t₁.lcm t₂),
        entry A l t₁ u (1 : K) y * entry A l t₂ v (1 : K) y) / ↑(l*t₁.lcm t₂) =
      ((if u ≡ v [MOD l*t₁.gcd t₂] then (1 : K) else 0) -
        1 / (l*t₁.gcd t₂).totient) / ↑(l*t₁.lcm t₂) := by
  rw [labelled_period hl ht₁ ht₂ ha₁ ha₂ hu hv]
  simp


/-- The comparison row on reduced classes modulo j. -/
def projected (j u : ℕ) (a : K) (r : ℕ) : K := hit j u r - a / j.totient

/-- The inner product of two rows equals that of their projections to
the common unit classes. Both sides are sums, without division by a period. -/
theorem gram_projection {A l t₁ t₂ u v : ℕ} (hl : 0 < l)
    (ht₁ : 0 < t₁) (ht₂ : 0 < t₂) (ha₁ : A.Coprime t₁) (ha₂ : A.Coprime t₂)
    (hu : u.Coprime (l*t₁)) (hv : v.Coprime (l*t₂)) (a b : K) :
    (∑ y ∈ labels A l (t₁.lcm t₂), entry A l t₁ u a y * entry A l t₂ v b y) =
      ∑ r ∈ residues (l*t₁.gcd t₂),
        projected (l*t₁.gcd t₂) u a r * projected (l*t₁.gcd t₂) v b r := by
  have hj := Nat.mul_pos hl (Nat.gcd_pos_of_pos_left t₂ ht₁)
  have hju := hu.of_dvd_right (mul_dvd_mul_left l (Nat.gcd_dvd_left t₁ t₂))
  have hjv := hv.of_dvd_right (mul_dvd_mul_left l (Nat.gcd_dvd_right t₁ t₂))
  rw [labelled_period hl ht₁ ht₂ ha₁ ha₂ hu hv]
  simpa only [Nat.lcm_self, Nat.gcd_self, projected] using
    (unit_product hj hj hju hjv a b).symm

variable {ι κ : Type*}

omit [CharZero K] in
private theorem expand {Y : Type*} (ys : Finset Y) (I : Finset ι) (J : Finset κ)
    (α : ι → K) (β : κ → K) (F : ι → Y → K) (G : κ → Y → K) :
    (∑ y ∈ ys, (∑ i ∈ I, α i * F i y) * (∑ k ∈ J, β k * G k y)) =
      ∑ i ∈ I, ∑ k ∈ J, α i * β k * ∑ y ∈ ys, F i y * G k y := by
  simp_rw [Finset.sum_mul, Finset.mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  apply sum_congr rfl
  intro k _
  apply sum_congr rfl
  intro y _
  ring

/-- Weighted period reduction for an arbitrary pair of finite columns.
The labels may repeat, ordering and multiplicities are retained, and the two
columns can have different indices, supports and weights. For a Hermitian
pairing choose the second weight to be the conjugated coefficient. -/
theorem weighted_projection {A l t₁ t₂ : ℕ} (hl : 0 < l)
    (ht₁ : 0 < t₁) (ht₂ : 0 < t₂) (ha₁ : A.Coprime t₁) (ha₂ : A.Coprime t₂)
    (I : Finset ι) (J : Finset κ) (u : ι → ℕ) (v : κ → ℕ)
    (hu : ∀ i ∈ I, (u i).Coprime (l*t₁)) (hv : ∀ k ∈ J, (v k).Coprime (l*t₂))
    (α : ι → K) (β : κ → K) :
    (∑ y ∈ labels A l (t₁.lcm t₂),
      (∑ i ∈ I, α i * entry A l t₁ (u i) 1 y) *
      (∑ k ∈ J, β k * entry A l t₂ (v k) 1 y)) =
    ∑ r ∈ residues (l*t₁.gcd t₂),
      (∑ i ∈ I, α i * projected (l*t₁.gcd t₂) (u i) 1 r) *
      (∑ k ∈ J, β k * projected (l*t₁.gcd t₂) (v k) 1 r) := by
  rw [expand, expand]
  apply sum_congr rfl
  intro i hi
  apply sum_congr rfl
  intro k hk
  rw [gram_projection hl ht₁ ht₂ ha₁ ha₂ (hu i hi) (hv k hk)]


/-- Each projected column has zero sum over its reduced classes. -/
theorem projected_zero {j u : ℕ} (hj : 0 < j) (hu : u.Coprime j) :
    (∑ r ∈ residues j, projected j u 1 r : K) = 0 := by
  have hφ : (j.totient : K) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.totient_pos.mpr hj).ne'
  unfold projected
  rw [sum_sub_distrib, fibre_sum hj (dvd_refl j) hu, sum_const, card_residues,
      nsmul_eq_mul]
  field_simp
  ring

omit [CharZero K] in
/-- The projected weighted row is the discrepancy of the actual
coefficient mass in a class from the uniform unit-class average. -/
theorem class_discrepancy (j r : ℕ) (I : Finset ι) (u : ι → ℕ) (α : ι → K) :
    (∑ i ∈ I, α i * projected j (u i) 1 r) =
      (∑ i ∈ I with r ≡ u i [MOD j], α i) - (∑ i ∈ I, α i) / j.totient := by
  simp only [projected, hit, mul_sub, mul_ite, mul_one, mul_zero, one_mul,
    sum_sub_distrib, sum_filter, div_eq_mul_inv, Finset.sum_mul]

#print axioms labelled_cancel
#print axioms lift_label
#print axioms sum_labels
#print axioms fibre_sum
#print axioms double_hit
#print axioms totient_gcd_lcm
#print axioms unit_product
#print axioms off_support
#print axioms entry_on_row
#print axioms labelled_period
#print axioms centred_mean
#print axioms gram_projection
#print axioms weighted_projection
#print axioms projected_zero
#print axioms class_discrepancy

end GoldbachCollab.UnitPeriod417
end
