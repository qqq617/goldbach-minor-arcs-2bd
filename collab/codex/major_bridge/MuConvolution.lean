import CentreSplit

/-! The uniform coprime sum is a finite divisor convolution with the plain sum. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

def plainMu (t : ℕ) := ∑ j ∈ Icc 1 t, mob j / j
def PlainEstimateAt (J : ℕ) : Prop := ∃ K : ℝ, 0 ≤ K ∧ ∀ t : ℕ, 1 ≤ t → |plainMu t| * L t ^ J ≤ K
def PlainEstimate : Prop := PlainEstimateAt 100
def smoothDiv (F y : ℕ) := (Icc 1 y).filter (· ∣ F)
def modulusPower (n D : ℕ) := D^(Nat.log 2 n + 1)

theorem smooth_factor (D k : ℕ) {m : ℕ} (hm : 1 ≤ m) (hk : m < 2^k) :
    ∃ u q : ℕ, m = u*q ∧ u ∣ D^k ∧ q.Coprime D := by
  induction k generalizing m with
  | zero => simp at hk; omega
  | succ k ih =>
    by_cases hc : m.Coprime D
    · exact ⟨1,m,(one_mul _).symm,one_dvd _,hc⟩
    let g := m.gcd D
    have hg : 2 ≤ g := by
      have hg1 : 0 < g := Nat.gcd_pos_of_pos_left _ hm
      have hg2 : g ≠ 1 := hc
      omega
    have hg0 : 0 < g := by omega
    have hgm : g ∣ m := Nat.gcd_dvd_left ..
    have hge : g*(m/g) = m := Nat.mul_div_cancel' hgm
    have hj : m/g < 2^k := by
      by_contra! h
      rw [pow_succ', ← hge] at hk
      exact hk.not_ge (Nat.mul_le_mul hg h)
    obtain ⟨u,q,he,hu,hq⟩ := ih (Nat.div_pos (Nat.le_of_dvd hm hgm) hg0) hj
    refine ⟨g*u,q,?_,?_,hq⟩
    · exact hge.symm.trans ((congrArg (g * ·) he).trans (mul_assoc g u q).symm)
    · rw [pow_succ']
      exact Nat.mul_dvd_mul (Nat.gcd_dvd_right ..) hu

theorem mob_sum_unit (u : ℕ) :
    (∑ j ∈ u.divisors, mob j) = if u = 1 then 1 else 0 := by
  by_cases h : u=1
  · simp [h,mob]
  · have hz : (∑ j ∈ u.divisors, ArithmeticFunction.moebius j) = 0 := by
      rw [← ArithmeticFunction.coe_mul_zeta_apply (f:=ArithmeticFunction.moebius),
        ArithmeticFunction.moebius_mul_coe_zeta, ArithmeticFunction.one_apply_ne h]
    rw [ite_eq_right h]
    unfold mob
    exact_mod_cast hz

theorem smooth_invert (D k : ℕ) {m : ℕ} (hm : 1 ≤ m) (hk : m < 2^k) :
    (∑ h ∈ m.divisors with h ∣ D^k, mob (m/h)) = if m.Coprime D then mob m else 0 := by
  obtain ⟨u,q,rfl,hu,hq⟩ := smooth_factor D k hm hk
  have hu0 : u ≠ 0 := by intro h; simp [h] at hm
  have hqk := hq.pow_right k
  have he : (u*q).gcd (D^k) = u := by rw [hqk.gcd_mul_right_cancel, Nat.gcd_eq_left hu]
  have hs : ((u*q).divisors.filter (· ∣ D^k)) = u.divisors := by
    ext d
    simp only [mem_filter,Nat.mem_divisors,hu0,Nat.ne_of_gt hm, ne_eq, not_false_eq_true, and_true]
    rw [← Nat.dvd_gcd_iff,he]
  rw [hs]
  calc
    _ = ∑ d ∈ u.divisors, mob (u/d) * mob q := by
      refine sum_congr rfl fun d hd => ?_
      have hh := Nat.dvd_of_mem_divisors hd
      rw [Nat.mul_comm u q,Nat.mul_div_assoc _ hh,Nat.mul_comm q]
      exact mob_mul (hqk.of_dvd_right ((Nat.div_dvd_of_dvd hh).trans hu)).symm
    _ = (if u = 1 then 1 else 0) * mob q := by
      rw [← sum_mul,Nat.sum_div_divisors,mob_sum_unit]
    _ = _ := by
      by_cases hc : (u*q).Coprime D
      · have h1 : u = 1 := he.symm.trans (hc.pow_right k)
        simp [h1,hq]
      · have h1 : u ≠ 1 := by intro h; apply hc; simpa [h] using hq
        simp [h1,hc]

theorem convolution_eq {n y : ℕ} (hy : y ≤ n) (D : ℕ) :
    (∑ m ∈ Icc 1 y with m.Coprime D, mob m / m) =
      ∑ h ∈ smoothDiv (modulusPower n D) y, (h:ℝ)⁻¹ * plainMu (y/h) := by
  let F := modulusPower n D
  calc
    _ = ∑ m ∈ Icc 1 y, ∑ h ∈ m.divisors with h ∣ F, mob (m/h) / m := by
      rw [sum_filter]
      refine sum_congr rfl fun m hm => ?_
      have hk := ((mem_Icc.mp hm).2.trans hy).trans_lt (Nat.lt_pow_succ_log_self (by decide : 1 < 2) n)
      rw [← sum_div,show (∑ h ∈ m.divisors with h ∣ F, mob (m/h)) = _ from
        smooth_invert D (Nat.log 2 n+1) (mem_Icc.mp hm).1 hk]
      split <;> simp
    _ = ∑ h ∈ smoothDiv F y, ∑ j ∈ Icc 1 (y/h), (h:ℝ)⁻¹ * (mob j / j) := by
      let A := fun m : ℕ => m.divisors.filter (· ∣ F)
      let B := fun h : ℕ => Icc 1 (y/h)
      rw [sum_sigma',sum_sigma']
      symm
      refine sum_bij (fun p _ => (⟨p.1*p.2,p.1⟩ : (m : ℕ) × ℕ)) ?_ ?_ ?_ ?_
      · rintro ⟨h,j⟩ hp
        obtain ⟨hh,hj⟩ := mem_sigma.mp hp
        have hh0 := (mem_Icc.mp (mem_filter.mp hh).1).1
        have hp0 := Nat.mul_pos hh0 (mem_Icc.mp hj).1
        exact mem_sigma.mpr ⟨mem_Icc.mpr ⟨hp0, by
          rw [Nat.mul_comm]
          exact (Nat.le_div_iff_mul_le hh0).mp (mem_Icc.mp hj).2⟩,
          mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dvd_mul_right ..,hp0.ne'⟩,(mem_filter.mp hh).2⟩⟩
      · rintro ⟨h,j⟩ hp ⟨g,l⟩ _ he
        have hh : h=g := congrArg (fun p : (m : ℕ) × ℕ => p.2) he
        subst g
        have hh0 := (mem_Icc.mp (mem_filter.mp (mem_sigma.mp hp).1).1).1
        have hj : j=l := Nat.eq_of_mul_eq_mul_left hh0 (congrArg Sigma.fst he)
        subst l
        rfl
      · rintro ⟨m,h⟩ hp
        obtain ⟨hm,hh⟩ := mem_sigma.mp hp
        obtain ⟨hm0,hmy⟩ := mem_Icc.mp hm
        obtain ⟨hd,hf⟩ := mem_filter.mp hh
        have hp0 := Nat.pos_of_mem_divisors hd
        have hdv := Nat.dvd_of_mem_divisors hd
        have hle := Nat.le_of_dvd hm0 hdv
        exact ⟨⟨h,m/h⟩,mem_sigma.mpr ⟨mem_filter.mpr ⟨mem_Icc.mpr ⟨hp0,hle.trans hmy⟩,hf⟩,
          mem_Icc.mpr ⟨Nat.div_pos hle hp0,Nat.div_le_div_right hmy⟩⟩, by
            dsimp; rw [Nat.mul_div_cancel' hdv]⟩
      · rintro ⟨h,j⟩ hp
        have hh0 := (mem_Icc.mp (mem_filter.mp (mem_sigma.mp hp).1).1).1
        dsimp
        rw [Nat.mul_div_cancel_left _ hh0,Nat.cast_mul,div_mul_eq_div_div,div_eq_mul_inv]
        ring
    _ = _ := by simp only [plainMu,mul_sum,F]

#print axioms convolution_eq

end GoldbachCollab.MajorBridge
end
