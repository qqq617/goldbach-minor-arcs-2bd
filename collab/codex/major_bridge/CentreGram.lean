import CentreShift
import CentreSplit

/-! A finite Gram matrix estimate. All interval truncations stay inside the sum. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

def fibre (n a b e g : ℕ) := (band n a b).filter (fun v => e ∣ n-b*v ∧ g ∣ n-a*v)

theorem win_between {n a v j w : ℕ} (hv : win n a v) (hw : win n a w)
    (hl : v ≤ j) (hr : j ≤ w) : win n a j :=
  ⟨hv.1.trans_le hl,mem_Ioo.mpr ⟨(mem_Ioo.mp hv.2).1.trans_le (Nat.mul_le_mul_left a hl),
    (Nat.mul_le_mul_left a hr).trans_lt (mem_Ioo.mp hw.2).2⟩⟩

theorem fibre_stable {n a b e g : ℕ} (hg : g ∣ a*e) :
    Stable (fibre n a b e g) n e := by
  constructor
  · exact fun _ hv => mem_Icc.mp (mem_filter.mp (mem_filter.mp hv).1).1
  intro v hv w hw j hj
  obtain ⟨hv,hve,hvg⟩ := mem_filter.mp hv
  obtain ⟨hv0,hva,hvb⟩ := mem_filter.mp hv
  obtain ⟨hw0,hwa,hwb⟩ := mem_filter.mp (mem_filter.mp hw).1
  have hl := Nat.le_add_right v (j*e)
  have ha := win_between hva hwa hl hj
  have hb := win_between hvb hwb hl hj
  refine mem_filter.mpr ⟨mem_filter.mpr ⟨mem_Icc.mpr
    ⟨(mem_Icc.mp hv0).1.trans hl,hj.trans (mem_Icc.mp hw0).2⟩,ha,hb⟩,?_,?_⟩
  · rw [← Nat.modEq_iff_dvd' (win_le hb), Nat.mul_add, ← Nat.mul_assoc, Nat.add_mul_modulus_modEq_iff]
    exact (Nat.modEq_iff_dvd' (win_le hvb)).mpr hve
  · rw [← Nat.modEq_iff_dvd' (win_le ha), Nat.mul_add, show a*(j*e)=a*e*j by ring]
    have h0 : a*e*j ≡ 0 [MOD g] := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left hg j)
    have step := (Nat.ModEq.refl (a*v)).add h0
    rw [Nat.add_zero] at step
    exact step.trans ((Nat.modEq_iff_dvd' (win_le hva)).mpr hvg)

def model (n a b v : ℕ) : ℝ :=
  ∑ e ∈ Icc 1 (U n) with e ∣ n-b*v, mob e * projected n a e (n-a*v)

def gram (n a b : ℕ) : ℝ :=
  ∑ v ∈ band n a b, (v:ℝ) * (P n (n-a*v) * P n (n-b*v) - model n a b v)

def term (n a b e g h v : ℕ) : ℝ :=
  if e ∣ n-b*v ∧ g ∣ n-a*v then
    (mob e * mob g * mob h) * ((v:ℝ) * (test h a n v - 1/h)) else 0

theorem term_est {n a b e g h : ℕ} (hg : g ∈ gcds n a e)
    (he : e ∈ Icc 1 (U n)) (hh : h ∈ den n a e g) :
    |∑ v ∈ band n a b, term n a b e g h v| ≤ n * (U n : ℝ)^2 := by
  have hc := (mem_filter.mp hh).2
  have hp := (mem_Icc.mp (mem_filter.mp hh).1).1
  have hu := (mem_Icc.mp (mem_filter.mp hh).1).2.trans (Nat.div_le_self ..)
  have hr := test_average (fibre_stable (n:=n) (b:=b) (mem_filter.mp hg).2) hp hc
  have hx : |mob e * mob g * mob h| ≤ 1 := by
    rw [abs_mul,abs_mul]
    exact (mul_le_of_le_one_left (abs_nonneg _) ((mul_le_of_le_one_left
      (abs_nonneg _) (mob_le e)).trans (mob_le g))).trans (mob_le h)
  have ht : (∑ v ∈ band n a b, term n a b e g h v) = mob e * mob g * mob h *
      ((∑ v ∈ fibre n a b e g, (v:ℝ)*test h a n v) -
        (∑ v ∈ fibre n a b e g, (v:ℝ)) / h) := by
    rw [Finset.sum_div,← sum_sub_distrib,mul_sum,fibre,Finset.sum_filter]
    refine sum_congr rfl fun v _ => ?_
    unfold term
    split <;> ring
  rw [ht, abs_mul]
  apply (mul_le_of_le_one_left (abs_nonneg _) hx).trans
  apply hr.trans
  rw [sq]
  gcongr
  exact (mem_Icc.mp he).2

theorem gram_expansion (n a b : ℕ) :
    gram n a b = ∑ e ∈ Icc 1 (U n), ∑ g ∈ gcds n a e, ∑ h ∈ den n a e g,
      ∑ v ∈ band n a b, term n a b e g h v := by
  let J := band n a b
  have hv (v : ℕ) (h : v ∈ J) :
      (v:ℝ) * (P n (n-a*v) * P n (n-b*v) - model n a b v) =
      ∑ e ∈ Icc 1 (U n), ∑ g ∈ gcds n a e, ∑ h ∈ den n a e g, term n a b e g h v := by
    have hva := (mem_filter.mp h).2.1
    have hp : P n (n-b*v) = ∑ e ∈ Icc 1 (U n) with e ∣ n-b*v, mob e := rfl
    rw [hp,model,Finset.mul_sum,← sum_sub_distrib,Finset.mul_sum,Finset.sum_filter]
    refine sum_congr rfl fun e _ => ?_
    by_cases he : e ∣ n-b*v
    · rw [ite_eq_left he, mul_comm (P ..), ← mul_sub, projection_expansion]
      simp only [mul_sum]
      refine sum_congr rfl fun g _ => sum_congr rfl fun k _ => ?_
      have hd : k ∣ n-a*v ↔ a*v ≡ n [MOD k] := (Nat.modEq_iff_dvd' (win_le hva)).symm
      simp only [term,he,true_and,test,hd]
      split <;> ring
    · simp [term,he]
  unfold gram
  rw [sum_congr rfl hv,sum_comm]
  refine sum_congr rfl fun e _ => ?_
  rw [sum_comm]
  exact sum_congr rfl fun g _ => sum_comm

theorem sum_U_bound {s : Finset ℕ} {n : ℕ} (hs : s ⊆ Icc 1 (U n))
    {f : ℕ → ℝ} {M : ℝ} (hM : 0 ≤ M) (hf : ∀ i ∈ s, |f i| ≤ M) :
    |∑ i ∈ s, f i| ≤ (U n:ℝ)*M := by
  apply (abs_sum_le_sum_abs ..).trans
  apply (sum_le_sum hf).trans
  rw [sum_const,nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr ((card_le_card hs).trans (by simp))) hM

theorem gram_error (n a b : ℕ) : |gram n a b| ≤ n * (U n:ℝ)^5 := by
  rw [gram_expansion, show (n:ℝ)*(U n:ℝ)^5 =
    U n*((U n:ℝ)*(U n*((n:ℝ)*(U n:ℝ)^2))) by ring]
  refine sum_U_bound (Subset.refl _) (by positivity) fun e he => ?_
  refine sum_U_bound (filter_subset _ _) (by positivity) fun g hg => ?_
  exact sum_U_bound (fun _ hh => mem_Icc.mpr
    ⟨(mem_Icc.mp (mem_filter.mp hh).1).1,
      (mem_Icc.mp (mem_filter.mp hh).1).2.trans (Nat.div_le_self ..)⟩)
    (by positivity) fun _ hh => term_est hg he hh

#print axioms gram_error

end GoldbachCollab.MajorBridge
end
