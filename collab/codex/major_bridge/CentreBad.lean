import CentreGood

/-! Count the large shared divisors, including all diagonal rows. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

def bad (n v a b : ℕ) : Prop :=
  ∃ g ∈ (n*(n-b*v)).divisors, Z n < g ∧ g ∣ n-a*v

def badWeight (n v a b : ℕ) : ℝ := if bad n v a b then 1 else 0

theorem z_bound {n : ℕ} (hn : 1 ≤ n) : 1 ≤ Z n ∧ Z n ≤ U n := by
  have hn' : (1:ℝ) ≤ n := by exact_mod_cast hn
  exact ⟨Nat.le_floor (Real.one_le_rpow hn' (by norm_num)),
    Nat.floor_mono (Real.rpow_le_rpow_of_exponent_le hn' (by norm_num : (1:ℝ)/32 ≤ 1/16))⟩

theorem single_modulus {n v g : ℕ} (hn : 1 ≤ n) (hv : 1 ≤ v) (hg : Z n < g) :
    (v:ℝ) * ((slice n v).filter (fun a => g ∣ n-a*v)).card ≤
      n * ((n.gcd v : ℝ) + 1) / Z n := by
  let S := (slice n v).filter (fun a => g ∣ n-a*v)
  change (v:ℝ) * S.card ≤ _
  by_cases hs : S.Nonempty
  · let r := g.gcd v
    let q := g/r
    have hg0 : 0 < g := (Nat.zero_le _).trans_lt hg
    have hr0 : 0 < r := Nat.gcd_pos_of_pos_left _ hg0
    have hrg : r ∣ g := Nat.gcd_dvd_left ..
    have hrv : r ∣ v := Nat.gcd_dvd_right ..
    have hq0 : 0 < q := Nat.div_pos (Nat.le_of_dvd hg0 hrg) hr0
    have he (a : ℕ) (ha : a ∈ S) : a*v ≡ n [MOD g] :=
      (Nat.modEq_iff_dvd' (win_le (mem_filter.mp (mem_filter.mp ha).1).2)).mpr (mem_filter.mp ha).2
    have hc : S.card ≤ n / v / q + 1 := by
      apply le_trans _ (card_range (n/v/q+1)).le
      refine card_le_card_of_injOn (fun a => a/q) ?_ ?_
      · intro a ha
        exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right
          ((Nat.le_div_iff_mul_le hv).mpr (win_le (mem_filter.mp (mem_filter.mp ha).1).2))))
      · intro a ha b hb hab
        exact Nat.ext_div_modEq hab
          (Nat.ModEq.cancel_right_div_gcd hg0 ((he a ha).trans (he b hb).symm))
    obtain ⟨a,ha⟩ := hs
    have hza : Z n ≤ a := (z_bound hn).2.trans
      (mem_Ioc.mp (mem_filter.mp (mem_filter.mp ha).1).1).1.le
    have hvz : v * Z n ≤ n := by
      rw [Nat.mul_comm]
      exact (Nat.mul_le_mul_right v hza).trans (win_le (mem_filter.mp (mem_filter.mp ha).1).2)
    have hnr : r ≤ n.gcd v := Nat.le_of_dvd (Nat.gcd_pos_of_pos_right _ hv)
      (Nat.dvd_gcd (((he a ha).dvd_iff hrg).mp (dvd_mul_of_dvd_right hrv a)) hrv)
    have hnum : v * (n/v/q) * Z n ≤ n * n.gcd v := by
      calc
        _ ≤ v * (n/v/q) * g := Nat.mul_le_mul_left _ hg.le
        _ = (v*((n/v/q)*q))*r := by
          rw [show g = r*q from (Nat.mul_div_cancel' hrg).symm]
          ring
        _ ≤ _ := Nat.mul_le_mul ((Nat.mul_le_mul_left _ (Nat.div_mul_le_self _ _)).trans
          (Nat.mul_div_le n v)) hnr
    have hb : v * S.card * Z n ≤ n*(n.gcd v+1) := by
      apply (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left v hc)).trans
      rw [Nat.mul_add,Nat.add_mul,Nat.mul_add,Nat.mul_one,Nat.mul_one]
      exact Nat.add_le_add hnum hvz
    rw [le_div_iff₀ (by exact_mod_cast (z_bound hn).1 : (0:ℝ)<Z n)]
    exact_mod_cast hb
  · rw [not_nonempty_iff_eq_empty.mp hs,card_empty,Nat.cast_zero,mul_zero]
    positivity

theorem gcd_harm {n : ℕ} (hn : 1 ≤ n) :
    (∑ v ∈ Icc 1 n, ((n.gcd v:ℝ)+1)/v) ≤ (tau n + 1)*L n := by
  have hd (d : ℕ) (hd : d ∈ n.divisors) :
      (∑ v ∈ Icc 1 n with d ∣ v, (d:ℝ)/v) ≤ L n := by
    have hp := Nat.pos_of_mem_divisors hd
    apply le_trans _ (harmonic_le_L hn le_rfl)
    refine sum_le_sum_of_injOn (fun v => v/d) ?_ ?_ ?_ (fun _ _ _ => by positivity)
    · intro v hv w hw he
      exact (Nat.mul_div_cancel' (mem_filter.mp hv).2).symm.trans
        ((congrArg (d * ·) he).trans (Nat.mul_div_cancel' (mem_filter.mp hw).2))
    · intro z hz
      obtain ⟨v,hv,rfl⟩ := mem_image.mp hz
      obtain ⟨hv,h⟩ := mem_filter.mp hv
      exact mem_Icc.mpr ⟨Nat.div_pos (Nat.le_of_dvd (mem_Icc.mp hv).1 h) hp,
        (Nat.div_le_self ..).trans (mem_Icc.mp hv).2⟩
    · intro v hv
      obtain ⟨k,hk⟩ := (mem_filter.mp hv).2
      rw [hk,Nat.mul_div_cancel_left _ hp,Nat.cast_mul,div_mul_eq_div_div,div_self (Nat.cast_ne_zero.mpr hp.ne')]
      simp
  simp_rw [add_div,one_div]
  rw [sum_add_distrib,add_mul,one_mul]
  refine add_le_add ?_ (harmonic_le_L hn le_rfl)
  calc
    _ ≤ ∑ v ∈ Icc 1 n, ∑ d ∈ n.divisors with d ∣ v, (d:ℝ)/v := by
      refine sum_le_sum fun v _ => ?_
      exact single_le_sum (f:=fun d : ℕ => (d:ℝ)/v) (fun _ _ => by positivity)
        (mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_left n v,Nat.ne_of_gt hn⟩,Nat.gcd_dvd_right n v⟩)
    _ = ∑ d ∈ n.divisors, ∑ v ∈ Icc 1 n with d ∣ v, (d:ℝ)/v := by
      simp only [sum_filter]
      rw [sum_comm]
    _ ≤ _ := (sum_le_sum hd).trans (by rw [sum_const,nsmul_eq_mul]; exact le_rfl)

theorem bad_mass {n : ℕ} (hn : 1 ≤ n) {T : ℝ} (ht : 1 ≤ T)
    (hd : ∀ m ≤ n, tau m ≤ T) :
    mass n (badWeight n) ≤ 2 * (n:ℝ)^2 * T^3 * L n / Z n := by
  have ht0 := zero_le_one.trans ht
  have hL := zero_le_one.trans (one_L n)
  have hz : (0:ℝ) < Z n := by exact_mod_cast (z_bound hn).1
  have hh (v : ℕ) (hv : v ∈ Icc 1 n) (b : ℕ) (hb : b ∈ slice n v) :
      (v:ℝ) * (∑ a ∈ slice n v, badWeight n v a b) ≤
      T^2 * (n * ((n.gcd v:ℝ)+1) / Z n) := by
    let D := (n*(n-b*v)).divisors.filter (fun g => Z n < g)
    have hc : (D.card:ℝ) ≤ T^2 := by
      apply (Nat.cast_le.mpr (card_le_card (filter_subset _ _))).trans
      have hp := Nat.sub_pos_of_lt (win_lt (mem_filter.mp hb).2)
      rw [sq]
      exact (tau_mul hn hp).trans (mul_le_mul (hd n le_rfl) (hd _ (Nat.sub_le ..)) (tau_nonneg _) ht0)
    calc
      _ ≤ (v:ℝ) * (∑ a ∈ slice n v, ∑ g ∈ D, if g ∣ n-a*v then (1:ℝ) else 0) := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        refine sum_le_sum fun a _ => ?_
        unfold badWeight
        split
        · rename_i h
          obtain ⟨g,hg,hz,hh⟩ := h
          have h1 := single_le_sum (s:=D) (f:=fun i => if i ∣ n-a*v then (1:ℝ) else 0)
            (fun i _ => by split <;> norm_num) (mem_filter.mpr ⟨hg,hz⟩)
          simpa only [hh,ite_true] using h1
        · exact sum_nonneg fun _ _ => by split <;> norm_num
      _ ≤ _ := by
        rw [sum_comm,mul_sum]
        refine le_trans (sum_le_sum (g:=fun _ => (n:ℝ) * ((n.gcd v:ℝ)+1) / Z n) (fun g hg => ?_)) ?_
        · rw [← sum_filter,sum_const,nsmul_eq_mul,mul_one]
          exact single_modulus hn (mem_Icc.mp hv).1 (mem_filter.mp hg).2
        · rw [sum_const,nsmul_eq_mul]
          exact mul_le_mul_of_nonneg_right hc (by positivity)
  calc
    _ ≤ ∑ v ∈ Icc 1 n, ((n:ℝ)^2 * T^2 / Z n) * (((n.gcd v:ℝ)+1)/v) := by
      refine sum_le_sum fun v hv => ?_
      have vp : (0:ℝ) < v := by exact_mod_cast (mem_Icc.mp hv).1
      rw [mul_sum]
      apply (sum_le_sum (hh v hv)).trans
      rw [sum_const,nsmul_eq_mul]
      have hh' : ((slice n v).card : ℝ) ≤ (n:ℝ)/v := by
        rw [le_div_iff₀ vp,mul_comm]
        exact slice_card (mem_Icc.mp hv).1
      apply (mul_le_mul_of_nonneg_right hh' (by positivity)).trans
      exact le_of_eq (by ring)
    _ ≤ _ := by
      rw [← mul_sum]
      apply (mul_le_mul_of_nonneg_left (gcd_harm hn) (by positivity)).trans
      have h1 : tau n + 1 ≤ 2*T := by linarith [hd n le_rfl]
      apply (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right h1 hL) (by positivity)).trans
      exact le_of_eq (by ring)

#print axioms bad_mass

end GoldbachCollab.MajorBridge
end
