import TotientCenter

/-! Note 294. Exact labels and the two unit-class contributions. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge

def sharedPart (A n : ℕ) : Finset ℕ :=
  n.divisors.filter fun g => g ∣ A ∧ Real.log g ≤ (Real.log (L A))^3

def freePart (A g : ℕ) : Finset ℕ :=
  (Icc 1 (U A/g)).filter fun u => u.Coprime A

def unitMean (q t : ℕ) : ℝ :=
  if t.Coprime q then (q.totient:ℝ)⁻¹ else 0

def unitDelta (x q t : ℕ) : ℝ :=
  (if q ∣ x-t then 1 else 0) - unitMean q t

def centeredRight (A n : ℕ) : ℂ :=
  ∑ b ∈ primes A, (Real.log b:ℂ) * ∑ g ∈ sharedPart A n, (mob g:ℂ) *
    ∑ u ∈ freePart A g, (mob u:ℂ) * (unitDelta (A/g) (b*u) (n/g) : ℂ)

def meanRight (A n : ℕ) : ℂ :=
  ∑ b ∈ primes A, (Real.log b:ℂ) * ∑ g ∈ sharedPart A n, (mob g:ℂ) *
    ∑ u ∈ freePart A g, (mob u:ℂ) * (unitMean (b*u) (n/g) : ℂ)

def centeredSum (f : ℕ → ℕ → ℕ → ℂ) (A : ℕ) : ℂ :=
  ∑ n ∈ Ioo (edge A) (A-edge A), (∑ a ∈ left A n, f A n a) * centeredRight A n

theorem sharedPart_mem {A n g : ℕ} (h : g ∈ sharedPart A n) :
    0 < g ∧ g ∣ n ∧ g ∣ A ∧ Real.log g ≤ (Real.log (L A))^3 :=
  ⟨Nat.pos_of_mem_divisors (mem_filter.mp h).1,
    Nat.dvd_of_mem_divisors (mem_filter.mp h).1, (mem_filter.mp h).2⟩

theorem freePart_mem {A g u : ℕ} (h : u ∈ freePart A g) :
    0 < u ∧ u ≤ U A/g ∧ u.Coprime A := by
  obtain ⟨hi,hc⟩ := mem_filter.mp h
  exact ⟨(mem_Icc.mp hi).1,(mem_Icc.mp hi).2,hc⟩

theorem sharedPart_unique {A n g u : ℕ} (hg : g ∈ sharedPart A n) (hu : u ∈ freePart A g) :
    (g*u).gcd A = g ∧ (g*u)/(g*u).gcd A = u ∧ g.Coprime u := by
  obtain ⟨hg0,_,hga,_⟩ := sharedPart_mem hg
  have hc := (freePart_mem hu).2.2
  have he : (g*u).gcd A = g := (hc.gcd_mul_right_cancel g).trans (Nat.gcd_eq_left hga)
  exact ⟨he,by rw [he,Nat.mul_div_cancel_left _ hg0],(hc.of_dvd_right hga).symm⟩

theorem shared_dvd_iff {A n g b u : ℕ} (hg : g ∈ sharedPart A n) :
    b*(g*u) ∣ A-n ↔ b*u ∣ A/g - n/g := by
  obtain ⟨hg0,hgn,hga,_⟩ := sharedPart_mem hg
  refine Iff.trans ?_ (Nat.mul_dvd_mul_iff_left hg0)
  rw [Nat.mul_sub_left_distrib,Nat.mul_div_cancel' hga,Nat.mul_div_cancel' hgn,
    mul_left_comm b g]

theorem shortLabels {A n b : ℕ} (hn : 0 < n) (hnA : n < A) :
    (if b ∣ A-n then shortPrefix A ((A-n)/b) else 0) =
    ∑ g ∈ sharedPart A n, (mob g:ℂ) *
      ∑ u ∈ freePart A g, (mob u:ℂ) * (if b*u ∣ A/g - n/g then 1 else 0) := by
  let F := fun e : ℕ => b*e ∣ A-n ∧ Squarefree e ∧ shortGcd A e
  let S := (sharedPart A n).sigma (freePart A)
  let f := fun p : (g : ℕ) × ℕ =>
    (mob p.1:ℂ) * ((mob p.2:ℂ) * (if b*p.2 ∣ A/p.1 - n/p.1 then 1 else 0))
  have h0 : (if b ∣ A-n then shortPrefix A ((A-n)/b) else 0) =
      ∑ e ∈ Icc 1 (U A) with F e, (mob e:ℂ) := by
    by_cases hb : b ∣ A-n
    · simp only [ite_eq_left hb,shortPrefix,F,Nat.dvd_div_iff_mul_dvd hb,mob,
        Complex.ofReal_intCast]
    · rw [ite_eq_right hb]
      symm
      exact sum_eq_zero fun e he => False.elim (hb ((dvd_mul_right b e).trans
        (mem_filter.mp he).2.1))
  rw [h0]
  calc
    _ = ∑ p ∈ S with F (p.1*p.2), f p := by
      symm
      refine sum_bij (fun p _ => p.1*p.2) ?_ ?_ ?_ ?_
      · rintro ⟨g,u⟩ h
        obtain ⟨hs,hf⟩ := mem_filter.mp h
        obtain ⟨hg,hu⟩ := mem_sigma.mp hs
        have hg0 := (sharedPart_mem hg).1
        have hu' := freePart_mem hu
        exact mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.mul_pos hg0 hu'.1,by
          rw [Nat.mul_comm]; exact (Nat.le_div_iff_mul_le hg0).mp hu'.2.1⟩,hf⟩
      · rintro ⟨g,u⟩ h ⟨k,v⟩ h' he
        obtain ⟨hg,hu⟩ := mem_sigma.mp (mem_filter.mp h).1
        obtain ⟨hk,hv⟩ := mem_sigma.mp (mem_filter.mp h').1
        have eg := (sharedPart_unique hg hu).1
        have ek := (sharedPart_unique hk hv).1
        change g*u = k*v at he
        have h1 : g=k := eg.symm.trans ((congrArg (fun e : ℕ => e.gcd A) he).trans ek)
        subst k
        have h2 := Nat.eq_of_mul_eq_mul_left (sharedPart_mem hg).1 he
        subst v
        rfl
      · intro e he
        obtain ⟨hi,hd,hs,hc⟩ := mem_filter.mp he
        have hge := Nat.gcd_dvd_left e A
        have hga := Nat.gcd_dvd_right e A
        have hg0 := Nat.pos_of_dvd_of_pos hge (mem_Icc.mp hi).1
        have hgn : e.gcd A ∣ n := by
          have hgm := hge.trans ((dvd_mul_left e b).trans hd)
          simpa only [Nat.sub_sub_self hnA.le] using Nat.dvd_sub hga hgm
        have hg : e.gcd A ∈ sharedPart A n := mem_filter.mpr
          ⟨Nat.mem_divisors.mpr ⟨hgn,hn.ne'⟩,hga,hc⟩
        have hu : e/e.gcd A ∈ freePart A (e.gcd A) := mem_filter.mpr
          ⟨mem_Icc.mpr ⟨Nat.div_pos (Nat.le_of_dvd (mem_Icc.mp hi).1 hge) hg0,
            Nat.div_le_div_right (mem_Icc.mp hi).2⟩,Nat.coprime_div_gcd_of_squarefree hs⟩
        refine ⟨⟨e.gcd A,e/e.gcd A⟩, mem_filter.mpr ⟨mem_sigma.mpr ⟨hg,hu⟩,?_⟩,
          Nat.mul_div_cancel' hge⟩
        dsimp only
        rw [Nat.mul_div_cancel' hge]
        exact ⟨hd,hs,hc⟩
      · rintro ⟨g,u⟩ h
        obtain ⟨hs,hf⟩ := mem_filter.mp h
        obtain ⟨hg,hu⟩ := mem_sigma.mp hs
        have hd := (shared_dvd_iff (b:=b) (u:=u) hg).mp hf.1
        simp only [f,ite_eq_left hd,mul_one,mob_mul (sharedPart_unique hg hu).2.2,
          Complex.ofReal_mul]
    _ = ∑ p ∈ S, f p := by
      refine sum_subset (filter_subset ..) ?_
      rintro ⟨g,u⟩ h hn'
      obtain ⟨hg,hu⟩ := mem_sigma.mp h
      dsimp only [f]
      by_cases hd : b*u ∣ A/g - n/g
      · have hc : shortGcd A (g*u) := by
          unfold shortGcd
          rw [(sharedPart_unique hg hu).1]
          exact (sharedPart_mem hg).2.2.2
        have hns : ¬ Squarefree (g*u) := fun hs => hn' (mem_filter.mpr ⟨h,
          (shared_dvd_iff hg).mpr hd,hs,hc⟩)
        rw [ite_eq_left hd,mul_one,← Complex.ofReal_mul,← mob_mul (sharedPart_unique hg hu).2.2]
        simp [mob,ArithmeticFunction.moebius_eq_zero_of_not_squarefree hns]
      · simp [hd]
    _ = _ := by simp only [S,f,sum_sigma,mul_sum]

theorem shortRight_centered {A n : ℕ} (hn : 0 < n) (hnA : n < A) :
    shortRight A n = centeredRight A n + meanRight A n := by
  unfold shortRight centeredRight meanRight
  rw [sum_filter,← sum_add_distrib]
  refine sum_congr rfl fun b _ => ?_
  rw [show (if b ∣ A-n then (Real.log b:ℂ)*shortPrefix A ((A-n)/b) else 0) =
      (Real.log b:ℂ)*(if b ∣ A-n then shortPrefix A ((A-n)/b) else 0) by
        split <;> simp,shortLabels hn hnA,← mul_add,← sum_add_distrib]
  congr 1
  refine sum_congr rfl fun g _ => ?_
  rw [← mul_add,← sum_add_distrib]
  congr 1
  refine sum_congr rfl fun u _ => ?_
  rw [← mul_add,← Complex.ofReal_add,unitDelta,sub_add_cancel]
  split <;> simp

theorem rightPrime_window {A b : ℕ} (hA : 1 ≤ A) (hb : b ∈ primes A) :
    b.Prime ∧ b.Coprime A ∧ U A < b ∧ b ≤ A := by
  obtain ⟨hi,hpr,hnd⟩ := mem_filter.mp hb
  obtain ⟨hl,hr⟩ := mem_Ioc.mp hi
  have h1 : (1:ℝ) ≤ A := by exact_mod_cast hA
  refine ⟨hpr,hpr.coprime_iff_not_dvd.mpr hnd,lt_of_le_of_lt ?_ hl,hr.trans ?_⟩
  · exact Nat.floor_mono (Real.rpow_le_rpow_of_exponent_le h1 (by norm_num))
  · unfold powerFloor
    exact_mod_cast (Nat.floor_le (by positivity : (0:ℝ) ≤ (A:ℝ)^(1/2:ℝ))).trans
      ((Real.rpow_le_rpow_of_exponent_le h1 (by norm_num : (1:ℝ)/2 ≤ 1)).trans_eq
        (Real.rpow_one _))

theorem freePart_unit {A b g u : ℕ} (hA : 1 ≤ A) (hb : b ∈ primes A)
    (hu : u ∈ freePart A g) : b.Coprime u ∧ (b*u).Coprime A := by
  obtain ⟨hp,hc,hb',_⟩ := rightPrime_window hA hb
  obtain ⟨hu0,hud,hua⟩ := freePart_mem hu
  exact ⟨hp.coprime_iff_not_dvd.mpr (fun h => hb'.not_ge ((Nat.le_of_dvd hu0 h).trans
    (hud.trans (Nat.div_le_self ..)))),hc.mul_left hua⟩

theorem freePart_mean {A b g : ℕ} (hA : 1 ≤ A) (hb : b ∈ primes A) (t : ℕ) :
    (∑ u ∈ freePart A g, (mob u:ℂ) * (unitMean (b*u) t : ℂ)) =
      (unitMean b t : ℂ) * (unitMu (A*t) (U A/g) : ℂ) := by
  simp only [← Complex.ofReal_mul,← Complex.ofReal_sum]
  congr 1
  rw [unitMu,mul_sum,freePart,sum_filter,sum_filter]
  refine sum_congr rfl fun u hu => ?_
  simp only [Nat.coprime_mul_iff_right]
  by_cases hc : u.Coprime A
  · have hbu := (freePart_unit hA hb (g:=g) (u:=u) (mem_filter.mpr ⟨hu,hc⟩)).1
    rw [ite_eq_left hc]
    unfold unitMean
    rw [Nat.totient_mul hbu,Nat.cast_mul]
    by_cases ht : u.Coprime t
    · have ht' := ht.symm
      rw [ite_eq_left (show u.Coprime A ∧ u.Coprime t from ⟨hc,ht⟩)]
      by_cases htb : t.Coprime b
      · rw [ite_eq_left htb,ite_eq_left (htb.mul_right ht'),mul_inv,div_eq_mul_inv]
        ring
      · have htu : ¬t.Coprime (b*u) := fun h => htb (Nat.coprime_mul_iff_right.mp h).1
        rw [ite_eq_right htb,ite_eq_right htu,zero_mul,mul_zero]
    · have hn : ¬(u.Coprime A ∧ u.Coprime t) := fun h => ht h.2
      have htu : ¬t.Coprime (b*u) := fun h => ht (Nat.coprime_mul_iff_right.mp h).2.symm
      rw [ite_eq_right hn,ite_eq_right htu,mul_zero]
  · have hn : ¬(u.Coprime A ∧ u.Coprime t) := fun h => hc h.1
    rw [ite_eq_right hc,ite_eq_right hn]

theorem sharedPart_power :
    ∀ᶠ A : ℕ in atTop, ∀ n g : ℕ, g ∈ sharedPart A n →
      (g:ℝ) ≤ (A:ℝ)^(1/256:ℝ) := by
  have hl : Tendsto (fun A : ℕ => Real.log (A:ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop 1,hl.eventually (eventually_ge_atTop 3),
    shortGcd_below_mark 256 (by norm_num)] with A hA h hs n g hg
  obtain ⟨hg0,_,hga,hcut⟩ := sharedPart_mem hg
  have ha : (0:ℝ) < A := by exact_mod_cast hA
  have hm : aboveMark A A := by
    rw [aboveMark,Real.log_mul (by norm_num) ha.ne']
    have h2 := Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ)<2)
    apply (Real.sqrt_lt' (by linarith : (0:ℝ) < Real.log A)).mpr
    nlinarith
  have he : shortGcd A g := by rw [shortGcd,Nat.gcd_eq_left hga]; exact hcut
  have hb := hs A g hm he
  rw [Nat.gcd_eq_left hga] at hb
  rw [Real.le_rpow_iff_log_le (by positivity) ha]
  linarith

theorem freePart_mean_bound (J : ℕ) :
    ∀ᶠ A : ℕ in atTop, ∀ n g b : ℕ, n ≤ A → g ∈ sharedPart A n → b ∈ primes A →
      ‖(mob g:ℂ) * ∑ u ∈ freePart A g, (mob u:ℂ) * (unitMean (b*u) (n/g) : ℂ)‖ ≤
        (tau b / b) * eta J A := by
  filter_upwards [eventually_ge_atTop 1,sharedPart_power,unitMu_all J]
    with A hA hpow hmu n g b hnA hg hb
  obtain ⟨hg0,hgn,_,_⟩ := sharedPart_mem hg
  have hn : 0 < n := Nat.pos_of_ne_zero (Nat.mem_divisors.mp (mem_filter.mp hg).1).2
  have hq := Nat.div_pos (Nat.le_of_dvd hn hgn) hg0
  have hD : A * (n/g) ≤ A^2 := by
    rw [sq]
    exact Nat.mul_le_mul_left _ ((Nat.div_le_self ..).trans hnA)
  have hu := hmu g (A*(n/g)) hg0 (hpow n g hg) (Nat.mul_pos hA hq) hD
  have hφ : |unitMean b (n/g)| ≤ tau b / b := by
    unfold unitMean
    split
    · rw [abs_of_nonneg (by positivity)]
      exact totient_reciprocal (rightPrime_window hA hb).1.pos
    · rw [abs_zero]; exact div_nonneg (tau_nonneg _) (by positivity)
  rw [freePart_mean hA hb,norm_mul,norm_mul,Complex.norm_real,Complex.norm_real,
    Complex.norm_real,Real.norm_eq_abs,Real.norm_eq_abs,Real.norm_eq_abs]
  exact (mul_le_of_le_one_left (by positivity) (mob_le g)).trans
    (mul_le_mul hφ hu (abs_nonneg _) (div_nonneg (tau_nonneg _) (by positivity)))

theorem meanRight_bound (J : ℕ) :
    ∀ᶠ A : ℕ in atTop, ∀ n : ℕ, n ≤ A → ‖meanRight A n‖ ≤ tau n * L A^3 * eta J A := by
  filter_upwards [eventually_ge_atTop 1,freePart_mean_bound J] with A hA h n hn
  have ht := tau_harm hA 1
  norm_num at ht
  have hL := zero_lt_one.trans_le (one_L A)
  have hη := eta_nonneg J A
  have ht' := tau_nonneg n
  have hs : primes A ⊆ Icc 1 A := fun _ hb => mem_Icc.mpr
    ⟨(rightPrime_window hA hb).1.pos,(rightPrime_window hA hb).2.2.2⟩
  unfold meanRight
  refine (norm_sum_le _ _).trans ?_
  calc
    _ ≤ ∑ b ∈ primes A, tau b / b * (tau n * L A * eta J A) := by
      refine sum_le_sum fun b hb => ?_
      obtain ⟨h1,h2⟩ := mem_Icc.mp (hs hb)
      have hh : Real.log b ≤ L A := by
        have h3 : (b:ℝ) ≤ (A:ℝ)+2 := (Nat.cast_le.mpr h2).trans (by linarith)
        exact (Real.log_le_log (by positivity) h3).trans (le_add_of_nonneg_left zero_le_one)
      rw [norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (log_nonneg_nat b)]
      refine (mul_le_mul hh ((norm_sum_le _ _).trans
        (sum_le_sum (fun g hg => h n g b hn hg hb))) (norm_nonneg _) hL.le).trans ?_
      rw [sum_const,nsmul_eq_mul]
      have hb0 := tau_nonneg b
      have hc : ((sharedPart A n).card:ℝ) ≤ tau n :=
        Nat.cast_le.mpr (card_le_card (filter_subset ..))
      apply (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hc
        (by positivity : 0 ≤ tau b / (b:ℝ) * eta J A)) hL.le).trans
      exact le_of_eq (by ring)
    _ ≤ L A^2 * (tau n * L A * eta J A) := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right ((sum_le_sum_of_subset_of_nonneg hs (fun b _ _ =>
        div_nonneg (tau_nonneg _) (Nat.cast_nonneg _))).trans ht) (by positivity)
    _ = _ := by ring

theorem shortRight_coprime {A n : ℕ} (hn : n < A) (hc : n.Coprime A) :
    shortRight A n = right A n := by
  unfold shortRight right
  rw [← sum_filter]
  refine sum_congr rfl fun b hb => ?_
  obtain ⟨hp,hd⟩ := mem_filter.mp hb
  rw [ArithmeticFunction.vonMangoldt_apply_prime (mem_filter.mp hp).2.1]
  congr 1
  apply sum_subset
  · exact fun _ h => mem_filter.mpr ⟨(mem_filter.mp h).1,(mem_filter.mp h).2.1⟩
  · intro e he hne
    obtain ⟨hi,he'⟩ := mem_filter.mp he
    have hgn : e.gcd A ∣ n := by
      have hgm := (Nat.gcd_dvd_left e A).trans (he'.trans (Nat.div_dvd_of_dvd hd))
      simpa only [Nat.sub_sub_self hn.le] using Nat.dvd_sub (Nat.gcd_dvd_right e A) hgm
    have hg : e.gcd A = 1 :=
      (hc.of_dvd_left hgn).eq_one_of_dvd (Nat.gcd_dvd_right ..)
    have hcut : shortGcd A e := by
      have hl := Real.log_nonneg (one_L A)
      rw [shortGcd,hg,Nat.cast_one,Real.log_one]
      positivity
    have hs : ¬ Squarefree e := fun hs => hne (mem_filter.mpr ⟨hi,he',hs,hcut⟩)
    rw [ArithmeticFunction.moebius_eq_zero_of_not_squarefree hs,Int.cast_zero]

def shortSum (f : ℕ → ℕ → ℕ → ℂ) (A : ℕ) : ℂ :=
  ∑ n ∈ Ioo (edge A) (A-edge A), (∑ a ∈ left A n, f A n a) * shortRight A n

theorem shortSum_primeRow (A : ℕ) :
    shortSum primeRow A = aggregate primeRow A := by
  refine sum_congr rfl fun n hn => ?_
  have hlt := (mem_Ioo.mp hn).2.trans_le (Nat.sub_le ..)
  by_cases hc : n.Coprime A
  · rw [shortRight_coprime hlt hc]
  · have hz : (∑ a ∈ left A n, primeRow A n a) = 0 := by
      refine sum_eq_zero fun a _ => ?_
      exact ite_eq_right (fun h => hc h.2.2.2)
    rw [hz,zero_mul,zero_mul]

theorem unit_tau_one {n : ℕ} (hn : 0 < n) : 1 ≤ tau n := by
  have h : 1 ≤ n.divisors.card := Finset.card_pos.mpr
    ⟨n,Nat.mem_divisors.mpr ⟨dvd_refl _,hn.ne'⟩⟩
  unfold tau
  exact_mod_cast h

theorem primeRow_bound {A n a : ℕ} (hn : 0 < n) (hnA : n ≤ A) (_ha : a ∣ n) :
    ‖primeRow A n a‖ ≤ tau n * L A := by
  have hL := zero_lt_one.trans_le (one_L A)
  refine le_trans (b:=L A) ?_ (le_mul_of_one_le_left hL.le (unit_tau_one hn))
  unfold primeRow
  split
  next h =>
    have hp := h.2.2.1.pos
    have h2 : ((n/a:ℕ):ℝ) ≤ (A:ℝ) + 2 :=
      (Nat.cast_le.mpr ((Nat.div_le_self ..).trans hnA)).trans (by linarith)
    rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (log_nonneg_nat _)]
    exact (Real.log_le_log (by positivity) h2).trans (le_add_of_nonneg_left zero_le_one)
  next => simpa only [norm_zero] using hL.le

theorem unit_tau_cube {A : ℕ} (hA : 1 ≤ A) :
    (∑ n ∈ Ioo (edge A) (A-edge A), tau n ^ 3) ≤ A * L A ^ 8 := by
  have ht := tau_harm hA 3
  norm_num at ht
  have hs : Ioo (edge A) (A-edge A) ⊆ Icc 1 A := by
    intro n hn
    obtain ⟨h,k⟩ := mem_Ioo.mp hn
    exact mem_Icc.mpr ⟨by omega,by omega⟩
  calc
    _ ≤ ∑ n ∈ Icc 1 A, tau n ^ 3 :=
      sum_le_sum_of_subset_of_nonneg hs (fun n _ _ => pow_nonneg (tau_nonneg _) _)
    _ ≤ ∑ n ∈ Icc 1 A, (A:ℝ) * (tau n ^ 3 / n) := by
      refine sum_le_sum fun n hn => ?_
      have hp : (0:ℝ) < n := by exact_mod_cast (mem_Icc.mp hn).1
      rw [← mul_div_assoc,le_div_iff₀ hp,mul_comm]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (mem_Icc.mp hn).2)
        (pow_nonneg (tau_nonneg _) _)
    _ ≤ _ := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left ht (Nat.cast_nonneg _)

theorem centering_all_log (J : ℕ) (f : ℕ → ℕ → ℕ → ℂ)
    (hf : ∀ {A n a : ℕ}, 0 < n → n ≤ A → a ∣ n → ‖f A n a‖ ≤ tau n * L A) :
    ∀ᶠ A in atTop, ‖shortSum f A - centeredSum f A‖ * L A ^ J ≤ (A : ℝ) := by
  filter_upwards [eventually_ge_atTop 1,meanRight_bound (J+12)] with A hA hm
  have hL := zero_lt_one.trans_le (one_L A)
  have hη := eta_nonneg (J+12) A
  unfold shortSum centeredSum
  rw [← sum_sub_distrib]
  refine (mul_le_mul_of_nonneg_right (norm_sum_le _ _) (by positivity : 0 ≤ L A^J)).trans ?_
  rw [sum_mul]
  calc
    _ ≤ ∑ n ∈ Ioo (edge A) (A-edge A), tau n ^ 3 * (L A ^ (J+4) * eta (J+12) A) := by
      refine sum_le_sum fun n hn => ?_
      have hn0 : 0 < n := (Nat.zero_le _).trans_lt (mem_Ioo.mp hn).1
      have hnA := (mem_Ioo.mp hn).2.trans_le (Nat.sub_le ..)
      have ht := tau_nonneg n
      have hl : ‖∑ a ∈ left A n, f A n a‖ ≤ tau n ^ 2 * L A :=
        divisor_sum_bound (filter_subset ..) (fun a ha => hf hn0 hnA.le
          (Nat.dvd_of_mem_divisors (mem_filter.mp ha).1))
      rw [← mul_sub,shortRight_centered hn0 hnA,add_sub_cancel_left,norm_mul]
      refine (mul_le_mul_of_nonneg_right (mul_le_mul hl (hm n hnA.le) (norm_nonneg _)
        (by positivity)) (by positivity : 0 ≤ L A^J)).trans_eq ?_
      rw [pow_add]
      ring
    _ ≤ (A:ℝ) * L A ^ 8 * (L A ^ (J+4) * eta (J+12) A) := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (unit_tau_cube hA) (by positivity)
    _ = _ := by
      unfold eta
      rw [pow_add,pow_add]
      field_simp

theorem prime_centering_all_log (J : ℕ) :
    ∀ᶠ A in atTop, ‖aggregate primeRow A - centeredSum primeRow A‖ * L A ^ J ≤ (A:ℝ) := by
  simpa only [shortSum_primeRow] using centering_all_log J primeRow primeRow_bound

theorem cofactor_centering_all_log (J : ℕ) :
    ∀ᶠ A in atTop, ‖cofactorCut A - centeredSum cofactorRow A‖ * L A ^ J ≤ (A:ℝ) :=
  centering_all_log J cofactorRow cofactorRow_bound

def centeredCut (A : ℕ) : ℂ := centeredSum primeRow A + centeredSum cofactorRow A

theorem integral_centered_all_log (J : ℕ) :
    ∀ᶠ A in atTop, ‖originalIntegral A - centeredCut A‖ * L A ^ J ≤ 26 * (A:ℝ) := by
  filter_upwards [integral_prime_cut_all_log J,prime_centering_all_log J,
    cofactor_centering_all_log J] with A hi hp hc
  have hL := zero_lt_one.trans_le (one_L A)
  have hid : originalIntegral A - centeredCut A =
      originalIntegral A - (aggregate primeRow A + cofactorCut A) +
      ((aggregate primeRow A - centeredSum primeRow A) +
        (cofactorCut A - centeredSum cofactorRow A)) := by unfold centeredCut; ring
  rw [hid]
  refine (mul_le_mul_of_nonneg_right ((norm_add_le _ _).trans (add_le_add le_rfl
    (norm_add_le _ _))) (pow_pos hL J).le).trans ?_
  rw [add_mul,add_mul]
  linarith

theorem centering_small {f g : ℕ → ℂ}
    (h : ∀ᶠ A in atTop, ‖f A - g A‖ * L A ^ 1 ≤ (A:ℝ)) :
    smallOnEven (fun A => f A - g A) := by
  intro ε hε
  obtain ⟨N,hN⟩ := eventually_atTop.1 (h.and (L_atTop.eventually (eventually_ge_atTop (1/ε))))
  refine ⟨N,fun A hA _ => ?_⟩
  obtain ⟨hb,hL⟩ := hN A hA
  rw [pow_one] at hb
  refine (Complex.abs_re_le_norm _).trans ?_
  apply le_of_mul_le_mul_right _ (zero_lt_one.trans_le (one_L A))
  rw [mul_right_comm ε]
  exact hb.trans (show (A:ℝ) ≤ ε * L A * A from
    le_mul_of_one_le_left (Nat.cast_nonneg _) ((div_le_iff₀' hε).mp hL))

theorem prime_difference_iff_centered :
    smallOnEven (fun A => aggregate original A - aggregate primeRow A) ↔
      smallOnEven (centeredSum cofactorRow) :=
  prime_difference_iff_cut.trans
    (small_iff_of_difference (centering_small (cofactor_centering_all_log 1)))

theorem two_bd_iff_centered :
    receiptStatement ↔ smallOnEven centeredCut := by
  refine two_bd_iff_prime_plus_cut.trans (small_iff_of_difference ?_)
  have h := small_add (centering_small (prime_centering_all_log 1))
    (centering_small (cofactor_centering_all_log 1))
  have he : (fun A => aggregate primeRow A + cofactorCut A - centeredCut A) =
      (fun A => aggregate primeRow A - centeredSum primeRow A +
        (cofactorCut A - centeredSum cofactorRow A)) := by
    funext A
    unfold centeredCut
    ring
  rw [he]
  exact h

theorem two_bd_iff_centered_prime_of_cofactor (hc : smallOnEven (centeredSum cofactorRow)) :
    receiptStatement ↔ smallOnEven (centeredSum primeRow) :=
  (two_bd_iff_primeRow_of_difference (prime_difference_iff_centered.mpr hc)).trans
    (small_iff_of_difference (centering_small (prime_centering_all_log 1)))

end GoldbachCollab.MajorBridge
end
