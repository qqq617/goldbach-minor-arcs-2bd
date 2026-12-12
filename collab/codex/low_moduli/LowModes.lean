import LowDual

/-!
Exact periodic extension for j not divisible by the marked prime.
The zero b-mode is removed at the level of reduced denominators.
-/

noncomputable section
open Finset Conjectures.Goldbach.AnalyticLargeSieve_aux
open scoped Classical

namespace GoldbachB13Mid.Low

abbrev Item := ℕ × ℕ

def modulus (j : ℕ) (i : Item) : ℕ := itemStep i / (itemStep i).gcd j

def rep (n j : ℕ) (i : Item) : ℕ :=
  linearCongruenceRepresentative n j (itemStep i)

def active (n j q : ℕ) (i : Item) : Prop :=
  ¬i.1 ∣ j ∧ linearCongruenceSolvable n j (itemStep i) ∧ q ∣ modulus j i ∧ i.1 ∣ q

def piece (n j : ℕ) (i : Item) (t : Mode) : ℂ :=
  if active n j t.1 i then
    (modulus j i : ℂ)⁻¹ * Ex (-(rep n j i : ℝ) * ((t.2 : ℝ)/t.1))
  else 0

def wave (n V j : ℕ) (i : Item) (w : ℕ) : ℂ :=
  ∑ t ∈ reducedFractionModes V, piece n j i t * reducedFractionExponential t w

theorem rep_spec {n j : ℕ} {i : Item} (h : linearCongruenceSolvable n j (itemStep i)) :
    Nat.ModEq (itemStep i) (rep n j i * j) n := by
  rw [rep, linearCongruenceRepresentative, dite_eq_left h]
  exact Classical.choose_spec h

theorem active_modEq {n j q : ℕ} {i : Item} (h : active n j q i) :
    Nat.ModEq q (rep n j i * j) n := by
  have hD : q ∣ itemStep i := h.2.2.1.trans (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left ..))
  exact (rep_spec h.2.1).of_dvd hD

theorem projector {m V : ℕ} (hm : 0 < m) (hmV : m ≤ V) (w r : ℕ) :
    (∑ t ∈ reducedFractionModes V, if t.1 ∣ m then
      Ex (((w : ℝ)-(r : ℝ))*((t.2 : ℝ)/(t.1 : ℝ))) else 0) =
      (m : ℂ) * (if Nat.ModEq m w r then 1 else 0) := by
  have hMask : (reducedFractionModes V).filter (fun t => t.1 ∣ m) =
      (reducedFractionModes m).filter (fun t => t.1 ∣ m) := by
    ext t
    simp only [reducedFractionModes, mem_filter, mem_sigma, mem_Icc]
    exact ⟨fun ⟨⟨⟨t0, _⟩, ha⟩, hd⟩ => ⟨⟨⟨t0, Nat.le_of_dvd hm hd⟩, ha⟩, hd⟩,
      fun ⟨⟨⟨t0, ht⟩, ha⟩, hd⟩ => ⟨⟨⟨t0, ht.trans hmV⟩, ha⟩, hd⟩⟩
  rw [← sum_filter, hMask]
  exact sum_reducedFractionModes_projector hm w r

theorem projector_diff {b D V : ℕ} (hb : b.Prime) (hD : 0 < D)
    (hbD : ¬ b ∣ D) (hV : D*b ≤ V) (w r : ℕ) :
    (∑ t ∈ reducedFractionModes V, if t.1 ∣ D*b ∧ b ∣ t.1 then
      Ex (((w : ℝ)-(r : ℝ))*((t.2 : ℝ)/(t.1 : ℝ))) else 0) =
      ((D*b : ℕ) : ℂ) * (if Nat.ModEq (D*b) w r then 1 else 0) -
        (D : ℂ) * (if Nat.ModEq D w r then 1 else 0) := by
  have hD' : D ≤ V := (Nat.le_mul_of_pos_right _ hb.pos).trans hV
  rw [← projector (Nat.mul_pos hD hb.pos) hV, ← projector hD hD', ← sum_sub_distrib]
  refine sum_congr rfl fun t _ => ?_
  by_cases h : b ∣ t.1
  · have hNo : ¬ t.1 ∣ D := fun hq => hbD (h.trans hq)
    simp [h, hNo]
  · have hIff : t.1 ∣ D*b ↔ t.1 ∣ D :=
      ⟨(hb.coprime_iff_not_dvd.mpr h).symm.dvd_of_dvd_mul_right, fun hq => dvd_mul_of_dvd_left hq _⟩
    simp [h, hIff]

theorem trimmed_iff {d j r w n : ℕ} (hd : 0 < d)
    (hr : Nat.ModEq d (r*j) n) (hw : w*j ≤ n) :
    Nat.ModEq (d/d.gcd j) w r ↔ d ∣ n-w*j := by
  rw [← Nat.modEq_iff_dvd' hw]
  constructor
  · intro h
    have hBase := h.mul_right' (d.gcd j)
    rw [Nat.div_mul_cancel (Nat.gcd_dvd_left d j)] at hBase
    have hFactor : d.gcd j * (j / d.gcd j) = j := Nat.mul_div_cancel' (Nat.gcd_dvd_right d j)
    have hEq : Nat.ModEq d (w*j) (r*j) := by
      simpa only [Nat.mul_assoc, hFactor] using hBase.mul_right (j / d.gcd j)
    exact hEq.trans hr
  · exact fun h => (h.trans hr.symm).cancel_right_div_gcd hd

theorem lift_solution {n b d w j : ℕ} (hb : b.Prime) (hdb : d.Coprime b)
    (hj : ¬ b ∣ j) (hw : w*j ≤ n) (hd : d ∣ n-w*j) :
    linearCongruenceSolvable n j (d*b) := by
  let : Fact b.Prime := ⟨hb⟩
  let r := ((n : ZMod b) / (j : ZMod b)).val
  have hj0 : (j : ZMod b) ≠ 0 := fun h => hj ((ZMod.natCast_eq_zero_iff j b).mp h)
  have hr : Nat.ModEq b (r*j) n := by
    unfold r
    rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_mul, ZMod.natCast_zmod_val, div_mul_cancel₀ _ hj0]
  let x := Nat.chineseRemainder hdb w r
  refine ⟨x.val, (Nat.modEq_and_modEq_iff_modEq_mul hdb).mp ?_⟩
  exact ⟨(x.prop.1.mul_right j).trans ((Nat.modEq_iff_dvd' hw).mpr hd),
    (x.prop.2.mul_right j).trans hr⟩

set_option maxHeartbeats 2200000 in
theorem wave_exact {n V j w : ℕ} {i : Item} (hi : i ∈ largeStepItems n)
    (hn : 1 ≤ n) (hV : itemStep i ≤ V) (hw : w*j ≤ n) :
    wave n V j i w =
      if i.1 ∣ j then 0 else primeDivisorReciprocalKernel i.1 i.2 (n-w*j) := by
  have hData := largeStepItem_data hi
  have hp := hData.1.2.2.1
  have hd := hData.2.1
  have hdb : i.2 < i.1 := (hData.2.2.trans
    (floorPow_mono hn (by norm_num : (1/16 : ℝ) ≤ 111/256))).trans_lt hData.1.1
  have hNo : ¬ i.1 ∣ i.2 := fun hdv => hdb.not_ge (Nat.le_of_dvd hd hdv)
  have hCo := (hp.coprime_iff_not_dvd.mpr hNo).symm
  by_cases hj : i.1 ∣ j
  · simp [wave, piece, active, hj]
  rw [ite_eq_right hj]
  by_cases hs : linearCongruenceSolvable n j (itemStep i)
  · let D := i.2 / i.2.gcd j
    let r := rep n j i
    have hD : 0 < D := Nat.div_pos (Nat.le_of_dvd hd (Nat.gcd_dvd_left ..))
      (Nat.gcd_pos_of_pos_left _ hd)
    have hDvd : D ∣ i.2 := Nat.div_dvd_of_dvd (Nat.gcd_dvd_left ..)
    have hG : (itemStep i).gcd j = i.2.gcd j := by
      rw [Nat.gcd_comm, itemStep, Nat.gcd_mul_left_right_of_gcd_eq_one
        ((hp.coprime_iff_not_dvd.mpr hj).symm.gcd_eq_one), Nat.gcd_comm]
    have hMod : modulus j i = D * i.1 := by
      unfold modulus
      rw [hG, itemStep, Nat.mul_comm, Nat.mul_div_assoc _ (Nat.gcd_dvd_left ..), Nat.mul_comm]
    have hCap : D * i.1 ≤ V := by rw [← hMod]; exact (Nat.div_le_self ..).trans hV
    have hVeq : Nat.ModEq (D*i.1) w r ↔ itemStep i ∣ n-w*j := by
      rw [← hMod]
      exact trimmed_iff (largeStepItem_positive hi) (rep_spec hs) hw
    have hDeq : Nat.ModEq D w r ↔ i.2 ∣ n-w*j :=
      trimmed_iff hd ((rep_spec hs).of_dvd (dvd_mul_right ..)) hw
    have hBoth : itemStep i ∣ n-w*j ↔ (i.2 ∣ n-w*j ∧ i.1 ∣ n-w*j) :=
      ⟨fun h => ⟨(dvd_mul_right ..).trans h, (dvd_mul_left ..).trans h⟩,
        fun h => hCo.mul_dvd_of_dvd_of_dvd h.1 h.2⟩
    let E (t : Mode) := Ex (((w : ℝ)-(r : ℝ))*((t.2 : ℝ)/(t.1 : ℝ)))
    have hTerm (t : Mode) :
        piece n j i t * reducedFractionExponential t w =
          ((D*i.1 : ℕ) : ℂ)⁻¹ * (if t.1 ∣ D*i.1 ∧ i.1 ∣ t.1 then E t else 0) := by
      simp only [piece, active, hj, not_false_eq_true, hs, true_and, hMod]
      split
      · have hExp : ((w : ℝ)-(r : ℝ))*((t.2 : ℝ)/(t.1 : ℝ)) =
            (-(r : ℝ))*((t.2 : ℝ)/(t.1 : ℝ)) + (w : ℝ)*((t.2 : ℝ)/(t.1 : ℝ)) := by ring
        unfold E reducedFractionExponential
        rw [hExp, Ex_add, mul_assoc]
      · simp
    unfold wave
    simp_rw [hTerm, ← mul_sum]
    unfold E
    rw [projector_diff hp hD (fun h => hNo (h.trans hDvd)) hCap w r]
    have hDC : (D : ℂ) ≠ 0 := by exact_mod_cast hD.ne'
    have hBC : (i.1 : ℂ) ≠ 0 := by exact_mod_cast hp.ne_zero
    simp only [hVeq, hDeq, hBoth, Nat.cast_mul, primeDivisorReciprocalKernel]
    by_cases h₁ : i.2 ∣ n-w*j <;> by_cases h₂ : i.1 ∣ n-w*j <;>
      simp [h₁, h₂] <;> field_simp
  · have hNd : ¬i.2 ∣ n-w*j := fun h => hs (lift_solution hp hCo hj hw h)
    simp [wave, piece, active, hs, primeDivisorReciprocalKernel, hNd]

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.wave_exact
