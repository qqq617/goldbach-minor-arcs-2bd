import MuConvolution

/-! A finite hyperbola identity for the ordinary, unrestricted Mertens function. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

def floorMu (x : ℕ) := ∑ j ∈ Icc 1 x, mob j * ((x^2/j:ℕ):ℝ)

theorem pair_sum (T : ℕ) (f : ℕ → ℕ → ℝ) :
    (∑ m ∈ Icc 1 T, ∑ d ∈ m.divisors, f d (m/d)) =
      ∑ d ∈ Icc 1 T, ∑ k ∈ Icc 1 (T/d), f d k := by
  rw [sum_sigma',sum_sigma']
  symm
  refine sum_bij (fun p _ => (⟨p.1*p.2,p.1⟩ : (m : ℕ) × ℕ)) ?_ ?_ ?_ ?_
  · rintro ⟨d,k⟩ hp
    obtain ⟨hd,hk⟩ := mem_sigma.mp hp
    have hd0 := (mem_Icc.mp hd).1
    have hp0 := Nat.mul_pos hd0 (mem_Icc.mp hk).1
    exact mem_sigma.mpr ⟨mem_Icc.mpr ⟨hp0, by
      rw [Nat.mul_comm]
      exact (Nat.le_div_iff_mul_le hd0).mp (mem_Icc.mp hk).2⟩,
      Nat.mem_divisors.mpr ⟨dvd_mul_right ..,hp0.ne'⟩⟩
  · rintro ⟨d,k⟩ hp ⟨g,l⟩ _ he
    have hh : d=g := congrArg (fun p : (m : ℕ) × ℕ => p.2) he
    subst g
    have hd0 := (mem_Icc.mp (mem_sigma.mp hp).1).1
    have hk : k=l := Nat.eq_of_mul_eq_mul_left hd0 (congrArg Sigma.fst he)
    subst l
    rfl
  · rintro ⟨m,d⟩ hp
    obtain ⟨hm,hd⟩ := mem_sigma.mp hp
    obtain ⟨hm0,hmt⟩ := mem_Icc.mp hm
    have hp0 := Nat.pos_of_mem_divisors hd
    have hdv := Nat.dvd_of_mem_divisors hd
    have hle := Nat.le_of_dvd hm0 hdv
    exact ⟨⟨d,m/d⟩,mem_sigma.mpr ⟨mem_Icc.mpr ⟨hp0,hle.trans hmt⟩,
      mem_Icc.mpr ⟨Nat.div_pos hle hp0,Nat.div_le_div_right hmt⟩⟩, by
        dsimp; rw [Nat.mul_div_cancel' hdv]⟩
  · rintro ⟨d,k⟩ hp
    have hd0 := (mem_Icc.mp (mem_sigma.mp hp).1).1
    dsimp
    rw [Nat.mul_div_cancel_left _ hd0]

theorem short_pair (x : ℕ) (f : ℕ → ℕ → ℝ) :
    (∑ m ∈ Icc 1 (x^2), ∑ d ∈ m.divisors, if d ≤ x then f d (m/d) else 0) =
      ∑ d ∈ Icc 1 x, ∑ k ∈ Icc 1 (x^2/d), f d k := by
  rw [pair_sum _ (fun d k => if d ≤ x then f d k else 0)]
  have hs : ((Icc 1 (x^2)).filter (· ≤ x)) = Icc 1 x := by
    have hl : x ≤ x^2 := Nat.le_self_pow (by decide) _
    ext d
    simp only [mem_filter,mem_Icc]
    omega
  simp only [← ite_sum_zero,←sum_filter,hs]

theorem quotient_ge {x d : ℕ} (hd : d ∈ Icc 1 x) : x ≤ x^2/d := by
  rw [Nat.le_div_iff_mul_le (mem_Icc.mp hd).1,sq]
  exact Nat.mul_le_mul_left _ (mem_Icc.mp hd).2

theorem hyperbola {x : ℕ} (hx : 1 ≤ x) :
    floorMu x + (∑ k ∈ Icc 1 x, mertens (x^2/k)) = 1 + (x:ℝ) * mertens x := by
  let S := Icc 1 (x^2)
  have h1 : floorMu x = ∑ m ∈ S, ∑ d ∈ m.divisors, if d ≤ x then mob d else 0 := by
    rw [short_pair x (fun d _ => mob d)]
    unfold floorMu
    simp only [sum_const,nsmul_eq_mul,Nat.card_Icc,Nat.add_sub_cancel,mul_comm]
  have h2 : (∑ k ∈ Icc 1 x, mertens (x^2/k)) =
      ∑ m ∈ S, ∑ d ∈ m.divisors, if m/d ≤ x then mob d else 0 := by
    rw [show (∑ k ∈ Icc 1 x, mertens (x^2/k)) =
        ∑ m ∈ S, ∑ d ∈ m.divisors, if d ≤ x then mob (m/d) else 0 from
      (short_pair x (fun _ k => mob k)).symm]
    refine sum_congr rfl fun m _ => ?_
    rw [← Nat.sum_div_divisors m (fun d => if d ≤ x then mob (m/d) else 0)]
    refine sum_congr rfl fun d hd => ?_
    rw [Nat.div_div_self (Nat.dvd_of_mem_divisors hd) (Nat.ne_zero_of_mem_divisors hd)]
  have h3 : (1:ℝ) = ∑ m ∈ S, ∑ d ∈ m.divisors, mob d := by
    simp only [mob_sum_unit]
    have hp : 1 ∈ S := mem_Icc.mpr ⟨le_rfl,one_le_pow₀ hx⟩
    simp [hp]
  have h4 : (x:ℝ) * mertens x =
      ∑ m ∈ S, ∑ d ∈ m.divisors, if d ≤ x then (if m/d ≤ x then mob d else 0) else 0 := by
    rw [short_pair x (fun d k => if k ≤ x then mob d else 0)]
    unfold mertens
    rw [mul_sum]
    refine sum_congr rfl fun d hd => ?_
    have hs : ((Icc 1 (x^2/d)).filter (· ≤ x)) = Icc 1 x := by
      have hl := quotient_ge hd
      ext j
      simp only [mem_filter,mem_Icc]
      omega
    rw [←sum_filter,hs,sum_const,nsmul_eq_mul,Nat.card_Icc,Nat.add_sub_cancel]
  rw [h1,h2,h3,h4,←sum_add_distrib,←sum_add_distrib]
  refine sum_congr rfl fun m hm => ?_
  rw [←sum_add_distrib,←sum_add_distrib]
  refine sum_congr rfl fun d hd => ?_
  by_cases h : d ≤ x
  · simp [h]
  have he : m/d ≤ x := by
    by_contra! hq
    have hgt := Nat.mul_lt_mul_of_lt_of_lt (lt_of_not_ge h) hq
    rw [Nat.mul_div_cancel' (Nat.dvd_of_mem_divisors hd),←sq] at hgt
    exact hgt.not_ge (mem_Icc.mp hm).2
  simp [h,he]

#print axioms hyperbola

end GoldbachCollab.MajorBridge
end
