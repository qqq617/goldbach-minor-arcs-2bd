import LowerSixDivisor

/-! Note 320. Fixed endpoints and the half weight on the longer divisors. -/
noncomputable section
open Finset ArithmeticFunction
namespace GoldbachCollab.MajorBridge

theorem six_top_switch {x y z t u w q : ℝ}
    (hx : 0.1336 ≤ x) (hy : x ≤ y) (hz : y ≤ z) (ht : z ≤ t) (_hu : t ≤ u)
    (hw : w ≤ 0.272) (hq : q ≤ 0.5625)
    (hs : x+y+z+t+u+w ≤ 1) (hhi : 0.9998 ≤ u+w+q) :
    q+0.0002 ≤ x+u+w ∧ x+u+w ≤ 0.5992 ∧ x+w+q ≤ 0.981 := by
  exact ⟨by linarith, by linarith, by linarith⟩

theorem six_first_replacement {x y z t u w b η : ℝ}
    (hx : 0.1336 ≤ x) (hy : x ≤ y) (ht : z ≤ t) (hu : t ≤ u)
    (hb : b ≤ 0.5) (he : η ≤ 0.0625) (hs : x+y+z+t+u+w ≤ 1)
    (hl : x+y+w ≤ b+0.0002) :
    w ≤ 0.233 ∧ x+z+w ≤ 0.5333 ∧ 3*(x+z+w)-b+2*η-1-w ≤ -0.008 := by
  exact ⟨by linarith, by linarith, by linarith⟩

theorem six_second_replacement {x y z t u w b η : ℝ}
    (hx : 0.1336 ≤ x) (_hy : x ≤ y) (hz : y ≤ z)
    (hw : 0.212 ≤ w) (hb : b ≤ 0.5) (he : η ≤ 0.0625)
    (hs : 0.99999 ≤ x+y+z+t+u+w) (hq : t+u+w ≤ 0.5627)
    (hl : x+z+w ≤ b+0.0002) :
    b+0.005 ≤ y+z+w ∧ y+z+w ≤ 0.5212 ∧ 3*(y+z+w)-b+2*η-1-w ≤ -0.023 := by
  exact ⟨by linarith, by linarith, by linarith⟩

theorem six_replacement_off_diag {ν w η : ℝ}
    (hn : ν ≤ 0.5333) (hw : w ≤ 0.233) (he : η ≤ 0.0625) :
    3/2*(ν+η)-1 ≤ -0.1 ∧
    ν+η+3/2*w-1+7/192+2/3*(1/4-w) ≤ -0.006 := by
  exact ⟨by linarith, by linarith⟩

theorem six_low_slot {x y z t u w b η : ℝ}
    (hx : 0.1336 ≤ x) (hy : x ≤ y) (hz : y ≤ z) (ht : z ≤ t) (hu : t ≤ u)
    (hw : 0.212 ≤ w) (he : η ≤ 0.0625) (hq : b+η ≤ 0.5625)
    (hs : x+y+z+t+u+w ≤ 1) (hl : w ≤ (b+η)/2-0.0626) :
    x+y+w ≤ 0.5312 ∧ y+η ≤ 0.2261 ∧
    3*(x+y+w)-b+η-1-y ≤ -0.0002 ∧
    (x+y+w)+η+3/2*(y+η)-1+7/192+2/3*(1/4-y-η) ≤ -0.014 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem six_big_free_factor {B C g p η : ℝ}
    (hs : B+0.03053 ≤ C) (hg : g < B) (hp : C < p)
    (he : p+g = η) (he₁ : 0.0495 ≤ η) (he₂ : η ≤ 0.0625) :
    0.040015 < p ∧ g < 0.015985 := by
  exact ⟨by linarith, by linarith⟩

def sixTwiceWeight (n z : ℕ) : ℤ :=
  - ∑ d ∈ n.divisors with z < n/d, (if d ≤ z then 2 else 1) * sixMu2 d

theorem six_small_subset {a g z : ℕ} (hgp : 0 < g) (hg : g ≤ z)
    (hs : ∀ d : ℕ, d ≤ z → d ∣ a*g → d.Coprime a)
    {d : ℕ} (hd : d ∣ a*g) :
    d ≤ z ↔ d ∣ g := by
  constructor
  · intro h
    exact (hs d h hd).dvd_of_dvd_mul_left hd
  · intro h
    exact (Nat.le_of_dvd hgp h).trans hg

theorem six_tail_sum {a g z : ℕ} (ha : 0 < a) (hg : 0 < g)
    (hz : g ≤ z) (hs : ∀ d : ℕ, d ≤ z → d ∣ a*g → d.Coprime a) :
    (∑ d ∈ (a*g).divisors with ¬z < a*g/d, sixMu2 d) = sixMu2 a * moebius g := by
  have hc := (hs g hz (dvd_mul_left g a)).symm
  rw [← six_mu2_sum g, Finset.mul_sum]
  symm
  apply sum_bij (fun j _ => a*j)
  · intro j hj
    have h := (Nat.mem_divisors.mp hj).1
    rw [Finset.mem_filter, Nat.mem_divisors, not_lt, Nat.mul_div_mul_left _ _ ha]
    exact ⟨⟨Nat.mul_dvd_mul_left _ h, (mul_pos ha hg).ne'⟩, (Nat.div_le_self g j).trans hz⟩
  · intro i _ j _ h
    exact Nat.eq_of_mul_eq_mul_left ha h
  · intro d h
    rw [Finset.mem_filter, Nat.mem_divisors, not_lt] at h
    have ht := (six_small_subset hg hz hs (Nat.div_dvd_of_dvd h.1.1)).mp h.2
    have had : a ∣ d := by
      rw [← Nat.div_div_self h.1.1 h.1.2]
      apply Nat.dvd_div_of_mul_dvd
      rw [mul_comm]
      exact Nat.mul_dvd_mul_left a ht
    obtain ⟨j,rfl⟩ := had
    exact ⟨j,Nat.mem_divisors.mpr ⟨Nat.dvd_of_mul_dvd_mul_left ha h.1.1,hg.ne'⟩,rfl⟩
  · intro j hj
    exact (six_mu2_mult.map_mul_of_coprime
      (hc.of_dvd_right (Nat.mem_divisors.mp hj).1)).symm

theorem six_weight_id {a g z : ℕ} (ha : z < a) (hg : 0 < g)
    (hz : g ≤ z) (hs : ∀ d : ℕ, d ≤ z → d ∣ a*g → d.Coprime a)
    (hm : sixMu2 a = 3 * moebius a + 1) :
    sixTwiceWeight (a*g) z = 2 * moebius (a*g) := by
  have ha' : 0 < a := (hg.trans_le hz).trans ha
  have hc := (hs g hz (dvd_mul_left g a)).symm
  have hp := six_prefix_small ha' hg (Nat.lt_succ_of_le hz)
    (fun d hd => hs d (Nat.le_of_lt_succ hd))
  have hsub : ((a*g).divisors.filter fun d => z < a*g/d).filter (fun d => d ≤ z) =
      (a*g).divisors.filter (fun d => d < z+1) := by
    ext d
    rw [Finset.mem_filter, Finset.mem_filter, Finset.mem_filter, Nat.lt_succ_iff]
    constructor
    · rintro ⟨⟨hd,_⟩,h⟩
      exact ⟨hd,h⟩
    · rintro ⟨hd,h⟩
      have hh := (six_small_subset hg hz hs (Nat.mem_divisors.mp hd).1).mp h
      have h' : a ∣ a*g/d := by
        apply Nat.dvd_div_of_mul_dvd
        rw [mul_comm]
        exact Nat.mul_dvd_mul_left a hh
      exact ⟨⟨hd,ha.trans_le (Nat.le_of_dvd
        (Nat.div_pos (Nat.le_of_dvd (mul_pos ha' hg) (Nat.mem_divisors.mp hd).1)
          (Nat.pos_of_mem_divisors hd)) h')⟩,h⟩
  have hsplit (d : ℕ) : (if d ≤ z then (2:ℤ) else 1) * sixMu2 d =
      sixMu2 d + (if d ≤ z then sixMu2 d else 0) := by
    split <;> ring
  have ht := Finset.sum_filter_add_sum_filter_not (a*g).divisors
    (fun d => z < a*g/d) sixMu2
  rw [six_tail_sum ha' hg hz hs, six_mu2_sum] at ht
  unfold sixPrefix at hp
  unfold sixTwiceWeight
  simp only [hsplit, Finset.sum_add_distrib]
  rw [← Finset.sum_filter, hsub, hp]
  rw [isMultiplicative_moebius.map_mul_of_coprime hc, hm] at ht
  rw [isMultiplicative_moebius.map_mul_of_coprime hc]
  linarith

theorem six_coprime_large {p d z : ℕ} (hp : p.Prime) (hz : z < p)
    (hd : 0 < d) (hu : d ≤ z) : d.Coprime p :=
  Nat.Coprime.symm (hp.coprime_iff_not_dvd.mpr
    (fun h => (hu.trans_lt hz).not_ge (Nat.le_of_dvd hd h)))

theorem six_half_one {p g z : ℕ} (hp : p.Prime) (hz : z < p) (hg : 0 < g)
    (h : g ≤ z) :
    sixTwiceWeight (p*g) z = 2 * moebius (p*g) := by
  apply six_weight_id hz hg h
  · intro d hd ht
    exact six_coprime_large hp hz (Nat.pos_of_dvd_of_pos ht (mul_pos hp.pos hg)) hd
  · rw [six_mu2_prime hp, moebius_apply_prime hp]
    norm_num

theorem six_half_pair {p r g z : ℕ} (hp : p.Prime) (hr : r.Prime)
    (hz : z < p) (hz' : z < r) (hg : 0 < g) (h : g ≤ z) :
    sixTwiceWeight (p*r*g) z = 2 * moebius (p*r*g) := by
  apply six_weight_id (hz.trans_le (Nat.le_mul_of_pos_right p hr.pos)) hg h
  · intro d hd ht
    have hd' := Nat.pos_of_dvd_of_pos ht (mul_pos (mul_pos hp.pos hr.pos) hg)
    exact (six_coprime_large hp hz hd' hd).mul_right (six_coprime_large hr hz' hd' hd)
  · obtain ⟨hm,ht⟩ := six_mu_prime_pair hp hr
    rw [ht, hm]
    split <;> norm_num

theorem six_two_free_support {d i U z : ℕ} (h : d*i ≤ U) (hz : z < i) :
    d ≤ U/(z+1) := by
  exact (Nat.le_div_iff_mul_le (Nat.succ_pos z)).mpr ((Nat.mul_le_mul_left d hz).trans h)

end GoldbachCollab.MajorBridge
end
