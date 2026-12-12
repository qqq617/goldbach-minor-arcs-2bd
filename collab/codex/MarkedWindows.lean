import CenteredCut

/-! Note 311. Exact prime intervals for the two centered rows. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge

def shortMarkSet (A : ℕ) : Finset ℕ :=
  (Icc 1 A).filter fun p => p.Prime ∧ ¬ p ∣ A ∧ aboveMark A p ∧ p ≤ Y A

def longMarkSet (A : ℕ) : Finset ℕ :=
  (Icc 1 A).filter fun p => p.Prime ∧ ¬ p ∣ A ∧ Y A < p ∧ U A < p ∧ p ≤ X A

def primeLong (A v : ℕ) : Prop := U A < v ∧ v.Prime ∧ ¬ v ∣ A

def logLong (A v : ℕ) : ℂ := if primeLong A v then (Real.log v : ℂ) else 0

def rightSample (A p m : ℕ) : ℂ :=
  if p*m ∈ Ioo (edge A) (A-edge A) then centeredRight A (p*m) else 0

def leftMark (A v w p : ℕ) : ℂ :=
  if U A < p*w ∧ p*w ≤ X A then
    crossMu A p w / (((marks A w).card+1 : ℕ) : ℂ) * logLong A v else 0

theorem mark_dilate {A p : ℕ} (hp : 0 < p) (f : ℕ → ℂ) :
    (∑ n ∈ Ioo (edge A) (A-edge A) with p ∣ n, f n) =
      ∑ m ∈ Icc 1 A, if p*m ∈ Ioo (edge A) (A-edge A) then f (p*m) else 0 := by
  rw [← sum_filter]
  symm
  refine sum_bij (fun m _ => p*m) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro m hm
    exact mem_filter.mpr ⟨(mem_filter.mp hm).2, dvd_mul_right p m⟩
  · intro m _ k _ h
    exact Nat.eq_of_mul_eq_mul_left hp h
  · intro n hn
    obtain ⟨hi,hd⟩ := mem_filter.mp hn
    have hn0 : 0 < n := (Nat.zero_le _).trans_lt (mem_Ioo.mp hi).1
    have hnA := (mem_Ioo.mp hi).2.trans_le (Nat.sub_le ..)
    refine ⟨n/p,mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.div_pos (Nat.le_of_dvd hn0 hd) hp,
      (Nat.div_le_self _ _).trans hnA.le⟩,?_⟩, Nat.mul_div_cancel' hd⟩
    rwa [Nat.mul_div_cancel' hd]

theorem mark_divisors {p m : ℕ} (hp : 0 < p) (hm : 0 < m) (f : ℕ → ℂ) :
    (∑ a ∈ (p*m).divisors with p ∣ a, f a) = ∑ w ∈ m.divisors, f (p*w) := by
  symm
  refine sum_bij (fun w _ => p*w) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro w hw
    exact mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨Nat.mul_dvd_mul_left p
      (Nat.dvd_of_mem_divisors hw), (Nat.mul_pos hp hm).ne'⟩, dvd_mul_right _ _⟩
  · intro w _ k _ h
    exact Nat.eq_of_mul_eq_mul_left hp h
  · intro a ha
    obtain ⟨hi,hd⟩ := mem_filter.mp ha
    refine ⟨a/p,Nat.mem_divisors.mpr ⟨?_,hm.ne'⟩,Nat.mul_div_cancel' hd⟩
    rw [← Nat.mul_dvd_mul_iff_left hp, Nat.mul_div_cancel' hd]
    exact Nat.dvd_of_mem_divisors hi

theorem mark_coefficient {A n a : ℕ} (hnA : n ≤ A) (ha : a ∈ n.divisors) :
    cofactorMu A a =
    ∑ p ∈ shortMarkSet A with p ∣ a,
      crossMu A p (a/p) / (((marks A (a/p)).card+1 : ℕ) : ℂ) := by
  have ha0 := Nat.pos_of_mem_divisors ha
  have haA := (Nat.le_of_dvd (Nat.pos_of_ne_zero (Nat.mem_divisors.mp ha).2) (Nat.dvd_of_mem_divisors ha)).trans hnA
  have he : (marks A a).filter (fun p => ¬p ∣ A) =
      (shortMarkSet A).filter fun p => p ∣ a := by
    ext p
    simp only [marks,shortMarkSet,mem_filter,mem_Icc,Nat.mem_primeFactors]
    constructor
    · rintro ⟨⟨⟨hpr,hd,_⟩,hx⟩,hg⟩
      exact ⟨⟨⟨hpr.pos,(Nat.le_of_dvd ha0 hd).trans haA⟩,hpr,hg,hx⟩,hd⟩
    · rintro ⟨⟨_,hpr,hg,hx⟩,hd⟩
      exact ⟨⟨⟨hpr,hd,ha0.ne'⟩,hx⟩,hg⟩
  rw [← he, sum_filter]
  simp only [cofactorMu,ite_not]

theorem mark_fixed_row {A n : ℕ} (hn : n ≤ A) :
    (∑ a ∈ left A n, cofactorRow A n a) =
    ∑ p ∈ shortMarkSet A, ∑ a ∈ n.divisors with p ∣ a, leftMark A (n/a) (a/p) p := by
  simp only [left, sum_filter]
  rw [sum_comm (s := shortMarkSet A)]
  refine sum_congr rfl fun a ha => ?_
  let F := fun p => crossMu A p (a/p) / (((marks A (a/p)).card+1 : ℕ) : ℂ)
  have ee (p : ℕ) :
      (if p ∣ a then leftMark A (n/a) (a/p) p else 0) =
      if p ∣ a then
        if U A < a ∧ a ≤ X A then F p * logLong A (n/a) else 0 else 0 := by
    by_cases h : p ∣ a
    · simp only [h, ite_true, leftMark, Nat.mul_div_cancel' h, F]
    · simp [h]
  simp_rw [ee]
  rw [← sum_filter]
  by_cases hl : U A < a ∧ a ≤ X A
  · simp only [hl, ite_true, true_and, ← sum_mul]
    change (if U A < n/a then cofactorRow A n a else 0) =
      (∑ p ∈ shortMarkSet A with p ∣ a, F p) * logLong A (n/a)
    rw [show (∑ p ∈ shortMarkSet A with p ∣ a, F p) = cofactorMu A a from
      (mark_coefficient hn ha).symm]
    by_cases hv : U A < n/a
    · by_cases h : (n/a).Prime ∧ ¬ n/a ∣ A
      · simp only [cofactorRow,logLong,primeLong,hv,h,true_and,not_false_eq_true,ite_true]
      · simp only [cofactorRow,logLong,primeLong,hv,h,true_and,ite_false,ite_true,mul_zero]
    · simp [hv,logLong,primeLong]
  · have hz : ¬ (U A < a ∧ a ≤ X A ∧ U A < n/a) := fun h => hl ⟨h.1,h.2.1⟩
    simp [hl,hz]

theorem mark_column {A p : ℕ} (hp : 0 < p) :
    (∑ n ∈ Ioo (edge A) (A-edge A),
      (∑ a ∈ n.divisors with p ∣ a, leftMark A (n/a) (a/p) p) * centeredRight A n) =
    ∑ m ∈ Icc 1 A, ∑ w ∈ m.divisors, leftMark A (m/w) w p * rightSample A p m := by
  let f := fun n : ℕ =>
    (∑ a ∈ n.divisors with p ∣ a, leftMark A (n/a) (a/p) p) * centeredRight A n
  refine Eq.trans (b := ∑ n ∈ Ioo (edge A) (A-edge A) with p ∣ n, f n) ?_ ?_
  · rw [sum_filter]
    refine sum_congr rfl fun n _ => ?_
    by_cases h : p ∣ n
    · exact (ite_eq_left h).symm
    · have hz : (n.divisors.filter fun a => p ∣ a) = ∅ := by
        apply eq_empty_iff_forall_notMem.mpr
        intro a ha
        exact h ((mem_filter.mp ha).2.trans (Nat.dvd_of_mem_divisors (mem_filter.mp ha).1))
      simp only [hz, sum_empty, zero_mul, h, ite_false]
  rw [mark_dilate hp]
  refine sum_congr rfl fun m hm => ?_
  unfold rightSample
  by_cases h : p*m ∈ Ioo (edge A) (A-edge A)
  · rw [ite_eq_left h]
    dsimp only [f]
    rw [mark_divisors hp (mem_Icc.mp hm).1, sum_mul]
    apply sum_congr rfl
    intro w _
    rw [Nat.mul_div_mul_left _ _ hp, Nat.mul_div_cancel_left _ hp, ite_eq_left h]
  · simp [h]

theorem marked_columns (A : ℕ) :
    centeredSum cofactorRow A =
    ∑ m ∈ Icc 1 A, ∑ w ∈ m.divisors, ∑ p ∈ shortMarkSet A,
       leftMark A (m/w) w p * rightSample A p m := by
  unfold centeredSum
  calc
    _ = ∑ n ∈ Ioo (edge A) (A-edge A), ∑ p ∈ shortMarkSet A,
        (∑ a ∈ n.divisors with p ∣ a, leftMark A (n/a) (a/p) p) * centeredRight A n := by
      refine sum_congr rfl fun n hn => ?_
      rw [mark_fixed_row ((mem_Ioo.mp hn).2.trans_le (Nat.sub_le ..)).le, sum_mul]
    _ = _ := by
      rw [sum_comm]
      refine Eq.trans (b := ∑ p ∈ shortMarkSet A, ∑ m ∈ Icc 1 A, ∑ w ∈ m.divisors,
        leftMark A (m/w) w p * rightSample A p m) ?_ ?_
      · exact sum_congr rfl fun p hp => mark_column
          (mem_Icc.mp (mem_filter.mp hp).1).1
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_comm

theorem prime_fixed_row {A n : ℕ} (hn : 0 < n) (hna : n ≤ A) :
    (∑ a ∈ left A n, primeRow A n a) =
    ∑ p ∈ longMarkSet A with p ∣ n, logLong A (n/p) := by
  let T := (left A n).filter fun p => p.Prime ∧ Y A < p ∧ (n/p).Prime ∧ n.Coprime A
  have he : T = ((longMarkSet A).filter (fun p => p ∣ n)).filter
      (fun p => primeLong A (n/p)) := by
    ext p
    simp only [T, longMarkSet, mem_filter, mem_Icc, left]
    unfold primeLong
    constructor
    · rintro ⟨⟨hd,hu,hx,hv⟩,hpr,hy,hvpr,hc⟩
      have hpn := Nat.dvd_of_mem_divisors hd
      have hpA := (hpr.coprime_iff_not_dvd).mp (hc.of_dvd_left hpn)
      have hvA := (hvpr.coprime_iff_not_dvd).mp (hc.of_dvd_left (Nat.div_dvd_of_dvd hpn))
      exact ⟨⟨⟨⟨hpr.pos,(Nat.le_of_dvd hn hpn).trans hna⟩,hpr,hpA,hy,hu,hx⟩,hpn⟩,
        hv,hvpr,hvA⟩
    · rintro ⟨⟨⟨_,hpr,hpA,hy,hu,hx⟩,hpn⟩,hv,hvpr,hvA⟩
      have hc := Nat.coprime_mul_iff_left.mpr
        ⟨hpr.coprime_iff_not_dvd.mpr hpA,hvpr.coprime_iff_not_dvd.mpr hvA⟩
      rw [Nat.mul_div_cancel' hpn] at hc
      exact ⟨⟨Nat.mem_divisors.mpr ⟨hpn,hn.ne'⟩,hu,hx,hv⟩,hpr,hy,hvpr,hc⟩
  calc
    _ = ∑ p ∈ T, (Real.log (n/p : ℕ) : ℂ) := by unfold T; rw [sum_filter]; rfl
    _ = _ := by rw [he, sum_filter]; rfl

theorem prime_columns (A : ℕ) :
    centeredSum primeRow A =
    ∑ m ∈ Icc 1 A, logLong A m * ∑ p ∈ longMarkSet A, rightSample A p m := by
  unfold centeredSum
  calc
    _ = ∑ n ∈ Ioo (edge A) (A-edge A), ∑ p ∈ longMarkSet A,
        if p ∣ n then logLong A (n/p) * centeredRight A n else 0 := by
      refine sum_congr rfl fun n hn => ?_
      rw [prime_fixed_row ((Nat.zero_le _).trans_lt (mem_Ioo.mp hn).1)
        ((mem_Ioo.mp hn).2.trans_le (Nat.sub_le ..)).le, sum_mul, sum_filter]
    _ = _ := by
      simp_rw [mul_sum]
      rw [sum_comm, sum_comm (s := Icc 1 A)]
      refine sum_congr rfl fun p hp => ?_
      have hp0 : 0 < p := (mem_Icc.mp (mem_filter.mp hp).1).1
      rw [← sum_filter,mark_dilate hp0]
      refine sum_congr rfl fun m _ => ?_
      simp only [rightSample,Nat.mul_div_cancel_left _ hp0,mul_ite,mul_zero]

def markPrefix (A : ℕ) (S : Finset ℕ) (m k : ℕ) : ℂ :=
  ∑ p ∈ S with p ≤ k, rightSample A p m

def markSpan (A m w i : ℕ) : ℂ :=
  markPrefix A (shortMarkSet A) m (X A/w) -
  markPrefix A (shortMarkSet A) m (min (X A/w) (U A/i))

def markDivs (A w : ℕ) := (Icc 1 (U A)).filter fun i => i ∣ w

def markFactor (A m w : ℕ) : ℂ :=
  logLong A (m/w) / (((marks A w).card+1 : ℕ) : ℂ)

theorem mark_interval {A w i : ℕ} (hw : 0 < w) (hi : i ∈ markDivs A w) (m : ℕ) :
    (∑ p ∈ shortMarkSet A, if U A < p*i ∧ p*w ≤ X A then rightSample A p m else 0)
    = markSpan A m w i := by
  have hi0 : 0 < i := (mem_Icc.mp (mem_filter.mp hi).1).1
  unfold markSpan markPrefix
  rw [sum_filter, sum_filter, ← sum_sub_distrib]
  refine sum_congr rfl fun p _ => ?_
  simp only [← Nat.le_div_iff_mul_le hw, ← Nat.div_lt_iff_lt_mul hi0, le_min_iff]
  by_cases h : p ≤ X A/w
  · by_cases h' : p ≤ U A/i
    · simp [h,h',not_lt.mpr h']
    · simp [h,h',lt_of_not_ge h']
  · simp [h]

theorem mark_separate {A w : ℕ} (hw : 0 < w) (p m : ℕ) :
    leftMark A (m/w) w p * rightSample A p m =
      markFactor A m w * ∑ i ∈ markDivs A w, (ArithmeticFunction.moebius i:ℂ) *
        (if U A < p*i ∧ p*w ≤ X A then rightSample A p m else 0) := by
  have hx : crossMu A p w = ∑ i ∈ markDivs A w with U A < p*i,
      (ArithmeticFunction.moebius i : ℂ) := by
    simp only [crossMu,markDivs,filter_filter]
  unfold leftMark markFactor
  rw [hx,sum_filter]
  split
  next h =>
    simp only [h.2,and_true, mul_ite, mul_zero]
    rw [div_eq_mul_inv, div_eq_mul_inv]
    rw [sum_mul, sum_mul, sum_mul, mul_sum]
    refine sum_congr rfl fun i _ => ?_
    split <;> ring
  next h =>
    rw [zero_mul, sum_eq_zero, mul_zero]
    intro i hi
    have hle := Nat.le_of_dvd hw (mem_filter.mp hi).2
    have he : ¬ (U A < p*i ∧ p*w ≤ X A) :=
      fun k => h ⟨k.1.trans_le (Nat.mul_le_mul_left p hle), k.2⟩
    simp [he]

theorem marked_windows (A : ℕ) :
    centeredSum cofactorRow A =
    ∑ m ∈ Icc 1 A, ∑ w ∈ m.divisors, markFactor A m w *
      ∑ i ∈ markDivs A w, (ArithmeticFunction.moebius i : ℂ) * markSpan A m w i := by
  rw [marked_columns]
  refine sum_congr rfl fun m _ => sum_congr rfl fun w hw => ?_
  have hw0 := Nat.pos_of_mem_divisors hw
  simp_rw [mark_separate hw0, ← mul_sum]
  congr 1
  rw [sum_comm]
  refine sum_congr rfl fun i hi => ?_
  rw [← mul_sum, mark_interval hw0 hi]

end GoldbachCollab.MajorBridge
end
