import Mathlib

open Finset

namespace GoldbachCollab

noncomputable section

def sawtooth (x : ℝ) : ℝ :=
  x - ⌊x⌋ - 1 / 2

def sawtoothDifference (J m r : ℕ) : ℝ :=
  sawtooth (-(r : ℝ) / m) - sawtooth (((J : ℝ) - r) / m)

def reciprocalKernel (b d x : ℕ) : ℂ :=
  if d ∣ x then (if b ∣ x then 1 else 0) - (b : ℂ)⁻¹ else 0

private theorem card_filter_modEq
    {m : ℕ} (hm : 0 < m) (J r : ℕ) :
    (↑((Ioc 0 J).filter (fun j => j ≡ r [MOD m])).card : ℝ) =
      (J : ℝ) / m + sawtoothDifference J m r := by
  have floor_cast (a : ℕ) :
      ⌊((a : ℚ) - r) / m⌋ = ⌊((a : ℝ) - r) / m⌋ := by
    rw [← Rat.floor_cast (α := ℝ)]
    push_cast
    rfl
  have hle : ((0 : ℚ) - r) / m ≤ ((J : ℚ) - r) / m := by
    exact div_le_div_of_nonneg_right
      (sub_le_sub_right (Nat.cast_nonneg J) (r : ℚ)) (Nat.cast_nonneg m)
  have h := Nat.Ioc_filter_modEq_card 0 J hm r
  rw [max_eq_left (sub_nonneg.mpr (Int.floor_mono (by simpa using hle))),
    floor_cast J, floor_cast 0] at h
  have hReal :
      (↑((Ioc 0 J).filter (fun j => j ≡ r [MOD m])).card : ℝ) =
        (⌊((J : ℝ) - r) / m⌋ : ℝ) - (⌊-(r : ℝ) / m⌋ : ℝ) := by
    exact_mod_cast (by simpa only [Nat.cast_zero, zero_sub] using h :
      (↑((Ioc 0 J).filter (fun j => j ≡ r [MOD m])).card : ℤ) =
        ⌊((J : ℝ) - r) / m⌋ - ⌊-(r : ℝ) / m⌋)
  rw [hReal]
  simp only [sawtoothDifference, sawtooth, sub_div]
  ring

theorem exists_positive_residue
    {m w n : ℕ} (hm : 0 < m) (hw : w.Coprime m) :
    ∃ r : ℕ, 1 ≤ r ∧ r ≤ m ∧ w * r ≡ n [MOD m] := by
  let _ : NeZero m := ⟨hm.ne'⟩
  let u := ZMod.unitOfCoprime w hw
  let x : ZMod m := (↑u⁻¹ : ZMod m) * (n : ZMod m)
  have hmul : (w : ZMod m) * x = (n : ZMod m) := by
    change (↑u : ZMod m) * ((↑u⁻¹ : ZMod m) * (n : ZMod m)) = _
    rw [← mul_assoc, ← Units.val_mul, mul_inv_cancel, Units.val_one, one_mul]
  have hx : w * x.val ≡ n [MOD m] := by
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    rw [Nat.cast_mul, ZMod.natCast_zmod_val, hmul]
  by_cases hx0 : x.val = 0
  · refine ⟨m, hm, le_rfl, ?_⟩
    have hzero : w * m ≡ w * x.val [MOD m] := by
      rw [hx0, mul_zero, Nat.modEq_zero_iff_dvd]
      exact dvd_mul_left _ _
    exact hzero.trans hx
  · exact ⟨x.val, Nat.pos_of_ne_zero hx0, (ZMod.val_lt x).le, hx⟩

private theorem dvd_sub_mul_iff_modEq
    {n w m j r : ℕ} (hw : 0 < w) (hgn : w.gcd m ∣ n) (hj : w * j ≤ n)
    (hr : w / w.gcd m * r ≡ n / w.gcd m [MOD m / w.gcd m]) :
    m ∣ n - w * j ↔ j ≡ r [MOD m / w.gcd m] := by
  let g := w.gcd m
  have hg : 0 < g := Nat.gcd_pos_of_pos_left m hw
  have hwg : g * (w / g) = w := Nat.mul_div_cancel' (Nat.gcd_dvd_left w m)
  have hmg : g * (m / g) = m := Nat.mul_div_cancel' (Nat.gcd_dvd_right w m)
  have hng : g * (n / g) = n := Nat.mul_div_cancel' hgn
  have hscale :
      w * j ≡ n [MOD m] ↔ w / g * j ≡ n / g [MOD m / g] := by
    constructor
    · intro h
      apply Nat.ModEq.mul_left_cancel' hg.ne'
      rwa [← mul_assoc, hwg, hng, hmg]
    · intro h
      simpa only [← mul_assoc, hwg, hng, hmg] using h.mul_left' g
  rw [← Nat.modEq_iff_dvd' hj, hscale]
  exact ⟨fun h => (h.trans hr.symm).cancel_left_of_coprime
    (Nat.coprime_div_gcd_div_gcd hg).symm,
    fun h => (h.mul_left (w / g)).trans hr⟩

theorem sum_reciprocalKernel_eq_zero
    {n w b d J : ℕ} (hJ : w * J ≤ n) (hgn : ¬w.gcd d ∣ n) :
    (∑ j ∈ Ioc 0 J, reciprocalKernel b d (n - w * j)) = 0 := by
  refine sum_eq_zero fun j hj => ?_
  have hj' := (Nat.mul_le_mul_left w (mem_Ioc.mp hj).2).trans hJ
  have hd : ¬d ∣ n - w * j := by
    intro hd
    apply hgn
    rw [← Nat.sub_add_cancel hj']
    exact dvd_add ((Nat.gcd_dvd_right w d).trans hd)
      ((Nat.gcd_dvd_left w d).trans (dvd_mul_right w j))
  simp [reciprocalKernel, hd]

private theorem sum_reciprocalKernel_eq_counts
    (n w b d J : ℕ) (hbd : d.Coprime b) :
    (∑ j ∈ Ioc 0 J, reciprocalKernel b d (n - w * j)) =
      (↑((Ioc 0 J).filter (fun j => d * b ∣ n - w * j)).card : ℂ) -
        (↑((Ioc 0 J).filter (fun j => d ∣ n - w * j)).card : ℂ) * (b : ℂ)⁻¹ := by
  have indicator (x : ℕ) : reciprocalKernel b d x =
      (if d * b ∣ x then (1 : ℂ) else 0) -
        (if d ∣ x then (1 : ℂ) else 0) * (b : ℂ)⁻¹ := by
    have hdvd : d * b ∣ x ↔ d ∣ x ∧ b ∣ x :=
      ⟨fun h => ⟨(dvd_mul_right d b).trans h, (dvd_mul_left b d).trans h⟩,
        fun h => hbd.mul_dvd_of_dvd_of_dvd h.1 h.2⟩
    by_cases hd : d ∣ x <;> simp [reciprocalKernel, hdvd, hd]
  simp_rw [indicator, sum_sub_distrib, ← sum_mul, sum_boole]

/-- The row identity for residues modulo d / g and d * b / g, where g = gcd w d. -/
theorem sum_reciprocalKernel_eq_sawtooth
    {n w b d J rv rd : ℕ}
    (hw : 0 < w) (hb : 0 < b) (hd : 0 < d)
    (hbw : b.Coprime w) (hbd : b.Coprime d) (hJ : w * J ≤ n)
    (hgn : w.gcd d ∣ n)
    (hv : w / w.gcd d * rv ≡ n / w.gcd d [MOD d * b / w.gcd d])
    (hd' : w / w.gcd d * rd ≡ n / w.gcd d [MOD d / w.gcd d]) :
    (∑ j ∈ Ioc 0 J, reciprocalKernel b d (n - w * j)) =
      (↑(sawtoothDifference J (d * b / w.gcd d) rv -
        sawtoothDifference J (d / w.gcd d) rd * (b : ℝ)⁻¹) : ℂ) := by
  let g := w.gcd d
  have hgd : g ∣ d := Nat.gcd_dvd_right w d
  have hq : 0 < d / g :=
    Nat.div_pos (Nat.le_of_dvd hd hgd) (Nat.gcd_pos_of_pos_left d hw)
  have hgprod : w.gcd (d * b) = g := by
    rw [Nat.gcd_comm w, hbw.gcd_mul_right_cancel d, Nat.gcd_comm]
  have hprod : d * b / g = d / g * b := by
    rw [mul_comm d b, Nat.mul_div_assoc b hgd, mul_comm b]
  have hprodPos : 0 < d * b / g := by rw [hprod]; exact Nat.mul_pos hq hb
  have hfProd : (Ioc 0 J).filter (fun j => d * b ∣ n - w * j) =
      (Ioc 0 J).filter (fun j => j ≡ rv [MOD d * b / g]) := by
    ext j
    simp only [mem_filter]
    exact and_congr_right fun hj => by
      have hBound := (Nat.mul_le_mul_left w (mem_Ioc.mp hj).2).trans hJ
      simpa only [hgprod] using
        (dvd_sub_mul_iff_modEq (m := d * b) (r := rv) hw (hgprod.symm ▸ hgn) hBound
          (by simpa only [hgprod] using hv))
  have hfD : (Ioc 0 J).filter (fun j => d ∣ n - w * j) =
      (Ioc 0 J).filter (fun j => j ≡ rd [MOD d / g]) := by
    ext j
    simp only [mem_filter]
    exact and_congr_right fun hj =>
      dvd_sub_mul_iff_modEq hw hgn ((Nat.mul_le_mul_left w (mem_Ioc.mp hj).2).trans hJ) hd'
  rw [sum_reciprocalKernel_eq_counts n w b d J hbd.symm, hfProd, hfD]
  have hcancel : (J : ℝ) / ↑(d * b / g) = (J : ℝ) / ↑(d / g) * (b : ℝ)⁻¹ := by
    rw [hprod, Nat.cast_mul, ← div_div, div_eq_mul_inv]
  have hReal :
      (↑((Ioc 0 J).filter (fun j => j ≡ rv [MOD d * b / g])).card : ℝ) -
        (↑((Ioc 0 J).filter (fun j => j ≡ rd [MOD d / g])).card : ℝ) * (b : ℝ)⁻¹ =
      sawtoothDifference J (d * b / g) rv -
        sawtoothDifference J (d / g) rd * (b : ℝ)⁻¹ := by
    rw [card_filter_modEq hprodPos, card_filter_modEq hq, hcancel]
    ring
  simpa only [Complex.ofReal_sub, Complex.ofReal_mul, Complex.ofReal_inv,
    Complex.ofReal_natCast] using congrArg Complex.ofReal hReal

end

end GoldbachCollab
