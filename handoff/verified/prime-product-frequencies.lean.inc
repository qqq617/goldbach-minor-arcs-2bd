section

open Finset Conjectures.Goldbach.AnalyticLargeSieve_aux
open scoped Classical

namespace GoldbachB13Mid

def linearCongruenceSolvable (n j d : ℕ) : Prop :=
  ∃ r : ℕ, Nat.ModEq d (r*j) n

noncomputable def linearCongruenceRepresentative (n j d : ℕ) : ℕ :=
  if h : linearCongruenceSolvable n j d then Classical.choose h else 0

private theorem linearCongruenceRepresentative_spec {n j d : ℕ}
    (h : linearCongruenceSolvable n j d) :
    Nat.ModEq d (linearCongruenceRepresentative n j d*j) n := by
  rw [linearCongruenceRepresentative, dite_eq_left h]
  exact Classical.choose_spec h

private theorem linearCongruence_eq_trimmedModulus {n j d w : ℕ}
    (hd : 0 < d) (h : linearCongruenceSolvable n j d) :
    Nat.ModEq d (w*j) n ↔ Nat.ModEq (d / d.gcd j) w (linearCongruenceRepresentative n j d) := by
  rw [← modEq_mul_right_iff_div_gcd hd]
  have hr := linearCongruenceRepresentative_spec h
  exact ⟨fun h => h.trans hr.symm, fun h => h.trans hr⟩

set_option maxHeartbeats 4100000 in
theorem sum_trimmedDivisorWaveCoefficient_eq_divisorSum {n j w D : ℕ} (hN : w*j ≤ n)
    {s : Finset ℕ} (hs : s ⊆ Icc 1 D) (weight : ℕ → ℂ) :
    (∑ t ∈ reducedFractionModes D,
      trimmedDivisorWaveCoefficient j (s.filter (linearCongruenceSolvable n j)) weight
        (linearCongruenceRepresentative n j) t * reducedFractionExponential t w) =
      ∑ d ∈ s, weight d * (if d ∣ n - w*j then 1 else 0) := by
  let T := reducedFractionModes D
  let S := s.filter (linearCongruenceSolvable n j)
  let m (d : ℕ) := d / d.gcd j
  let r := linearCongruenceRepresentative n j
  let Dft (d : ℕ) (t : (Σ _ : ℕ, ℕ)) :=
    (weight d * Ex (-(r d : ℝ) * ((t.2 : ℝ) / (t.1 : ℝ))) / (m d : ℂ)) * reducedFractionExponential t w
  let E (d : ℕ) (t : (Σ _ : ℕ, ℕ)) :=
    Ex (((w : ℝ)-(r d : ℝ))*((t.2 : ℝ)/(t.1 : ℝ)))
  have hExpr (d : ℕ) (t : (Σ _ : ℕ, ℕ)) : Dft d t = (weight d / (m d : ℂ)) * E d t := by
    have he : ((w : ℝ)-(r d : ℝ))*((t.2 : ℝ)/(t.1 : ℝ)) =
        (-(r d : ℝ))*((t.2 : ℝ)/(t.1 : ℝ)) + (w : ℝ)*((t.2 : ℝ)/(t.1 : ℝ)) := by ring
    unfold Dft E reducedFractionExponential
    rw [he, Ex_add]
    ring
  have hMask (d : ℕ) (hd : d ∈ S) :
      (T.filter (fun t => t.1 ∣ m d)) = (reducedFractionModes (m d)).filter (fun t => t.1 ∣ m d) := by
    have hdData := mem_Icc.mp (hs (mem_filter.mp hd).1)
    have hPos : 0 < d := hdData.1
    have hM : 0 < m d :=
      Nat.div_pos (Nat.le_of_dvd hPos (Nat.gcd_dvd_left ..)) (Nat.gcd_pos_of_pos_left j hPos)
    have hmD : m d ≤ D := (Nat.div_le_self ..).trans hdData.2
    ext t
    simp only [T, reducedFractionModes, mem_filter, mem_sigma, mem_Icc]
    exact ⟨fun ⟨⟨⟨t0, _⟩, ha⟩, hd⟩ => ⟨⟨⟨t0, Nat.le_of_dvd hM hd⟩, ha⟩, hd⟩,
      fun ⟨⟨⟨t0, ht⟩, ha⟩, hd⟩ => ⟨⟨⟨t0, ht.trans hmD⟩, ha⟩, hd⟩⟩
  have hRow (d : ℕ) (hd : d ∈ S) :
      (∑ t ∈ T, if t.1 ∣ m d then Dft d t else 0) = weight d * (if d ∣ n-w*j then 1 else 0) := by
    have hData := mem_filter.mp hd
    have hdP : 0 < d := (mem_Icc.mp (hs hData.1)).1
    have hM : 0 < m d :=
      Nat.div_pos (Nat.le_of_dvd hdP (Nat.gcd_dvd_left ..)) (Nat.gcd_pos_of_pos_left j hdP)
    have hEq : Nat.ModEq (m d) w (r d) ↔ d ∣ n-w*j :=
      (linearCongruence_eq_trimmedModulus hdP hData.2).symm.trans (Nat.modEq_iff_dvd' hN)
    have hMR : (m d : ℂ) ≠ 0 := by exact_mod_cast hM.ne'
    rw [← sum_filter, hMask d hd]
    simp_rw [hExpr, ← mul_sum]
    rw [show (∑ t ∈ (reducedFractionModes (m d)).filter (fun t => t.1 ∣ m d), E d t) =
        (m d : ℂ) * (if Nat.ModEq (m d) w (r d) then 1 else 0)
      from sum_reducedFractionModes_projector hM w (r d)]
    simp only [hEq]
    field_simp [hMR]
  calc
    _ = ∑ t ∈ T, ∑ d ∈ S, if t.1 ∣ m d then Dft d t else 0 := by
      refine sum_congr rfl fun t _ => ?_
      unfold trimmedDivisorWaveCoefficient
      rw [sum_mul, sum_filter]
    _ = ∑ d ∈ S, ∑ t ∈ T, if t.1 ∣ m d then Dft d t else 0 := sum_comm
    _ = ∑ d ∈ S, weight d * (if d ∣ n-w*j then 1 else 0) := sum_congr rfl hRow
    _ = _ := by
      refine sum_subset (filter_subset _ _) fun d hd hdS => ?_
      have hNo : ¬d ∣ n - w*j := fun h =>
        hdS (mem_filter.mpr ⟨hd, ⟨w, (Nat.modEq_iff_dvd' hN).mpr h⟩⟩)
      rw [ite_eq_right hNo, mul_zero]

private theorem sum_Ico_one_to_zmod_nonzero {G : Type*} [AddCommMonoid G] {p : ℕ} [NeZero p]
    (F : ZMod p → G) :
    (∑ k ∈ Ico 1 p, F (k : ZMod p)) =
      ∑ k ∈ (univ : Finset (ZMod p)).filter (fun k => k ≠ 0), F k := by
  refine sum_bij (fun k _ => (k : ZMod p)) ?_ ?_ ?_ ?_
  · intro k hk
    have hData := mem_Ico.mp hk
    refine mem_filter.mpr ⟨mem_univ _, fun hz => ?_⟩
    exact hData.2.not_ge (Nat.le_of_dvd hData.1 ((ZMod.natCast_eq_zero_iff k p).mp hz))
  · intro a ha b hb h
    exact ((ZMod.natCast_eq_natCast_iff a b p).mp h).eq_of_lt_of_lt (mem_Ico.mp ha).2 (mem_Ico.mp hb).2
  · intro z hz
    have hz0 := (mem_filter.mp hz).2
    have hPos : 0 < z.val := Nat.pos_of_ne_zero fun h =>
      hz0 (by simpa only [h, Nat.cast_zero] using (ZMod.natCast_zmod_val z).symm)
    exact ⟨z.val, mem_Ico.mpr ⟨hPos, ZMod.val_lt z⟩, ZMod.natCast_zmod_val z⟩
  · exact fun _ _ => rfl

set_option maxHeartbeats 3400000 in
theorem sum_centeredPrimeModes_projector {p : ℕ} (hp : 0 < p) (w r : ℕ) :
    (∑ k ∈ Ico 1 p, (Ex (-(r : ℝ)*((k : ℝ)/(p : ℝ))) / (p : ℂ)) *
        Ex ((w : ℝ)*((k : ℝ)/(p : ℝ)))) =
      (if Nat.ModEq p w r then 1 else 0) - (p : ℂ)⁻¹ := by
  let : NeZero p := ⟨hp.ne'⟩
  let U := (univ : Finset (ZMod p)).filter (fun k => k ≠ 0)
  let F (k : ZMod p) := ZMod.stdAddChar (k * ((w : ZMod p)-(r : ZMod p)))
  have hMap :
      (∑ k ∈ Ico 1 p, Ex (((w : ℝ)-(r : ℝ))*((k : ℝ)/(p : ℝ)))) =
        ∑ k ∈ U, F k := by
    calc
      _ = ∑ k ∈ Ico 1 p, F (k : ZMod p) := by
        refine sum_congr rfl fun k _ => ?_
        have hEx : ((w : ℝ)-(r : ℝ))*((k : ℝ)/(p : ℝ)) =
            (((k : ℤ)*((w : ℤ)-(r : ℤ)) : ℤ) : ℝ) / (p : ℝ) := by push_cast; ring
        rw [hEx, ex_int_div_eq_stdAddChar]
        dsimp only [F]
        push_cast
        rfl
      _ = _ := sum_Ico_one_to_zmod_nonzero F
  have hSum : (∑ k : ZMod p, F k) = (p : ℂ) * (if Nat.ModEq p w r then 1 else 0) := by
    dsimp only [F]
    rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar p), ZMod.card]
    by_cases h : Nat.ModEq p w r <;> simp [sub_eq_zero, ZMod.natCast_eq_natCast_iff, h]
  have hSome : (univ : Finset (ZMod p)).filter (fun k => ¬k ≠ 0) = {0} := by ext k; simp
  have hSplit : (∑ k ∈ U, F k) + 1 = ∑ k : ZMod p, F k := by
    simpa only [U, hSome, sum_singleton, F, zero_mul, AddChar.map_zero_eq_one] using
      sum_filter_add_sum_filter_not (univ : Finset (ZMod p)) (fun k => k ≠ 0) F
  have hPos : (p : ℂ) ≠ 0 := by exact_mod_cast hp.ne'
  calc
    _ = (∑ k ∈ Ico 1 p, Ex (((w : ℝ)-(r : ℝ))*((k : ℝ)/(p : ℝ)))) / (p : ℂ) := by
      rw [sum_div]
      refine sum_congr rfl fun k _ => ?_
      have he : ((w : ℝ)-(r : ℝ))*((k : ℝ)/(p : ℝ)) =
          (-(r : ℝ))*((k : ℝ)/(p : ℝ)) + (w : ℝ)*((k : ℝ)/(p : ℝ)) := by ring
      rw [he, Ex_add]
      ring
    _ = _ := by
      rw [hMap, show (∑ k ∈ U, F k) = (p : ℂ) * (if Nat.ModEq p w r then 1 else 0) - 1 from
        eq_sub_of_add_eq (hSplit.trans hSum)]
      field_simp [hPos]

end GoldbachB13Mid

end
section

open Finset Conjectures.Goldbach.AnalyticLargeSieve_aux
open scoped Classical

namespace GoldbachB13Mid

def primeProductFrequency (p : ℕ) (t : (Σ _ : ℕ, ℕ)) (k : ℕ) : (Σ _ : ℕ, ℕ) :=
  ⟨p * t.1, (p * t.2 + t.1 * k) % (p * t.1)⟩

private theorem primeProductFrequency_coprime {p q a k : ℕ} (hp : p.Prime) (hq : 0 < q)
    (hqp : q < p) (hA : a.Coprime q) (hk : k ∈ Ico 1 p) :
    ((p*a + q*k) % (p*q)).Coprime (p*q) := by
  have hpq : p.Coprime q := hp.coprime_iff_not_dvd.mpr fun h =>
    hqp.not_ge (Nat.le_of_dvd hq h)
  have hpk : p.Coprime k := hp.coprime_iff_not_dvd.mpr fun h =>
    (mem_Ico.mp hk).2.not_ge (Nat.le_of_dvd (mem_Ico.mp hk).1 h)
  have hPC : p.Coprime (p*a + q*k) :=
    (Nat.coprime_mul_left_add_right p (q*k) a).mpr (Nat.coprime_mul_iff_right.mpr ⟨hpq, hpk⟩)
  have hQC : q.Coprime (p*a + q*k) :=
    (Nat.coprime_add_mul_left_right q (p*a) k).mpr (Nat.coprime_mul_iff_right.mpr ⟨hpq.symm, hA.symm⟩)
  have h := Nat.coprime_mul_iff_right.mpr ⟨hPC.symm, hQC.symm⟩
  change ((p*a + q*k) % (p*q)).gcd (p*q) = 1
  rw [← Nat.gcd_rec, Nat.gcd_comm]
  exact h.gcd_eq_one

theorem primeProductFrequency_mem {p q a k V : ℕ} (hp : p.Prime) (hq : 0 < q) (hqp : q < p)
    (hA : a.Coprime q) (hk : k ∈ Ico 1 p) (hV : p*q ≤ V) :
    primeProductFrequency p ⟨q, a⟩ k ∈ reducedFractionModes V := by
  refine mem_sigma.mpr ⟨mem_Icc.mpr ⟨Nat.mul_pos hp.pos hq, hV⟩, mem_filter.mpr ⟨?_, ?_⟩⟩
  · exact mem_range.mpr (Nat.mod_lt _ (Nat.mul_pos hp.pos hq))
  · exact primeProductFrequency_coprime hp hq hqp hA hk

set_option maxHeartbeats 1900000 in
theorem primeProductFrequency_eq_iff {p p' q q' a a' k k' D : ℕ}
    (hp : p.Prime) (hp' : p'.Prime) (hDp : D < p)
    (hq : q ∈ Icc 1 D) (hq' : q' ∈ Icc 1 D) (ha : a < q) (ha' : a' < q')
    (hk : k < p) (hk' : k' < p') :
    primeProductFrequency p ⟨q, a⟩ k = primeProductFrequency p' ⟨q', a'⟩ k' ↔
      p = p' ∧ q = q' ∧ a = a' ∧ k = k' := by
  constructor
  · intro he
    have hProd : p*q = p'*q' := congrArg Sigma.fst he
    have hPD : p ∣ p'*q' := hProd ▸ dvd_mul_right p q
    have hpEq : p = p' := by
      rcases hp.dvd_mul.mp hPD with h | h
      · exact (Nat.dvd_prime hp').mp h |>.resolve_left hp.ne_one
      · exact ((mem_Icc.mp hq').2.trans_lt hDp).not_ge (Nat.le_of_dvd (mem_Icc.mp hq').1 h) |>.elim
    subst p'
    have hqEq := Nat.eq_of_mul_eq_mul_left hp.pos hProd
    subst q'
    have hCo : p.Coprime q := hp.coprime_iff_not_dvd.mpr fun h =>
      ((mem_Icc.mp hq).2.trans_lt hDp).not_ge (Nat.le_of_dvd (mem_Icc.mp hq).1 h)
    have hM : Nat.ModEq (p*q) (p*a+q*k) (p*a'+q*k') := by
      exact congrArg (fun t : (Σ _ : ℕ, ℕ) => t.2) he
    have hZq (u : ℕ) : Nat.ModEq q (q*u) 0 := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right ..)
    have hZp (u : ℕ) : Nat.ModEq p (p*u) 0 := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right ..)
    have hLeft : Nat.ModEq q (p*a) (p*a') := by
      have hS := ((hZq k).add_left (p*a)).symm.trans
        ((hM.of_dvd (dvd_mul_left q p)).trans ((hZq k').add_left (p*a')))
      simpa only [Nat.add_zero] using hS
    have hRight : Nat.ModEq p (q*k) (q*k') := by
      have hS := ((hZp a).add_right (q*k)).symm.trans
        ((hM.of_dvd (dvd_mul_right p q)).trans ((hZp a').add_right (q*k')))
      simpa only [Nat.zero_add] using hS
    exact ⟨rfl, rfl, (hLeft.cancel_left_of_coprime hCo.symm.gcd_eq_one).eq_of_lt_of_lt ha ha',
      (hRight.cancel_left_of_coprime hCo.gcd_eq_one).eq_of_lt_of_lt hk hk'⟩
  · rintro ⟨rfl, rfl, rfl, rfl⟩
    rfl

theorem reducedFractionExponential_primeProductFrequency {p q : ℕ} (hp : 0 < p) (hq : 0 < q)
    (a k w : ℕ) :
    reducedFractionExponential (primeProductFrequency p ⟨q, a⟩ k) w =
      reducedFractionExponential ⟨q, a⟩ w * Ex ((w : ℝ)*((k : ℝ)/(p : ℝ))) := by
  let d := p*q
  let m := p*a+q*k
  have hpR : (p : ℝ) ≠ 0 := by exact_mod_cast hp.ne'
  have hqR : (q : ℝ) ≠ 0 := by exact_mod_cast hq.ne'
  have hdR : (d : ℝ) ≠ 0 := by
    change ((p*q : ℕ) : ℝ) ≠ 0
    exact_mod_cast (Nat.mul_pos hp hq).ne'
  have hmR : (m : ℝ) = (d : ℝ)*((m/d : ℕ) : ℝ) + ((m%d : ℕ) : ℝ) := by
    exact_mod_cast (Nat.div_add_mod m d).symm
  have hArg :
      (w : ℝ)*((a : ℝ)/(q : ℝ)) + (w : ℝ)*((k : ℝ)/(p : ℝ)) =
      (w : ℝ)*((↑(m%d : ℕ) : ℝ)/(d : ℝ)) + (↑(w*(m/d) : ℕ) : ℝ) := by
    calc
      _ = (w : ℝ)*((m : ℝ)/(d : ℝ)) := by dsimp only [m, d]; push_cast; field_simp [hpR, hqR]
      _ = _ := by rw [hmR]; push_cast; field_simp [hdR]; ring
  change Ex ((w : ℝ)*((↑(m%d : ℕ) : ℝ)/(d : ℝ))) =
    Ex ((w : ℝ)*((a : ℝ)/(q : ℝ))) * Ex ((w : ℝ)*((k : ℝ)/(p : ℝ)))
  rw [← Ex_add, hArg, Ex_add]
  have h : Ex ((w*(m/d) : ℕ) : ℝ) = 1 := by
    simpa only [Int.cast_natCast] using Ex_int ((w*(m/d) : ℕ) : ℤ)
  rw [h, mul_one]

end GoldbachB13Mid

end
section

open Finset Conjectures.Goldbach.AnalyticLargeSieve_aux
open scoped Classical

namespace GoldbachB13Mid

private theorem prime_linearCongruenceSolvable {p n j : ℕ} (hp : p.Prime) (hj : 0 < j) (hjp : j < p) :
    linearCongruenceSolvable n j p := by
  have hjNot : ¬p ∣ j := fun h => hjp.not_ge (Nat.le_of_dvd hj h)
  have h : ∃ r : ℕ, ∀ w : ℕ, Nat.ModEq p (w*j) n ↔ Nat.ModEq p w r :=
    primeLinearResidue_exists hp hjNot
  obtain ⟨r, hr⟩ := h
  exact ⟨r, (hr r).mpr (Nat.ModEq.refl _)⟩

private theorem primeLinearCongruenceRepresentative_neg_injOn {p n J : ℕ} [NeZero p]
    (hp : p.Prime) (hPN : ¬p ∣ n) (hJ : J < p) :
    Set.InjOn (fun j : ℕ => -(linearCongruenceRepresentative n j p : ZMod p))
      (Icc 1 J : Set ℕ) := by
  let : Fact p.Prime := ⟨hp⟩
  intro j hj k hk hEq
  have hjData := mem_Icc.mp hj
  have hkData := mem_Icc.mp hk
  have hXj := linearCongruenceRepresentative_spec
    (prime_linearCongruenceSolvable (n := n) hp hjData.1 (hjData.2.trans_lt hJ))
  have hXk := linearCongruenceRepresentative_spec
    (prime_linearCongruenceSolvable (n := n) hp hkData.1 (hkData.2.trans_lt hJ))
  have hjZ : (linearCongruenceRepresentative n j p : ZMod p) * (j : ZMod p) = (n : ZMod p) := by
    simpa only [Nat.cast_mul] using (ZMod.natCast_eq_natCast_iff _ _ _).mpr hXj
  have hkZ : (linearCongruenceRepresentative n k p : ZMod p) * (k : ZMod p) = (n : ZMod p) := by
    simpa only [Nat.cast_mul] using (ZMod.natCast_eq_natCast_iff _ _ _).mpr hXk
  have hrZ : (linearCongruenceRepresentative n j p : ZMod p) =
      (linearCongruenceRepresentative n k p : ZMod p) := neg_injective hEq
  have hh : (linearCongruenceRepresentative n j p : ZMod p) ≠ 0 := by
    intro h
    rw [h, zero_mul] at hjZ
    exact hPN ((ZMod.natCast_eq_zero_iff n p).mp hjZ.symm)
  rw [← hrZ] at hkZ
  exact ((ZMod.natCast_eq_natCast_iff _ _ _).mp (mul_left_cancel₀ hh (hjZ.trans hkZ.symm))).eq_of_lt_of_lt
    (hjData.2.trans_lt hJ) (hkData.2.trans_lt hJ)

noncomputable def primeShiftSpectralCoefficient (p n J : ℕ) (s : Finset ℕ)
    (weight : ℕ → ℂ) (t : (Σ _ : ℕ, ℕ)) (k : ℕ) : ℂ :=
  (∑ j ∈ Icc 1 J,
    trimmedDivisorWaveCoefficient j (s.filter (linearCongruenceSolvable n j)) weight
      (linearCongruenceRepresentative n j) t *
    Ex (-(linearCongruenceRepresentative n j p : ℝ)*((k : ℝ)/(p : ℝ)))) / (p : ℂ)

set_option maxHeartbeats 3500000 in
theorem sum_norm_primeShiftSpectralCoefficient_sq_le {p n J D : ℕ}
    (hp : p.Prime) (hPN : ¬p ∣ n) (hJ : J < p)
    (s : Finset ℕ) (hs : s ⊆ Icc 1 D) (weight : ℕ → ℂ) {A H T : ℝ}
    (hA : 0 ≤ A) (hW : ∀ d ∈ s, ‖weight d‖ ≤ A)
    (hH : (∑ k ∈ Icc 1 D, (k : ℝ)⁻¹) ≤ H)
    (hT : ∀ j ∈ Icc 1 J, (j.divisors.card : ℝ) ≤ T) :
    (∑ t ∈ reducedFractionModes D, ∑ k ∈ Ico 1 p, ‖primeShiftSpectralCoefficient p n J s weight t k‖^2) ≤
      (p : ℝ)⁻¹ * ((J : ℝ) * A^2 * T^2 * H^3) := by
  let : NeZero p := ⟨hp.ne_zero⟩
  let C (j : ℕ) (t : (Σ _ : ℕ, ℕ)) := trimmedDivisorWaveCoefficient j
    (s.filter (linearCongruenceSolvable n j)) weight (linearCongruenceRepresentative n j) t
  let r (j : ℕ) : ZMod p := -(linearCongruenceRepresentative n j p : ZMod p)
  have hEq (j k : ℕ) : Ex (-(linearCongruenceRepresentative n j p : ℝ)*((k : ℝ)/(p : ℝ))) =
      ZMod.stdAddChar ((k : ZMod p) * r j) := by
    have hR : -(linearCongruenceRepresentative n j p : ℝ)*((k : ℝ)/(p : ℝ)) =
        (((k : ℤ) * -(linearCongruenceRepresentative n j p : ℤ) : ℤ) : ℝ) / (p : ℝ) := by push_cast; ring
    rw [hR, ex_int_div_eq_stdAddChar]
    dsimp only [r]
    push_cast
    rfl
  have hEach (t : (Σ _ : ℕ, ℕ)) :
      (∑ k ∈ Ico 1 p, ‖primeShiftSpectralCoefficient p n J s weight t k‖^2) ≤
        (p : ℝ)⁻¹ * ∑ j ∈ Icc 1 J, ‖C j t‖^2 := by
    let F (k : ZMod p) := ‖(∑ j ∈ Icc 1 J, C j t * ZMod.stdAddChar (k * r j)) / (p : ℂ)‖^2
    calc
      _ = ∑ k ∈ Ico 1 p, F (k : ZMod p) := by simp only [primeShiftSpectralCoefficient, hEq, F, C]
      _ = ∑ k ∈ (univ : Finset (ZMod p)).filter (fun k => k ≠ 0), F k := sum_Ico_one_to_zmod_nonzero F
      _ ≤ _ := centered_residue_spectrum_energy _ r
        (primeLinearCongruenceRepresentative_neg_injOn hp hPN hJ) (fun j => C j t)
  have hH0 : 0 ≤ H := (sum_nonneg fun _ _ => by positivity).trans hH
  calc
    _ ≤ ∑ t ∈ reducedFractionModes D, (p : ℝ)⁻¹ * ∑ j ∈ Icc 1 J, ‖C j t‖^2 :=
      sum_le_sum fun t _ => hEach t
    _ = (p : ℝ)⁻¹ * ∑ j ∈ Icc 1 J, ∑ t ∈ reducedFractionModes D, ‖C j t‖^2 := by
      rw [← mul_sum, sum_comm]
    _ ≤ (p : ℝ)⁻¹ * ∑ _j ∈ Icc 1 J, A^2*T^2*H^3 := by
      refine mul_le_mul_of_nonneg_left (sum_le_sum fun j hj => ?_) (by positivity)
      have h1 : (∑ t ∈ reducedFractionModes D, ‖C j t‖^2) ≤
          A^2 * (j.divisors.card : ℝ)^2 * H^3 :=
        sum_norm_trimmedDivisorWaveCoefficient_sq_le (mem_Icc.mp hj).1
          ((filter_subset _ _).trans hs) weight (linearCongruenceRepresentative n j)
          hA (fun d hd => hW d (mem_filter.mp hd).1) hH
      have hSq := pow_le_pow_left₀ (Nat.cast_nonneg _ : (0 : ℝ) ≤ (j.divisors.card : ℝ)) (hT j hj) 2
      exact h1.trans (mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left hSq (sq_nonneg A)) (pow_nonneg hH0 _))
    _ = _ := by rw [sum_const, Nat.card_Icc, Nat.add_sub_cancel, nsmul_eq_mul]; ring

set_option maxHeartbeats 4200000 in
theorem primeShiftSpectralCoefficient_wave_eq {p n J D w : ℕ}
    (hp : p.Prime) (hJ : J < p) (hN : w*J ≤ n)
    (s : Finset ℕ) (hs : s ⊆ Icc 1 D) (weight : ℕ → ℂ) :
    (∑ t ∈ reducedFractionModes D, ∑ k ∈ Ico 1 p, primeShiftSpectralCoefficient p n J s weight t k *
      (reducedFractionExponential t w * Ex ((w : ℝ)*((k : ℝ)/(p : ℝ))))) =
      ∑ d ∈ s, weight d * ∑ j ∈ Icc 1 J, primeDivisorReciprocalKernel p d (n-w*j) := by
  let C (j : ℕ) (t : (Σ _ : ℕ, ℕ)) := trimmedDivisorWaveCoefficient j
    (s.filter (linearCongruenceSolvable n j)) weight (linearCongruenceRepresentative n j) t *
      reducedFractionExponential t w
  let F (j k : ℕ) := (Ex (-(linearCongruenceRepresentative n j p : ℝ)*((k : ℝ)/(p : ℝ))) /
      (p : ℂ)) * Ex ((w : ℝ)*((k : ℝ)/(p : ℝ)))
  let J' := Icc 1 J
  let K := Ico 1 p
  let T := reducedFractionModes D
  have hw (j : ℕ) (hj : j ∈ J') : w*j ≤ n := (Nat.mul_le_mul_left w (mem_Icc.mp hj).2).trans hN
  have hC (j : ℕ) (hj : j ∈ J') :
      (∑ t ∈ T, C j t) = ∑ d ∈ s, weight d * (if d ∣ n-w*j then 1 else 0) :=
    sum_trimmedDivisorWaveCoefficient_eq_divisorSum (hw j hj) hs weight
  have hF (j : ℕ) (hj : j ∈ J') :
      (∑ k ∈ K, F j k) = (if p ∣ n-w*j then 1 else 0) - (p : ℂ)⁻¹ := by
    have hjData := mem_Icc.mp hj
    have hjLt := hjData.2.trans_lt hJ
    have hNo : ¬p ∣ j := fun h => hjLt.not_ge (Nat.le_of_dvd hjData.1 h)
    have hG : p.gcd j = 1 := (hp.coprime_iff_not_dvd.mpr hNo).gcd_eq_one
    have hSolv := prime_linearCongruenceSolvable (n := n) hp hjData.1 hjLt
    have hEq : Nat.ModEq p w (linearCongruenceRepresentative n j p) ↔ p ∣ n-w*j := by
      rw [← Nat.modEq_iff_dvd' (hw j hj), linearCongruence_eq_trimmedModulus hp.pos hSolv, hG, Nat.div_one]
    dsimp only [K, F]
    rw [sum_centeredPrimeModes_projector hp.pos]
    simp only [hEq]
  calc
    _ = ∑ t ∈ T, ∑ k ∈ K, ∑ j ∈ J', C j t * F j k := by
      refine sum_congr rfl fun t _ => sum_congr rfl fun k _ => ?_
      simp only [primeShiftSpectralCoefficient, div_eq_mul_inv, sum_mul]
      refine sum_congr rfl fun j _ => ?_
      unfold C F
      ring
    _ = ∑ t ∈ T, ∑ j ∈ J', ∑ k ∈ K, C j t * F j k :=
      sum_congr rfl fun _ _ => sum_comm
    _ = ∑ j ∈ J', (∑ t ∈ T, C j t) * (∑ k ∈ K, F j k) := by
      rw [sum_comm]
      refine sum_congr rfl fun j _ => ?_
      rw [sum_mul]
      exact sum_congr rfl fun t _ => (mul_sum ..).symm
    _ = ∑ j ∈ J', ∑ d ∈ s, weight d * primeDivisorReciprocalKernel p d (n-w*j) := by
      refine sum_congr rfl fun j hj => ?_
      rw [hC j hj, hF j hj, sum_mul]
      refine sum_congr rfl fun d _ => ?_
      by_cases h : d ∣ n-w*j <;> simp [primeDivisorReciprocalKernel, h]
    _ = _ := by
      rw [sum_comm]
      exact sum_congr rfl fun d _ => (mul_sum ..).symm

end GoldbachB13Mid

end
section

open Finset Conjectures.Goldbach.AnalyticLargeSieve_aux
open scoped Classical

namespace GoldbachB13Mid

set_option maxHeartbeats 3200000 in
theorem norm_weighted_reducedFractionImageExpansion_sq_le {ι : Type*} [DecidableEq ι]
    (M N V : ℕ) (S : Finset ι) (f : ι → (Σ _ : ℕ, ℕ))
    (hSub : S.image f ⊆ reducedFractionModes V) (hInj : Set.InjOn f (S : Set ι))
    (z : ℕ → ℂ) (c : ι → ℂ) :
    ‖∑ w ∈ Ico M (M+N), z w * ∑ x ∈ S, c x * reducedFractionExponential (f x) w‖^2 ≤
      (∑ x ∈ S, ‖c x‖^2) * ((Real.pi * (N : ℝ) + (V : ℝ)^2) * ∑ w ∈ Ico M (M+N), ‖z w‖^2) := by
  let C (t : (Σ _ : ℕ, ℕ)) := ∑ x ∈ S.filter (fun x => f x = t), c x
  have hC (x : ι) (hx : x ∈ S) : C (f x) = c x := by
    unfold C
    refine sum_eq_single_of_mem x (mem_filter.mpr ⟨hx, rfl⟩) ?_
    intro y hy h
    exact (h (hInj (mem_filter.mp hy).1 hx (mem_filter.mp hy).2)).elim
  have hC0 (t : (Σ _ : ℕ, ℕ)) (ht : t ∉ S.image f) : C t = 0 := by
    unfold C
    refine sum_eq_zero fun x hx => ?_
    exact (ht (mem_image.mpr ⟨x, (mem_filter.mp hx).1, (mem_filter.mp hx).2⟩)).elim
  have hWave (w : ℕ) :
      (∑ t ∈ reducedFractionModes V, C t * reducedFractionExponential t w) =
        ∑ x ∈ S, c x * reducedFractionExponential (f x) w := by
    rw [← sum_subset hSub (fun t _ ht => by rw [hC0 t ht, zero_mul]), sum_image hInj]
    exact sum_congr rfl fun x hx => by rw [hC x hx]
  have hEnergy : (∑ t ∈ reducedFractionModes V, ‖C t‖^2) = ∑ x ∈ S, ‖c x‖^2 := by
    rw [← sum_subset hSub (fun t _ ht => by rw [hC0 t ht, norm_zero, zero_pow (by decide : 2 ≠ 0)]),
      sum_image hInj]
    exact sum_congr rfl fun x hx => by rw [hC x hx]
  simpa only [hWave, hEnergy] using norm_weighted_reducedFractionExpansion_sq_le M N V z C

set_option maxHeartbeats 5400000 in
theorem norm_primeShiftLargeSieve_sum_sq_le {n J M N D V : ℕ}
    (P : Finset ℕ) (s : ℕ → Finset ℕ) (weight : ℕ → ℕ → ℂ) (z : ℕ → ℂ)
    (hP : ∀ p ∈ P, p.Prime ∧ ¬p ∣ n ∧ max D J < p)
    (hS : ∀ p ∈ P, s p ⊆ Icc 1 (min D (V/p)))
    (hW : ∀ w ∈ Ico M (M+N), z w ≠ 0 → w*J ≤ n)
    {A H T L : ℝ} (hA : 0 ≤ A) (hWeight : ∀ p ∈ P, ∀ d ∈ s p, ‖weight p d‖ ≤ A)
    (hH : (∑ q ∈ Icc 1 D, (q : ℝ)⁻¹) ≤ H) (hL : (∑ p ∈ P, (p : ℝ)⁻¹) ≤ L)
    (hT : ∀ j ∈ Icc 1 J, (j.divisors.card : ℝ) ≤ T) :
    ‖∑ w ∈ Ico M (M+N), z w * ∑ p ∈ P, ∑ d ∈ s p,
      weight p d * ∑ j ∈ Icc 1 J, primeDivisorReciprocalKernel p d (n-w*j)‖^2 ≤
      ((J : ℝ) * A^2 * T^2 * H^3 * L) *
        ((Real.pi * (N : ℝ) + (V : ℝ)^2) * ∑ w ∈ Ico M (M+N), ‖z w‖^2) := by
  let Q (p : ℕ) := min D (V/p)
  let K (p : ℕ) := reducedFractionModes (Q p) ×ˢ Ico 1 p
  let S := P.sigma K
  let f (x : (Σ _ : ℕ, (Σ _ : ℕ, ℕ) × ℕ)) := primeProductFrequency x.1 x.2.1 x.2.2
  let c (x : (Σ _ : ℕ, (Σ _ : ℕ, ℕ) × ℕ)) :=
    primeShiftSpectralCoefficient x.1 n J (s x.1) (weight x.1) x.2.1 x.2.2
  let W := Ico M (M+N)
  have hQ (p : ℕ) : Q p ≤ D := min_le_left _ _
  have hTdata {p : ℕ} {t : (Σ _ : ℕ, ℕ)} (ht : t ∈ reducedFractionModes (Q p)) :
      t.1 ∈ Icc 1 (Q p) ∧ t.2 < t.1 ∧ t.2.Coprime t.1 := by
    obtain ⟨hQ, hA⟩ := mem_sigma.mp ht
    exact ⟨hQ, mem_range.mp (mem_filter.mp hA).1, (mem_filter.mp hA).2⟩
  have hTD {p : ℕ} {t : (Σ _ : ℕ, ℕ)} (ht : t ∈ reducedFractionModes (Q p)) : t.1 ∈ Icc 1 D :=
    mem_Icc.mpr ⟨(mem_Icc.mp (hTdata ht).1).1, (mem_Icc.mp (hTdata ht).1).2.trans (hQ p)⟩
  have hSub : S.image f ⊆ reducedFractionModes V := by
    intro t ht
    obtain ⟨⟨p, ⟨⟨q, a⟩, k⟩⟩, hx, rfl⟩ := mem_image.mp ht
    obtain ⟨hp, hxK⟩ := mem_sigma.mp hx
    obtain ⟨ht, hk⟩ := mem_product.mp hxK
    have hpData := hP p hp
    have htData := hTdata ht
    have hV : p*q ≤ V := by
      rw [Nat.mul_comm]
      apply (Nat.le_div_iff_mul_le hpData.1.pos).mp
      exact (mem_Icc.mp htData.1).2.trans (min_le_right _ _)
    exact primeProductFrequency_mem hpData.1 (mem_Icc.mp htData.1).1
      ((mem_Icc.mp (hTD ht)).2.trans_lt ((le_max_left ..).trans_lt hpData.2.2)) htData.2.2 hk hV
  have hInj : Set.InjOn f (S : Set (Σ _ : ℕ, (Σ _ : ℕ, ℕ) × ℕ)) := by
    rintro ⟨p, ⟨⟨q, a⟩, k⟩⟩ hx ⟨p', ⟨⟨q', a'⟩, k'⟩⟩ hy he
    obtain ⟨hp, hxK⟩ := mem_sigma.mp hx
    obtain ⟨ht, hk⟩ := mem_product.mp hxK
    obtain ⟨hp', hyK⟩ := mem_sigma.mp hy
    obtain ⟨ht', hk'⟩ := mem_product.mp hyK
    obtain ⟨rfl, rfl, rfl, rfl⟩ := (primeProductFrequency_eq_iff (hP p hp).1 (hP p' hp').1
      ((le_max_left ..).trans_lt (hP p hp).2.2) (hTD ht) (hTD ht')
      (hTdata ht).2.1 (hTdata ht').2.1 (mem_Ico.mp hk).2 (mem_Ico.mp hk').2).mp he
    rfl
  have hFlatten {F : Type} [AddCommMonoid F] (b : ℕ → (Σ _ : ℕ, ℕ) → ℕ → F) :
      (∑ x ∈ S, b x.1 x.2.1 x.2.2) =
        ∑ p ∈ P, ∑ t ∈ reducedFractionModes (Q p), ∑ k ∈ Ico 1 p, b p t k := by
    calc
      _ = ∑ p ∈ P, ∑ x ∈ K p, b p x.1 x.2 :=
        (sum_sigma' P K (fun p x => b p x.1 x.2)).symm
      _ = _ := by simp only [K, sum_product]
  have hWave (w : ℕ) (hN : w*J ≤ n) :
      (∑ x ∈ S, c x * reducedFractionExponential (f x) w) =
        ∑ p ∈ P, ∑ d ∈ s p, weight p d * ∑ j ∈ Icc 1 J, primeDivisorReciprocalKernel p d (n-w*j) := by
    dsimp only [c, f]
    rw [hFlatten (fun p t k => primeShiftSpectralCoefficient p n J (s p) (weight p) t k *
      reducedFractionExponential (primeProductFrequency p t k) w)]
    refine sum_congr rfl fun p hp => ?_
    rw [← primeShiftSpectralCoefficient_wave_eq (hP p hp).1
      ((le_max_right ..).trans_lt (hP p hp).2.2) hN (s p) (hS p hp) (weight p)]
    refine sum_congr rfl fun t ht => sum_congr rfl fun k _ => ?_
    obtain ⟨q, a⟩ := t
    rw [reducedFractionExponential_primeProductFrequency (hP p hp).1.pos (mem_Icc.mp (hTdata ht).1).1]
  have hH0 : 0 ≤ H := (sum_nonneg fun _ _ => by positivity).trans hH
  have hEnergy : (∑ x ∈ S, ‖c x‖^2) ≤ (J : ℝ) * A^2 * T^2 * H^3 * L := by
    dsimp only [c]
    rw [hFlatten (fun p t k => ‖primeShiftSpectralCoefficient p n J (s p) (weight p) t k‖^2)]
    calc
      _ ≤ ∑ p ∈ P, (p : ℝ)⁻¹ * ((J : ℝ) * A^2 * T^2 * H^3) := by
        refine sum_le_sum fun p hp => ?_
        have hHq : (∑ q ∈ Icc 1 (Q p), (q : ℝ)⁻¹) ≤ H :=
          (sum_le_sum_of_subset_of_nonneg (Icc_subset_Icc_right (hQ p)) fun _ _ _ => by positivity).trans hH
        exact sum_norm_primeShiftSpectralCoefficient_sq_le (hP p hp).1 (hP p hp).2.1
          ((le_max_right ..).trans_lt (hP p hp).2.2) (s p) (hS p hp) (weight p)
          hA (hWeight p hp) hHq hT
      _ = ((∑ p ∈ P, (p : ℝ)⁻¹)) * ((J : ℝ)*A^2*T^2*H^3) := by rw [sum_mul]
      _ ≤ _ := by
        rw [mul_comm _ L]
        exact mul_le_mul_of_nonneg_right hL (by positivity)
  have hEq :
      (∑ w ∈ W, z w * ∑ x ∈ S, c x * reducedFractionExponential (f x) w) =
      ∑ w ∈ W, z w * ∑ p ∈ P, ∑ d ∈ s p, weight p d * ∑ j ∈ Icc 1 J,
        primeDivisorReciprocalKernel p d (n-w*j) := by
    refine sum_congr rfl fun w hw => ?_
    by_cases hz : z w = 0
    · simp only [hz, zero_mul]
    · rw [hWave w (hW w hw hz)]
  have h := norm_weighted_reducedFractionImageExpansion_sq_le M N V S f hSub hInj z c
  rw [hEq] at h
  exact h.trans (mul_le_mul_of_nonneg_right hEnergy (by positivity))

end GoldbachB13Mid

end

section

open Finset
open scoped Classical

namespace GoldbachB13Mid

set_option maxHeartbeats 3800000 in
theorem norm_longPrimeShiftPrefixDispersion_sq_le {n J M N V : ℕ} (hn : 1 ≤ n)
    {s : Finset (ℕ × ℕ)} (hs : s ⊆ largeStepItems n)
    (hV : ∀ i ∈ s, itemStep i ≤ V) (hJ : ∀ i ∈ s, J < i.1) (z : ℕ → ℂ)
    (hz : ∀ w ∈ Ico M (M+N), z w ≠ 0 → w*J ≤ n)
    {T : ℝ} (hDiv : ∀ j ∈ Icc 1 J, (j.divisors.card : ℝ) ≤ T) :
    ‖∑ w ∈ Ico M (M+N), z w * ∑ i ∈ s,
      itemCoefficient i * ∑ j ∈ Icc 1 J, primeDivisorReciprocalKernel i.1 i.2 (n-w*j)‖^2 ≤
      ((J : ℝ) * T^2 * (B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.logBudget n)^6) *
        ((Real.pi * (N : ℝ) + (V : ℝ)^2) * ∑ w ∈ Ico M (M+N), ‖z w‖^2) := by
  let U := B13BilateralVaughanReductionProof.DyadicMixedB4Scale.cutoffU n
  let L := B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.logBudget n
  let P := s.image Prod.fst
  let B (p : ℕ) := s.filter (fun i => i.1 = p)
  let S (p : ℕ) := (B p).image Prod.snd
  let weight (p d : ℕ) := itemCoefficient (p, d)
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hnP : (0 : ℝ) < n := zero_lt_one.trans_le hnR
  have hL : 0 ≤ L := zero_le_one.trans (B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.one_le_logBudget n)
  have hP (p : ℕ) (hp : p ∈ P) : p.Prime ∧ ¬p ∣ n ∧ max U J < p := by
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hp
    have h := largeStepItem_data (hs hi)
    exact ⟨h.1.2.2.1, h.1.2.2.2, max_lt
      ((floorPow_mono hn (by norm_num : (1 / 16 : ℝ) ≤ 111 / 256)).trans_lt h.1.1)
      (hJ i hi)⟩
  have hPair (p d : ℕ) (hd : d ∈ S p) : (p,d) ∈ s := by
    obtain ⟨⟨b, d⟩, hi, rfl⟩ := mem_image.mp hd
    obtain ⟨hi, hP⟩ := mem_filter.mp hi
    change b = p at hP
    subst b
    exact hi
  have hS (p : ℕ) (_hp : p ∈ P) : S p ⊆ Icc 1 (min U (V/p)) := by
    intro d hd
    have hi := hPair p d hd
    have hD := largeStepItem_data (hs hi)
    have hVp : d ≤ V/p := (Nat.le_div_iff_mul_le hD.1.2.2.1.pos).mpr (hV (p,d) hi)
    exact mem_Icc.mpr ⟨hD.2.1, le_min hD.2.2 hVp⟩
  have hD (Q : Finset ℕ) (hQ : Q ⊆ Icc 1 n) :
      (∑ q ∈ Q, (q : ℝ)⁻¹) ≤ L := by
    refine (sum_le_sum_of_subset_of_nonneg hQ fun _ _ _ => by positivity).trans ?_
    exact (sum_inv_Icc_le n).trans (add_le_add le_rfl (Real.log_le_log hnP (by linarith : (n : ℝ) ≤ n + 2)))
  have hUN : U ≤ n := Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num))
  have hPU : P ⊆ Icc 1 n := by
    intro p hp
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hp
    have h := (largeStepItem_data (hs hi)).1
    exact mem_Icc.mpr ⟨h.2.2.1.one_le,
      h.2.1.trans (Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num)))⟩
  have hGroup (w : ℕ) :
      (∑ i ∈ s, itemCoefficient i * ∑ j ∈ Icc 1 J, primeDivisorReciprocalKernel i.1 i.2 (n - w*j)) =
        ∑ p ∈ P, ∑ d ∈ S p, weight p d * ∑ j ∈ Icc 1 J, primeDivisorReciprocalKernel p d (n - w*j) := by
    let F (i : ℕ × ℕ) := itemCoefficient i * ∑ j ∈ Icc 1 J, primeDivisorReciprocalKernel i.1 i.2 (n - w*j)
    have hMap (i : ℕ × ℕ) (hi : i ∈ s) : i.1 ∈ P := mem_image.mpr ⟨i, hi, rfl⟩
    change (∑ i ∈ s, F i) = ∑ p ∈ P, ∑ d ∈ S p, F (p,d)
    rw [← sum_fiberwise_of_maps_to hMap F]
    refine sum_congr rfl fun p _ => ?_
    have hInj : Set.InjOn (Prod.snd : ℕ × ℕ → ℕ) (B p : Set (ℕ × ℕ)) := by
      intro i hi k hk he
      exact Prod.ext ((mem_filter.mp hi).2.trans (mem_filter.mp hk).2.symm) he
    dsimp only [S]
    rw [sum_image hInj]
    exact sum_congr rfl fun i hi => congrArg F (Prod.ext ((mem_filter.mp hi).2) rfl)
  have h :=
    norm_primeShiftLargeSieve_sum_sq_le P S weight z hP hS hz hL
      (fun p _ d hd => norm_itemCoefficient_le hn (hs (hPair p d hd)))
      (hD (Icc 1 U) (Icc_subset_Icc_right hUN)) (hD P hPU) hDiv
  simp only [hGroup]
  refine h.trans_eq ?_
  change ((J : ℝ)*L^2*T^2*L^3*L) * _ = ((J : ℝ)*T^2*L^6) * _
  ring

end GoldbachB13Mid

end
