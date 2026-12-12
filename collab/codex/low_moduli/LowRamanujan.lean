import LowFrequency

/-! Remove the congruence representatives by a change of unit after
dividing x and v by their gcd. The resulting finite sum is real. -/

noncomputable section
open Finset ArithmeticFunction B13BilateralVaughanReductionProof
open DyadicMixedB4ArcCenters DyadicMixedB4Ramanujan DyadicMixedB4RamanujanUnits
open Conjectures.Goldbach.AnalyticLargeSieve_aux
open scoped Classical ArithmeticFunction.Moebius
namespace GoldbachB13Mid.Low

theorem solvable_iff {v n x : ℕ} (hv : 0 < v) :
    linearCongruenceSolvable n x v ↔ v.gcd x ∣ n := by
  let g := v.gcd x
  let m := v / g
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hv
  have hx : g ∣ x := Nat.gcd_dvd_right ..
  have hd : g ∣ v := Nat.gcd_dvd_left ..
  constructor
  · rintro ⟨r,hr⟩
    exact (hr.dvd_iff hd).mp (dvd_mul_of_dvd_right hx r)
  intro h
  have hm : 0 < m := Nat.div_pos (Nat.le_of_dvd hv hd) hg
  let : NeZero m := ⟨hm.ne'⟩
  have hc : (x/g).Coprime m := (Nat.coprime_div_gcd_div_gcd hg).symm
  let u := ZMod.unitOfCoprime (x/g) hc
  let r : ZMod m := ((n/g : ℕ) : ZMod m) * ↑u⁻¹
  have hr : Nat.ModEq m (r.val * (x/g)) (n/g) := by
    rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_mul, ZMod.natCast_zmod_val]
    change ((↑(n/g : ℕ) : ZMod m) * ↑u⁻¹) * ↑u = _
    rw [mul_assoc, Units.inv_mul, mul_one]
  have hl := hr.mul_right' g
  rw [Nat.div_mul_cancel hd, Nat.mul_assoc, Nat.div_mul_cancel hx, Nat.div_mul_cancel h] at hl
  exact ⟨r.val, hl⟩

set_option maxHeartbeats 1200000 in
theorem ram_unit {q : ℕ} [NeZero q] (hq : 1 < q) (k z : ℤ) (u : (ZMod q)ˣ)
    (he : (z : ZMod q) = (k : ZMod q) * ↑u) : ramanujan q k = ramanujan q z := by
  let : Fintype (ZMod q)ˣ := DyadicMixedB4RamanujanUnits.unitFintype q
  rw [ramanujan_as_unit_sum hq, ramanujan_as_unit_sum hq]
  symm
  refine Fintype.sum_equiv (Equiv.mulLeft u)
    (fun a => ZMod.stdAddChar ((z : ZMod q) * (a : ZMod q)))
    (fun a => ZMod.stdAddChar ((k : ZMod q) * (a : ZMod q))) fun a => ?_
  have hmul : (Equiv.mulLeft u) a = u*a := rfl
  rw [he, hmul, Units.val_mul, mul_assoc]

theorem ram_difference {v x y n r q : ℕ} [NeZero q] (hq : 1 < q)
    (hv : 0 < v) (hxy : x*y ≤ n) (hr : Nat.ModEq v (r*x) n) (hqv : q ∣ v / v.gcd x) :
    ramanujan q ((y : ℤ)-r) = ramanujan q (↑((n-x*y)/v.gcd x : ℕ) : ℤ) := by
  let g := v.gcd x
  let m := v/g
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hv
  have hx : g ∣ x := Nat.gcd_dvd_right ..
  have hd : g ∣ v := Nat.gcd_dvd_left ..
  have hn : g ∣ n := (hr.dvd_iff hd).mp (dvd_mul_of_dvd_right hx r)
  have hR : Nat.ModEq m (r*(x/g)) (n/g) := by
    apply Nat.ModEq.mul_right_cancel' hg.ne'
    unfold m
    rw [Nat.div_mul_cancel hd, Nat.mul_assoc, Nat.div_mul_cancel hx, Nat.div_mul_cancel hn]
    exact hr
  have hc : (x/g).Coprime q := (Nat.coprime_div_gcd_div_gcd hg).symm.of_dvd_right hqv
  have hZ : (n-x*y)/g + (x/g)*y = n/g := by
    apply Nat.eq_of_mul_eq_mul_right hg
    rw [Nat.add_mul, Nat.div_mul_cancel (Nat.dvd_sub hn (dvd_mul_of_dvd_left hx y)),
      Nat.div_mul_cancel hn, Nat.mul_right_comm (x/g), Nat.div_mul_cancel hx, Nat.sub_add_cancel hxy]
  have h₁ := (ZMod.natCast_eq_natCast_iff _ _ q).mpr (hR.of_dvd hqv)
  have h₂ := congrArg (fun a : ℕ => (a : ZMod q)) hZ
  simp only [Nat.cast_add, Nat.cast_mul] at h₁ h₂
  apply ram_unit hq _ _ (-(ZMod.unitOfCoprime (x/g) hc))
  simp only [Int.cast_natCast, Int.cast_sub, Units.val_neg, ZMod.coe_unitOfCoprime]
  rw [← h₁] at h₂
  rw [eq_sub_of_add_eq h₂]
  ring

/-- The Ramanujan sum in natural-number divisor form. -/
def divisorRam (q z : ℕ) : ℝ :=
  ∑ e ∈ q.divisors, (μ e : ℝ) * if q/e ∣ z then ((q/e : ℕ) : ℝ) else 0

theorem ram_real {q : ℕ} [NeZero q] (hq : 1 < q) (z : ℕ) :
    ramanujan q (z : ℤ) = (divisorRam q z : ℂ) := by
  rw [ramanujan_moebius hq, divisorRam, Complex.ofReal_sum]
  refine sum_congr rfl fun e _ => ?_
  split_ifs <;> simp [DyadicMixedB4MoebiusGauss.moebiusComplex]

theorem active_numerators {n x y q : ℕ} (hxy : x*y ≤ n) (hq0 : 0 < q)
    {i : Item} (hi : i ∈ largeStepItems n) (ha : active n x q i) :
    (∑ a ∈ numerators q, piece n x i ⟨q,a⟩ * reducedFractionExponential ⟨q,a⟩ y) =
      (modulus x i : ℂ)⁻¹ * (divisorRam q ((n-x*y)/(itemStep i).gcd x) : ℂ) := by
  let : NeZero q := ⟨hq0.ne'⟩
  have hq : 1 < q := (largeStepItem_data hi).1.2.2.1.one_lt.trans_le
    (Nat.le_of_dvd hq0 ha.2.2.2)
  have hr := ram_difference hq (largeStepItem_positive hi) hxy (rep_spec ha.2.1) ha.2.2.1
  rw [← ram_real hq, ← hr, ramanujan, numSet_eq_coprime_filter hq, mul_sum]
  refine sum_congr rfl fun a _ => ?_
  rw [piece, ite_eq_left ha, reducedFractionExponential, mul_assoc, ← Ex_add]
  change (modulus x i : ℂ)⁻¹ *
    Ex (-(rep n x i : ℝ) * ((a : ℝ)/q) + (y : ℝ) * ((a : ℝ)/q)) =
      (modulus x i : ℂ)⁻¹ * Ex ((((y:ℤ) - (rep n x i : ℤ) : ℤ) : ℝ) * ((a : ℝ)/q))
  push_cast
  congr 2
  ring

def highDivisors (D x : ℕ) (i : Item) : Finset ℕ :=
  (modulus x i).divisors.filter fun q => D < q ∧ i.1 ∣ q

/-- A real kernel, including the unsolvable columns, with no selected residues. -/
def arithmeticKernel (n D x : ℕ) (i : Item) (y : ℕ) : ℝ :=
  if (itemStep i).gcd x ∣ n then
    (modulus x i : ℝ)⁻¹ * ∑ q ∈ highDivisors D x i, divisorRam q ((n-x*y)/(itemStep i).gcd x)
  else 0

theorem active_divisors {n x : ℕ} (hn : 1 ≤ n) {i : Item} (hi : i ∈ largeStepItems n)
    (hg : (itemStep i).gcd x ∣ n) (D : ℕ) :
    ((Icc 1 n).filter fun q => D < q ∧ active n x q i) = highDivisors D x i := by
  have hv := largeStepItem_positive hi
  have hsol := (solvable_iff hv).mpr hg
  have hbx : ¬i.1 ∣ x := fun h => (largeStepItem_data hi).1.2.2.2
    ((Nat.dvd_gcd (dvd_mul_left i.1 i.2) h).trans hg)
  have hm : 0 < modulus x i :=
    Nat.div_pos (Nat.le_of_dvd hv (Nat.gcd_dvd_left ..)) (Nat.gcd_pos_of_pos_left _ hv)
  have hmn : modulus x i ≤ n := (Nat.div_le_self ..).trans (step_le_n hn hi)
  apply Finset.ext
  intro q
  rw [mem_filter, mem_Icc, highDivisors, mem_filter, Nat.mem_divisors]
  unfold active
  exact ⟨fun h => ⟨⟨h.2.2.2.2.1, hm.ne'⟩,h.2.1,h.2.2.2.2.2⟩,
    fun h => ⟨⟨(Nat.zero_le _).trans_lt h.2.1, (Nat.le_of_dvd hm h.1.1).trans hmn⟩,
      h.2.1,hbx,hsol,h.1.1,h.2.2⟩⟩

theorem highWave_arithmetic {n x y : ℕ} (hn : 1 ≤ n) (hxy : x*y ≤ n)
    {i : Item} (hi : i ∈ largeStepItems n) (D : ℕ) :
    highWave n D x i y = (arithmeticKernel n D x i y : ℂ) := by
  let Q := (Icc 1 n).filter fun q => D < q ∧ active n x q i
  have he : highWave n D x i y =
      ∑ q ∈ Q, ∑ a ∈ numerators q, piece n x i ⟨q,a⟩ * reducedFractionExponential ⟨q,a⟩ y := by
    rw [highWave, sum_filter, reducedFractionModes, sum_sigma]
    unfold Q
    rw [sum_filter]
    refine sum_congr rfl fun q _ => ?_
    by_cases h : D < q ∧ active n x q i
    · simp only [h, true_and, ↓reduceIte, numerators]
    · simp only [h, ↓reduceIte, sum_const_zero]
  rw [he, arithmeticKernel]
  by_cases hg : (itemStep i).gcd x ∣ n
  · rw [ite_eq_left hg, Complex.ofReal_mul, Complex.ofReal_inv, Complex.ofReal_natCast,
      Complex.ofReal_sum, mul_sum, ← active_divisors hn hi hg]
    exact sum_congr rfl fun q hq =>
      active_numerators hxy (mem_Icc.mp (mem_filter.mp hq).1).1 hi (mem_filter.mp hq).2.2
  · have hQ : Q = ∅ := by
      apply eq_empty_iff_forall_notMem.mpr
      exact fun _ h => hg ((solvable_iff (largeStepItem_positive hi)).mp (mem_filter.mp h).2.2.2.1)
    rw [hQ, sum_empty, ite_eq_right hg, Complex.ofReal_zero]

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.solvable_iff
#print axioms GoldbachB13Mid.Low.ram_difference
#print axioms GoldbachB13Mid.Low.highWave_arithmetic
