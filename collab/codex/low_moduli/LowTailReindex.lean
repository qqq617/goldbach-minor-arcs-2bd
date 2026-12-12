import LowTailGeometry

/-! A bijection (a,c,j) ↔ (c,aj,a).  The final coordinate retains each divisor
with its own weight and interval, including overlapping intervals. -/

noncomputable section
open Finset
open scoped Classical
namespace GoldbachB13Mid.Low

abbrev Triple := (Σ _ : ℕ, Σ _ : ℕ, ℕ)

def oldSet {n : ℕ} (u : Zone n) (i : Item) : Finset Triple :=
  ((leftDivisors n).filter (fun a => i.2.gcd n ∣ a)).sigma (fun a =>
    ((longPrimeShiftCompatibleCofactors n i a).filter (tailKeep u i a)).sigma (fun c =>
      Ioc 0 ((n-1)/(a*c))))

def newSet {n : ℕ} (u : Zone n) (i : Item) : Finset Triple :=
  ((cSet n).filter (fun c => ¬ i.1 ∣ c)).sigma (fun c =>
    (Icc 1 ((n-1)/c)).sigma (fun x =>
      (tailLabels n (n.gcd c) x i).filter (fun a => cLo u i a < c ∧ c ≤ cHi n a x)))

def flipTriple (z : Triple) : Triple := ⟨z.2.1, z.1*z.2.2, z.1⟩

def unflipTriple (z : Triple) : Triple := ⟨z.2.2, z.1, z.2.1/z.2.2⟩

theorem gcd_group (n a c : ℕ) (hn : 1 ≤ n) :
    n.gcd (a*c) = n.gcd c * (n / n.gcd c).gcd a := by
  rw [Nat.mul_comm, gcd_mul_right_eq_gcd_factor hn]

theorem old_to_new {n : ℕ} (hn : 1 ≤ n) (u : Zone n) {i : Item} (hi : i ∈ u.items)
    {z : Triple} (hz : z ∈ oldSet u i) :
    flipTriple z ∈ newSet u i ∧ unflipTriple (flipTriple z) = z := by
  rcases z with ⟨a, c, j⟩
  have hs := u.sub hi
  obtain ⟨ha, hcj⟩ := mem_sigma.mp hz
  obtain ⟨ha, hg⟩ := mem_filter.mp ha
  obtain ⟨hc, hj⟩ := mem_sigma.mp hcj
  obtain ⟨hc, hKeep⟩ := mem_filter.mp hc
  obtain ⟨hI, hSF, hG, hND⟩ := mem_filter.mp hc
  obtain ⟨hLow, hUpper⟩ := mem_Ioc.mp hI
  obtain ⟨hj0, hjU⟩ := mem_Ioc.mp hj
  obtain ⟨hp, hRemote⟩ := hKeep
  have ha0 : 0 < a := (Nat.zero_le _).trans_lt (mem_Ioc.mp ha).1
  have hc0 : 0 < c := (Nat.zero_le _).trans_lt hLow
  have hx0 := Nat.mul_pos ha0 hj0
  have hU : a*c ≤ n := by
    have h := (Nat.le_div_iff_mul_le ha0).mp hUpper
    rw [Nat.mul_comm c a] at h
    exact h.trans ((Nat.sub_le ..).trans (Nat.sub_le ..))
  have hC := c_geometry hn ha (u.above.trans_lt hRemote) hU hSF
  have hNC : ¬ i.1 ∣ c := fun h => hND (dvd_mul_of_dvd_right h a)
  have hxc : (a*j)*c ≤ n-1 := by
    rw [show a*j*c = j*(a*c) by ring]
    exact (Nat.le_div_iff_mul_le (Nat.mul_pos ha0 hc0)).mp hjU
  have hx : a*j ∈ Icc 1 ((n-1)/c) :=
    mem_Icc.mpr ⟨hx0, (Nat.le_div_iff_mul_le hc0).mpr hxc⟩
  have hG' : n.gcd c * (n/n.gcd c).gcd a ≤ floorPow n (1/4096 : ℝ) := by
    rw [← gcd_group n a c hn]
    exact hG
  have hA : a ∈ tailLabels n (n.gcd c) (a*j) i :=
    mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dvd_mul_right a j, hx0.ne'⟩, ha, hg, hG'⟩
  have hlo := (cLo_lt_iff u ha0 (largeStepItem_positive hs)).mpr ⟨hLow, hRemote, hp⟩
  have hup : c ≤ cHi n a (a*j) := le_min hUpper
    ((Nat.le_div_iff_mul_le hx0).mpr (by rw [Nat.mul_comm]; exact hxc))
  exact ⟨mem_sigma.mpr ⟨mem_filter.mpr ⟨hC, hNC⟩,
    mem_sigma.mpr ⟨hx, mem_filter.mpr ⟨hA, hlo, hup⟩⟩⟩,
    by simp only [unflipTriple, flipTriple, Nat.mul_div_cancel_left j ha0]⟩

theorem new_to_old {n : ℕ} (hn : 1 ≤ n) (u : Zone n) {i : Item} (hi : i ∈ u.items)
    {z : Triple} (hz : z ∈ newSet u i) :
    unflipTriple z ∈ oldSet u i ∧ flipTriple (unflipTriple z) = z := by
  rcases z with ⟨c, x, a⟩
  have hs := u.sub hi
  obtain ⟨hc, hxa⟩ := mem_sigma.mp hz
  obtain ⟨hc, hNC⟩ := mem_filter.mp hc
  obtain ⟨hx, ha⟩ := mem_sigma.mp hxa
  obtain ⟨hx0, hxu⟩ := mem_Icc.mp hx
  obtain ⟨ha, hlo, hup⟩ := mem_filter.mp ha
  obtain ⟨had, ha, hg, hG'⟩ := mem_filter.mp ha
  have had' : a ∣ x := Nat.dvd_of_mem_divisors had
  have ha0 : 0 < a := (Nat.zero_le _).trans_lt (mem_Ioc.mp ha).1
  have hc0 : 0 < c := (mem_Icc.mp (c_range hn hc).1).1
  have hEq : a * (x/a) = x := Nat.mul_div_cancel' had'
  have hG : smallGcdLongProduct n a c := by
    unfold smallGcdLongProduct
    rw [gcd_group n a c hn]
    exact hG'
  have hb := (largeStepItem_data hs).1
  have hNA : ¬ i.1 ∣ a := by
    have hlt : a < i.1 := ((mem_Ioc.mp ha).2.trans
      (floorPow_mono hn (by norm_num : (1/4 : ℝ) ≤ 111/256))).trans_lt hb.1
    exact fun h => hlt.not_ge (Nat.le_of_dvd ha0 h)
  have hND : ¬ i.1 ∣ a*c := fun h => (hb.2.2.1.dvd_mul.mp h).elim hNA hNC
  obtain ⟨hLow, hRemote, hp⟩ := (cLo_lt_iff u ha0 (largeStepItem_positive hs)).mp hlo
  have hC : c ∈ longPrimeShiftCompatibleCofactors n i a :=
    mem_filter.mpr ⟨mem_Ioc.mpr ⟨hLow, le_trans hup (min_le_left ..)⟩,
      (mem_filter.mp hc).2, hG, hND⟩
  have hKeep : tailKeep u i a c :=
    ⟨hp, hRemote⟩
  have hj0 : 0 < x/a := Nat.div_pos (Nat.le_of_dvd hx0 had') ha0
  have hjU : x/a ≤ (n-1)/(a*c) := by
    apply (Nat.le_div_iff_mul_le (Nat.mul_pos ha0 hc0)).mpr
    rw [show (x/a)*(a*c) = (a*(x/a))*c by ring, hEq]
    exact (Nat.le_div_iff_mul_le hc0).mp hxu
  exact ⟨mem_sigma.mpr ⟨mem_filter.mpr ⟨ha, hg⟩,
    mem_sigma.mpr ⟨mem_filter.mpr ⟨hC, hKeep⟩, mem_Ioc.mpr ⟨hj0, hjU⟩⟩⟩,
    by simp only [unflipTriple, flipTriple, hEq]⟩

def labelSum {n : ℕ} (u : Zone n) (h x : ℕ) (i : Item) (c : ℕ) : ℂ :=
  ∑ a ∈ tailLabels n h x i, if cLo u i a < c ∧ c ≤ cHi n a x then
    itemCoefficient i * leftDivisorWeight n a else 0

def tailPoint {n : ℕ} (u : Zone n) (h c x : ℕ) : ℂ :=
  ∑ i ∈ u.items, labelSum u h x i c *
    (if i.1 ∣ c then 0 else primeDivisorReciprocalKernel i.1 i.2 (n-c*x))

def tailFull {n : ℕ} (u : Zone n) (h : ℕ) : ℂ :=
  ∑ c ∈ cGroup n h, cWeight n c * ∑ x ∈ Icc 1 ((n-1)/c), tailPoint u h c x

def oldTerm (n : ℕ) (i : Item) (z : Triple) : ℂ :=
  itemCoefficient i * (leftDivisorWeight n z.1 *
    (cWeight n z.2.1 * primeDivisorReciprocalKernel i.1 i.2 (n-z.1*z.2.1*z.2.2)))

def newTerm (n : ℕ) (i : Item) (z : Triple) : ℂ :=
  cWeight n z.1 * (itemCoefficient i * leftDivisorWeight n z.2.2 *
    primeDivisorReciprocalKernel i.1 i.2 (n-z.1*z.2.1))

theorem triple_sum {n : ℕ} (hn : 1 ≤ n) (u : Zone n) {i : Item} (hi : i ∈ u.items) :
    (∑ z ∈ oldSet u i, oldTerm n i z) = ∑ z ∈ newSet u i, newTerm n i z := by
  refine sum_bij (fun z _ => flipTriple z) (fun z hz => (old_to_new hn u hi hz).1) ?_ ?_ ?_
  · intro z hz t ht he
    exact (old_to_new hn u hi hz).2.symm.trans ((congrArg unflipTriple he).trans
      (old_to_new hn u hi ht).2)
  · intro z hz
    exact ⟨unflipTriple z, (new_to_old hn u hi hz).1, (new_to_old hn u hi hz).2⟩
  · rintro ⟨a, c, j⟩ _
    simp only [oldTerm, newTerm, flipTriple]
    rw [show a*c*j = c*(a*j) by ring]
    ring

theorem old_sum {n : ℕ} (u : Zone n) : tailPrime u =
    ∑ i ∈ u.items, ∑ z ∈ oldSet u i, oldTerm n i z := by
  unfold tailPrime longPrimeShiftReciprocalWindowRows
  refine sum_congr rfl fun i _ => ?_
  simp only [oldSet, oldTerm, sum_sigma, Nat.zero_div, mul_sum, cWeight]

theorem new_sum {n : ℕ} (u : Zone n) (i : Item) :
    (∑ z ∈ newSet u i, newTerm n i z) =
      ∑ c ∈ cSet n, cWeight n c * ∑ x ∈ Icc 1 ((n-1)/c), labelSum u (n.gcd c) x i c *
        (if i.1 ∣ c then 0 else primeDivisorReciprocalKernel i.1 i.2 (n-c*x)) := by
  unfold newSet
  rw [sum_sigma, sum_filter]
  refine sum_congr rfl fun c hc => ?_
  by_cases hb : i.1 ∣ c
  · simp [hb]
  · rw [ite_eq_left hb, sum_sigma, mul_sum]
    refine sum_congr rfl fun x hx => ?_
    unfold labelSum
    rw [← sum_filter, ite_eq_right hb, sum_mul, mul_sum]
    exact sum_congr rfl fun _ _ => rfl

theorem tail_reindex {n : ℕ} (hn : 1 ≤ n) (u : Zone n) :
    tailPrime u = ∑ h ∈ n.divisors, tailFull u h := by
  have hMap (c : ℕ) (_hc : c ∈ cSet n) : n.gcd c ∈ n.divisors :=
    Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_left .., by omega⟩
  let F (c : ℕ) := cWeight n c * ∑ x ∈ Icc 1 ((n-1)/c), tailPoint u (n.gcd c) c x
  rw [old_sum, sum_congr rfl (fun i hi => triple_sum hn u hi), sum_congr rfl (fun i _ => new_sum u i)]
  have hStart : (∑ i ∈ u.items,
        ∑ c ∈ cSet n, cWeight n c * ∑ x ∈ Icc 1 ((n-1)/c), labelSum u (n.gcd c) x i c *
          (if i.1 ∣ c then 0 else primeDivisorReciprocalKernel i.1 i.2 (n-c*x))) =
      ∑ c ∈ cSet n, F c := by
    rw [sum_comm]
    refine sum_congr rfl fun c _ => ?_
    rw [← mul_sum, sum_comm]
    rfl
  rw [hStart, ← sum_fiberwise_of_maps_to hMap F]
  refine sum_congr rfl fun h _ => sum_congr rfl fun c hc => ?_
  unfold F
  rw [(mem_filter.mp hc).2]

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.triple_sum
#print axioms GoldbachB13Mid.Low.tail_reindex
