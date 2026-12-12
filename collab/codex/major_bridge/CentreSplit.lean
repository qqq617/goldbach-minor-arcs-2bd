import CentreDefs

/-! Factor the squarefree support relative to the fixed integer a * e. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

def gcds (n a e : ℕ) := (Icc 1 (U n)).filter (· ∣ a*e)

theorem mob_mul {g h : ℕ} (hc : g.Coprime h) : mob (g*h) = mob g * mob h := by
  unfold mob
  rw [ArithmeticFunction.isMultiplicative_moebius.map_mul_of_coprime hc]
  push_cast
  rfl

theorem split_d {n a e : ℕ} (f : ℕ → ℝ) :
    (∑ d ∈ Icc 1 (U n), mob d * f d) =
     ∑ g ∈ gcds n a e, ∑ h ∈ den n a e g, mob g * mob h * f (g*h) := by
  rw [sum_sigma']
  let S := (gcds n a e).sigma (den n a e)
  have info (z : (g : ℕ) × ℕ) (hz : z ∈ S) :
      z.1*z.2 ∈ Icc 1 (U n) ∧ (z.1*z.2).gcd (a*e)=z.1 ∧ z.1.Coprime z.2 := by
    obtain ⟨hg,hh⟩ := mem_sigma.mp hz
    obtain ⟨hg1,hg2⟩ := mem_filter.mp hg
    obtain ⟨hh1,hh2⟩ := mem_filter.mp hh
    have hg0 := (mem_Icc.mp hg1).1
    have hh0 := (mem_Icc.mp hh1).1
    refine ⟨mem_Icc.mpr ⟨Nat.mul_pos hg0 hh0,?_⟩,?_,(hh2.of_dvd_right hg2).symm⟩
    · rw [Nat.mul_comm]
      exact (Nat.le_div_iff_mul_le hg0).mp (mem_Icc.mp hh1).2
    · rw [hh2.gcd_mul_right_cancel, Nat.gcd_eq_left hg2]
  symm
  refine Finset.sum_bij_ne_zero (fun z _ _ => z.1*z.2) (fun z hz _ => (info z hz).1) ?_ ?_ ?_
  · rintro ⟨g,h⟩ hz _ ⟨k,l⟩ hk _ he
    have hg := (info _ hz).2.1
    have hkl := (info _ hk).2.1
    change g*h = k*l at he
    change (g*h).gcd (a*e) = g at hg
    change (k*l).gcd (a*e) = k at hkl
    have hkg : g=k := by rw [← hg,he,hkl]
    subst k
    have hg0 : 0 < g := (mem_Icc.mp (mem_filter.mp (mem_sigma.mp hz).1).1).1
    rw [Nat.eq_of_mul_eq_mul_left hg0 he]
  · intro d hd hd0
    have hm : ArithmeticFunction.moebius d ≠ 0 := by
      intro h; exact hd0 (by simp [mob,h])
    let g := Nat.gcd d (a*e)
    let h := d/g
    have hd1 := (mem_Icc.mp hd).1
    have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hd1
    have hg' : g ∣ d := Nat.gcd_dvd_left _ _
    have hgd : g ≤ d := Nat.le_of_dvd hd1 hg'
    have hg0 : g ∈ gcds n a e :=
      mem_filter.mpr ⟨mem_Icc.mpr ⟨hg,hgd.trans (mem_Icc.mp hd).2⟩,Nat.gcd_dvd_right ..⟩
    have hh0 : h ∈ den n a e g :=
      mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.div_pos hgd hg, Nat.div_le_div_right (mem_Icc.mp hd).2⟩,
        Nat.coprime_div_gcd_of_squarefree (ArithmeticFunction.moebius_ne_zero_iff_squarefree.mp hm)⟩
    have hz : (⟨g,h⟩ : (g : ℕ) × ℕ) ∈ S := mem_sigma.mpr ⟨hg0,hh0⟩
    have hgh : g*h = d := Nat.mul_div_cancel' hg'
    refine ⟨⟨g,h⟩,hz,?_,hgh⟩
    change mob g * mob h * f (g*h) ≠ 0
    rwa [← mob_mul (show g.Coprime h from (info _ hz).2.2),hgh]
  · intro z hz _
    rw [mob_mul (info z hz).2.2]

def projected (n a e x : ℕ) : ℝ :=
  ∑ g ∈ gcds n a e with g ∣ x, mob g * avg n a e g

theorem projection_expansion (n a e x : ℕ) :
    P n x - projected n a e x =
    ∑ g ∈ gcds n a e, ∑ h ∈ den n a e g, mob g * mob h *
      (if g ∣ x then (if h ∣ x then (1:ℝ) else 0) - 1/h else 0) := by
  have hp : P n x = ∑ d ∈ Icc 1 (U n), mob d * (if d ∣ x then (1:ℝ) else 0) := by
    simp only [P, Finset.sum_filter,mul_ite,mul_one,mul_zero]
  rw [hp,split_d (a:=a) (e:=e),projected,Finset.sum_filter, ← Finset.sum_sub_distrib]
  refine sum_congr rfl fun g hg => ?_
  have h1 : (if g ∣ x then mob g * avg n a e g else 0) =
      ∑ h ∈ den n a e g, if g ∣ x then mob g * (mob h / (h:ℝ)) else 0 := by
    by_cases hx : g ∣ x <;> simp [hx,avg,mul_sum]
  rw [h1,← sum_sub_distrib]
  refine sum_congr rfl fun h hh => ?_
  have hcop := ((mem_filter.mp hh).2.of_dvd_right (mem_filter.mp hg).2).symm
  have hdvd : g*h ∣ x ↔ g ∣ x ∧ h ∣ x :=
    ⟨fun he => ⟨(dvd_mul_right g h).trans he,(dvd_mul_left h g).trans he⟩,
      fun he => hcop.mul_dvd_of_dvd_of_dvd he.1 he.2⟩
  by_cases hx : g ∣ x <;> by_cases hy : h ∣ x <;> simp [hdvd,hx,hy] <;> ring

#print axioms projection_expansion

end GoldbachCollab.MajorBridge
end
