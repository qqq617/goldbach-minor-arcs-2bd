import GcdTail
import Mathlib.Data.Nat.Totient

/-! Note 293. The complete unit-class mean for the right column. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge

def unitMu (D y : ℕ) : ℝ :=
  ∑ m ∈ Icc 1 y with m.Coprime D, mob m / m.totient

def unitCoeff (d : ℕ) : ℝ := mob d / ((d:ℝ) * d.totient)

def coprimeHarm (D y : ℕ) : ℝ :=
  ∑ m ∈ Icc 1 y with m.Coprime D, mob m / m

theorem divisor_rectangle {R : Type*} [AddCommMonoid R] (y : ℕ) (f : ℕ → ℕ → R) :
    (∑ m ∈ Icc 1 y, ∑ d ∈ m.divisors, f d (m/d)) =
    ∑ d ∈ Icc 1 y, ∑ k ∈ Icc 1 (y/d), f d k := by
  rw [sum_sigma',sum_sigma']
  symm
  refine sum_bij (fun p _ => (⟨p.1*p.2,p.1⟩ : (m : ℕ) × ℕ)) ?_ ?_ ?_ ?_
  · rintro ⟨d,k⟩ h
    obtain ⟨hd,hk⟩ := mem_sigma.mp h
    have hd0 := (mem_Icc.mp hd).1
    have hp := Nat.mul_pos hd0 (mem_Icc.mp hk).1
    exact mem_sigma.mpr ⟨mem_Icc.mpr ⟨hp, by
      rw [Nat.mul_comm]
      exact (Nat.le_div_iff_mul_le hd0).mp (mem_Icc.mp hk).2⟩,
      Nat.mem_divisors.mpr ⟨dvd_mul_right ..,hp.ne'⟩⟩
  · rintro ⟨d,k⟩ h ⟨a,b⟩ _ he
    have hd : d=a := congrArg (fun p : (m : ℕ) × ℕ => p.2) he
    subst a
    have hd0 := (mem_Icc.mp (mem_sigma.mp h).1).1
    have hk : k=b := Nat.eq_of_mul_eq_mul_left hd0 (congrArg Sigma.fst he)
    subst b
    rfl
  · rintro ⟨m,d⟩ h
    obtain ⟨hm,hd⟩ := mem_sigma.mp h
    obtain ⟨hm0,hmy⟩ := mem_Icc.mp hm
    have hp := Nat.pos_of_mem_divisors hd
    have hdv := Nat.dvd_of_mem_divisors hd
    have hle := Nat.le_of_dvd hm0 hdv
    exact ⟨⟨d,m/d⟩,mem_sigma.mpr ⟨mem_Icc.mpr ⟨hp,hle.trans hmy⟩,
      mem_Icc.mpr ⟨Nat.div_pos hle hp,Nat.div_le_div_right hmy⟩⟩, by
        dsimp; rw [Nat.mul_div_cancel' hdv]⟩
  · rintro ⟨d,k⟩ h
    have hd0 := (mem_Icc.mp (mem_sigma.mp h).1).1
    dsimp
    rw [Nat.mul_div_cancel_left _ hd0]

theorem totient_reciprocal {m : ℕ} (hm : 0 < m) :
    ((m.totient:ℝ))⁻¹ ≤ tau m / m := by
  have hphi := Nat.totient_pos.mpr hm
  have he : (m:ℝ) = ∑ d ∈ m.divisors, (d.totient:ℝ) := by
    rw [← Nat.cast_sum,Nat.sum_totient]
  have h : (m:ℝ) ≤ tau m * m.totient := by
    calc
      _ = _ := he
      _ ≤ ∑ _d ∈ m.divisors, (m.totient:ℝ) := by
        refine sum_le_sum fun d hd => Nat.cast_le.mpr ?_
        exact Nat.le_of_dvd hphi (Nat.totient_dvd_of_dvd (Nat.dvd_of_mem_divisors hd))
      _ = _ := by rw [sum_const,nsmul_eq_mul,tau]
  rw [inv_eq_one_div,div_le_div_iff₀ (by positivity) (by positivity),one_mul]
  exact h

theorem unitCoeff_bound {d : ℕ} (hd : 0 < d) :
    |unitCoeff d| ≤ tau d / d / d := by
  rw [unitCoeff,abs_div,abs_of_nonneg (by positivity : (0:ℝ) ≤ d * (d.totient:ℝ)),
    mul_comm (d:ℝ), div_mul_eq_div_div]
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
  rw [div_eq_mul_inv]
  simpa using (mul_le_mul (mob_le d) (totient_reciprocal hd) (by positivity) zero_le_one)

theorem unitMu_local (D : ℕ) {m : ℕ} (hm : 0 < m) :
    (if m.Coprime D then mob m / m.totient else 0) =
    ∑ d ∈ m.divisors, if (d*(m/d)).Coprime D ∧ (m/d).Coprime d then
      unitCoeff d * (mob (m/d) / (m/d:ℕ)) else 0 := by
  have ht : (∑ d ∈ m.divisors, ((m/d:ℕ).totient:ℝ)) = m := by
    rw [← Nat.cast_sum,Nat.sum_div_divisors,Nat.sum_totient]
  calc
    _ = ∑ d ∈ m.divisors, ((m/d:ℕ).totient:ℝ) *
        ((if m.Coprime D then mob m / m.totient else 0) / m) := by
      rw [← sum_mul,ht,mul_div_cancel₀ _ (by positivity)]
    _ = _ := by
      refine sum_congr rfl fun d hd => ?_
      have hdv := Nat.dvd_of_mem_divisors hd
      have hd0 := Nat.pos_of_mem_divisors hd
      have hk0 := Nat.div_pos (Nat.le_of_dvd hm hdv) hd0
      have he := Nat.mul_div_cancel' hdv
      rw [he]
      by_cases hc : (m/d).Coprime d
      · by_cases hD : m.Coprime D
        · have hp := Nat.totient_pos.mpr hd0
          have hq := Nat.totient_pos.mpr hk0
          have h1 := mob_mul hc.symm
          have h2 := Nat.totient_mul hc.symm
          rw [he] at h1 h2
          have h3 := congrArg (Nat.cast (R:=ℝ)) he
          rw [Nat.cast_mul] at h3
          rw [ite_eq_left hD,ite_eq_left ⟨hD,hc⟩,h1,h2,Nat.cast_mul,← h3,unitCoeff]
          field_simp
        · simp [hD]
      · have hns : ¬ Squarefree m := fun hs => hc (Nat.coprime_of_squarefree_mul
          (show Squarefree (d * (m/d)) by rwa [he])).symm
        simp [hc,mob,ArithmeticFunction.moebius_eq_zero_of_not_squarefree hns]

theorem unitMu_convolution (D y : ℕ) :
    unitMu D y = ∑ d ∈ Icc 1 y with d.Coprime D, unitCoeff d * coprimeHarm (D*d) (y/d) := by
  let f := fun d k : ℕ => if (d*k).Coprime D ∧ k.Coprime d then
    unitCoeff d * (mob k / k) else 0
  unfold unitMu
  rw [sum_filter]
  calc
    _ = ∑ m ∈ Icc 1 y, ∑ d ∈ m.divisors, f d (m/d) :=
      sum_congr rfl fun m hm => unitMu_local D (mem_Icc.mp hm).1
    _ = _ := by
      rw [divisor_rectangle y f,sum_filter]
      refine sum_congr rfl fun d _ => ?_
      by_cases h : d.Coprime D
      · rw [ite_eq_left h,coprimeHarm,mul_sum,sum_filter]
        refine sum_congr rfl fun k _ => ?_
        have he : (d*k).Coprime D ∧ k.Coprime d ↔ k.Coprime (D*d) := by
          rw [Nat.coprime_mul_iff_left,Nat.coprime_mul_iff_right]
          exact ⟨fun hp => ⟨hp.1.2,hp.2⟩,fun hp => ⟨⟨h,hp.1⟩,hp.2⟩⟩
        simp only [f,he]
      · simp [h,f,Nat.coprime_mul_iff_left]

theorem unit_log_small (k : ℕ) :
    ∀ᶠ A : ℕ in atTop, L A ^ k ≤ (A:ℝ)^(1/256:ℝ) := by
  obtain ⟨C,_,hC⟩ := L_pow_le (k*256+1)
  filter_upwards [eventually_ge_atTop 1,L_atTop.eventually (eventually_ge_atTop C)] with A hA h
  have hL := zero_lt_one.trans_le (one_L A)
  have hb : (L A ^ k)^256 ≤ (A:ℝ) := by
    apply le_of_mul_le_mul_right _ hL
    rw [← pow_mul,← pow_succ,mul_comm (A:ℝ)]
    exact (hC _ hA).trans (mul_le_mul_of_nonneg_right h (Nat.cast_nonneg _))
  have hle := Real.rpow_le_rpow (by positivity) hb (show (0:ℝ) ≤ 1/256 by norm_num)
  rwa [← Real.rpow_natCast_mul (by positivity),show (↑(256:ℕ):ℝ)*(1/256)=1 by norm_num,
    Real.rpow_one] at hle

theorem unitU_bound {A : ℕ} (hA : 1 ≤ A) : 1 ≤ U A ∧ U A ≤ A := by
  have ha : (1:ℝ) ≤ A := by exact_mod_cast hA
  refine ⟨Nat.le_floor (by simpa using Real.one_le_rpow ha (show (0:ℝ) ≤ 1/16 by norm_num)), ?_⟩
  exact_mod_cast (U_le A).trans ((Real.rpow_le_rpow_of_exponent_le ha
    (by norm_num : (1:ℝ)/16 ≤ 1)).trans_eq (Real.rpow_one _))

def unitScale (A : ℕ) := A^2 * U A

theorem le_unitScale {A : ℕ} (hA : 1 ≤ A) : A ≤ unitScale A :=
  (Nat.le_self_pow (by decide : 2 ≠ 0) _).trans
    (Nat.le_mul_of_pos_right _ (unitU_bound hA).1)

theorem unitScale_input {A g d : ℕ} (hA : 1 ≤ A)
    (ha : (2:ℝ) ≤ (A:ℝ)^(1/320:ℝ)) (hg : 0 < g) (hd : 0 < d)
    (hg' : (g:ℝ) ≤ (A:ℝ)^(1/256:ℝ)) (hd' : (d:ℝ) ≤ (A:ℝ)^(1/256:ℝ)) :
    (unitScale A:ℝ)^(1/40:ℝ) ≤ ((U A / g / d:ℕ):ℝ) := by
  have hA' : (0:ℝ) < A := by exact_mod_cast hA
  have hB : (1:ℝ) ≤ unitScale A := by exact_mod_cast hA.trans (le_unitScale hA)
  have hpow : (unitScale A:ℝ)^(1/40:ℝ) ≤ (A:ℝ)^(33/640:ℝ) := by
    have hu : (unitScale A:ℝ) ≤ (A:ℝ)^(2+1/16:ℝ) := by
      rw [unitScale,Nat.cast_mul,Nat.cast_pow,Real.rpow_add hA',Real.rpow_two]
      exact mul_le_mul_of_nonneg_left (U_le _) (sq_nonneg _)
    refine (Real.rpow_le_rpow (by positivity) hu (by norm_num : (0:ℝ) ≤ 1/40)).trans_eq ?_
    rw [← Real.rpow_mul hA'.le]
    norm_num
  rw [Nat.div_div_eq_div_mul]
  by_contra! h
  have h1 := Real.one_le_rpow hB (by norm_num : (0:ℝ) ≤ 1/40)
  have h2 : ((U A / (g*d):ℕ):ℝ)+1 ≤ (A:ℝ)^(1/320:ℝ) * (A:ℝ)^(33/640:ℝ) := by
    apply le_trans _ (mul_le_mul ha hpow (by positivity) (by positivity))
    linarith
  have h3 : (U A:ℝ) + 1 ≤ (((U A / (g*d):ℕ):ℝ)+1) * ((g:ℝ)*d) := by
    have ht : U A / (g*d) < U A / (g*d)+1 := Nat.lt_succ_self _
    have hdv := (Nat.div_lt_iff_lt_mul (Nat.mul_pos hg hd)).mp ht
    exact_mod_cast Nat.succ_le_of_lt hdv
  have h4 := h3.trans (mul_le_mul h2 (mul_le_mul hg' hd' (by positivity)
    (by positivity)) (by positivity) (by positivity))
  rw [← Real.rpow_add hA', ← Real.rpow_add hA', ← Real.rpow_add hA'] at h4
  norm_num at h4
  exact (Nat.lt_floor_add_one ((A:ℝ)^(1/16:ℝ))).not_ge h4

theorem coprimeHarm_abs {A y : ℕ} (hA : 1 ≤ A) (hy : y ≤ A) (D : ℕ) :
    |coprimeHarm D y| ≤ L A := by
  unfold coprimeHarm
  refine (abs_sum_le_sum_abs ..).trans (le_trans ?_ (harmonic_le_L hA le_rfl))
  refine le_trans (b := ∑ m ∈ Icc 1 y with m.Coprime D, (m:ℝ)⁻¹) ?_ ?_
  · refine sum_le_sum fun m _ => ?_
    rw [abs_div,abs_of_nonneg (Nat.cast_nonneg (α:=ℝ) m),← one_div]
    exact div_le_div_of_nonneg_right (mob_le m) (Nat.cast_nonneg _)
  · exact sum_le_sum_of_subset_of_nonneg
      ((filter_subset _ _).trans (Icc_subset_Icc_right hy)) (fun _ _ _ => by positivity)

theorem unitHarm_scaled (J : ℕ) :
    ∀ᶠ A : ℕ in atTop, ∀ g D d : ℕ, 0 < g → (g:ℝ) ≤ (A:ℝ)^(1/256:ℝ) →
    1 ≤ D → D ≤ A^2 → 1 ≤ d → d ≤ U A / g →
    |coprimeHarm (D*d) (U A / g / d)| / d ≤ eta J A := by
  have ht : Tendsto unitScale atTop atTop :=
    tendsto_atTop_mono' atTop (by
      filter_upwards [eventually_ge_atTop 1] with A hA
      exact le_unitScale hA) tendsto_id
  have hlim : Tendsto (fun A : ℕ => (A:ℝ)^(1/320:ℝ)) atTop atTop :=
    (tendsto_rpow_atTop (by norm_num : (0:ℝ)<1/320)).comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop 1,ht.eventually (harmonic_mu_all J),
    unit_log_small (J+1), hlim.eventually (eventually_ge_atTop 2)]
    with A hA hm hs ha g D d hg hg' hD hD' hd hd'
  have hL := zero_lt_one.trans_le (one_L A)
  have hU := (unitU_bound hA).2
  have hB := le_unitScale hA
  have hy : U A / g / d ≤ A := (Nat.div_le_self ..).trans ((Nat.div_le_self ..).trans hU)
  by_cases h : (d:ℝ) ≤ L A ^ (J+1)
  · have hdm := hd'.trans (Nat.div_le_self ..)
    have hb := hm (D*d) (U A / g / d) (Nat.mul_pos hD hd) (Nat.mul_le_mul hD' hdm)
      (unitScale_input hA ha hg hd hg' (h.trans hs)) (hy.trans hB)
    refine (div_le_self (abs_nonneg _) (by exact_mod_cast hd)).trans (hb.trans ?_)
    unfold eta
    rw [← one_div,← one_div]
    exact one_div_le_one_div_of_le (pow_pos hL _) (pow_le_pow_left₀ hL.le (L_mono hB) _)
  · have hp := coprimeHarm_abs hA hy (D*d)
    unfold eta
    rw [← one_div,div_le_div_iff₀ (by positivity) (by positivity), one_mul]
    exact (mul_le_mul_of_nonneg_right hp (by positivity)).trans (by rw [← pow_succ']; exact (lt_of_not_ge h).le)

theorem unitMu_all (J : ℕ) :
    ∀ᶠ A : ℕ in atTop, ∀ g D : ℕ, 0 < g → (g:ℝ) ≤ (A:ℝ)^(1/256:ℝ) →
      1 ≤ D → D ≤ A^2 → |unitMu D (U A / g)| ≤ eta J A := by
  filter_upwards [eventually_ge_atTop 1,unitHarm_scaled (J+2)] with A hA hh g D hg hg' hD hD'
  have ht := tau_harm hA 1
  norm_num at ht
  have hL := zero_lt_one.trans_le (one_L A)
  have hsub : (Icc 1 (U A/g)).filter (fun d => d.Coprime D) ⊆ Icc 1 A :=
    (filter_subset ..).trans (Icc_subset_Icc_right
      ((Nat.div_le_self ..).trans (unitU_bound hA).2))
  rw [unitMu_convolution]
  refine (abs_sum_le_sum_abs ..).trans ?_
  calc
    _ ≤ ∑ d ∈ Icc 1 (U A/g) with d.Coprime D, tau d / d * eta (J+2) A := by
      refine sum_le_sum fun d hd => ?_
      obtain ⟨hd0,hd1⟩ := mem_Icc.mp (mem_filter.mp hd).1
      rw [abs_mul]
      refine (mul_le_mul_of_nonneg_right (unitCoeff_bound hd0) (abs_nonneg _)).trans ?_
      rw [div_mul_eq_mul_div, mul_div_assoc]
      exact mul_le_mul_of_nonneg_left (hh g D d hg hg' hD hD' hd0 hd1)
        (div_nonneg (tau_nonneg _) (by positivity))
    _ ≤ L A^2 * eta (J+2) A := by
      rw [← sum_mul]
      apply mul_le_mul_of_nonneg_right _ (eta_nonneg ..)
      exact (sum_le_sum_of_subset_of_nonneg hsub (fun d _ _ =>
        div_nonneg (tau_nonneg _) (Nat.cast_nonneg _))).trans ht
    _ = eta J A := by
      unfold eta
      rw [pow_add]
      field_simp

end GoldbachCollab.MajorBridge
end
