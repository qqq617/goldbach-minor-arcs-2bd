import CentreDefs

/-! One complete average on a finite progression with a linear weight. -/
open Finset
open scoped Classical
noncomputable section
namespace GoldbachCollab.MajorBridge

def Stable (S : Finset ℕ) (n e : ℕ) : Prop :=
  (∀ v ∈ S, 1 ≤ v ∧ v ≤ n) ∧
  ∀ v ∈ S, ∀ w ∈ S, ∀ j : ℕ, v + j * e ≤ w → v + j * e ∈ S

def test (h a n v : ℕ) : ℝ := if a*v ≡ n [MOD h] then 1 else 0

theorem stable_shift {S : Finset ℕ} {n e : ℕ} (hs : Stable S n e)
    (f : ℕ → ℝ) (hf : ∀ v, 0 ≤ f v ∧ f v ≤ 1) (j : ℕ) :
    (∑ v ∈ S, (v:ℝ)*f (v+j*e)) ≤ (∑ v ∈ S, (v:ℝ)*f v) + n * ((j:ℝ)*e) := by
  by_cases h : S.Nonempty
  · let m := S.max' h
    let P := fun v => v+j*e ≤ m
    have hsub : (S.filter (fun v => ¬ P v)) ⊆ Ioc (m-j*e) m := by
      intro v hv
      obtain ⟨hv,hh⟩ := mem_filter.mp hv
      have hv0 := (hs.1 v hv).1
      have hvm : v ≤ m := le_max' S v hv
      unfold P at hh
      exact mem_Ioc.mpr ⟨by omega,hvm⟩
    conv_lhs => rw [← sum_filter_add_sum_filter_not S P]
    apply add_le_add
    · refine Finset.sum_le_sum_of_injOn (fun v => v+j*e) ?_ ?_ ?_ ?_
      · intro a _ b _ hab
        exact Nat.add_right_cancel hab
      · intro v hv
        obtain ⟨u,hu,rfl⟩ := mem_image.mp hv
        exact hs.2 u (mem_filter.mp hu).1 m (max'_mem S h) j (mem_filter.mp hu).2
      · intro v _
        exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Nat.le_add_right ..)) (hf _).1
      · intro v _ _
        exact mul_nonneg (by positivity) (hf _).1
    · have hc : (S.filter (fun v => ¬ P v)).card ≤ j*e :=
        (card_le_card hsub).trans (by rw [Nat.card_Ioc]; omega)
      apply (sum_le_card_nsmul _ _ (n : ℝ) (fun v hv => ?_)).trans
      · rw [nsmul_eq_mul,mul_comm (n:ℝ), ← Nat.cast_mul j e]
        exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hc) (Nat.cast_nonneg n : (0:ℝ) ≤ n)
      · apply (mul_le_of_le_one_right (by positivity) (hf _).2).trans
        exact Nat.cast_le.mpr (hs.1 v (mem_filter.mp hv).1).2
  · rw [not_nonempty_iff_eq_empty.mp h, sum_empty,sum_empty]
    positivity

theorem test_range {a e h : ℕ} (hp : 0 < h) (hc : h.Coprime (a*e)) (n v : ℕ) :
    ∑ j ∈ range h, test h a n (v+j*e) = 1 := by
  let f (j : ℕ) := (a*(v+j*e)) % h
  have he : (∑ j ∈ range h, test h a n (v+j*e)) =
      ∑ r ∈ range h, if r = n%h then (1:ℝ) else 0 := by
    have hal : Set.InjOn f (↑(range h) : Set ℕ) := by
      intro j hj k hk he
      change a*(v+j*e) ≡ a*(v+k*e) [MOD h] at he
      rw [show a*(v+j*e) = a*v + a*e*j by ring, show a*(v+k*e) = a*v + a*e*k by ring] at he
      exact (Nat.ModEq.cancel_left_of_coprime hc (Nat.ModEq.add_left_cancel' _ he)).eq_of_lt_of_lt
        (mem_range.mp hj) (mem_range.mp hk)
    have him : (range h).image f = range h := by
      exact eq_of_subset_of_card_le (fun r hr => by
        obtain ⟨k,_,rfl⟩ := mem_image.mp hr
        exact mem_range.mpr (Nat.mod_lt _ hp))
        (ge_of_eq (card_image_of_injOn hal))
    conv_rhs => rw [← him, sum_image hal]
    rfl
  rw [he]
  simp [Nat.mod_lt n hp]

theorem test_average {S : Finset ℕ} {n e h a : ℕ} (hs : Stable S n e)
    (hp : 0 < h) (hc : h.Coprime (a*e)) :
    |(∑ v ∈ S, (v:ℝ) * test h a n v) - (∑ v ∈ S, (v:ℝ)) / h| ≤
      (n:ℝ) * (h * (e:ℝ)) := by
  let T := fun j : ℕ => ∑ v ∈ S, (v:ℝ)*test h a n (v+j*e)
  let A := ∑ v ∈ S, (v:ℝ)*test h a n v
  let c := (n:ℝ) * (h * (e:ℝ))
  have bound (w : ℕ) : 0 ≤ test h a n w ∧ test h a n w ≤ 1 := by
    unfold test
    split <;> simp
  have ht (j : ℕ) (hj : j ∈ range h) : A-c ≤ T j ∧ T j ≤ A+c := by
    have hj' := (mem_range.mp hj).le
    constructor
    · have hx := stable_shift hs (fun w => test h a n (w+j*e)) (fun w => bound _) (h-j)
      have hr (v : ℕ) : test h a n (v+(h-j)*e+j*e) = test h a n v := by
        unfold test
        rw [Nat.add_assoc, ← Nat.add_mul, Nat.sub_add_cancel hj', Nat.mul_add,
          show a*(h*e) = h*(a*e) by ring]
        simp
      simp_rw [hr] at hx
      rw [sub_le_iff_le_add]
      exact hx.trans (add_le_add le_rfl (by unfold c; gcongr; omega))
    · exact (stable_shift hs (test h a n) bound j).trans
        (add_le_add le_rfl (by unfold c; gcongr))
  have hs' : ∑ j ∈ range h, T j = ∑ v ∈ S, (v:ℝ) := by
    unfold T
    rw [sum_comm]
    refine sum_congr rfl fun v _ => ?_
    rw [← mul_sum, test_range hp hc,mul_one]
  have hlow := sum_le_sum (s:=range h) (fun j hj => (ht j hj).1)
  have hhigh := sum_le_sum (s:=range h) (fun j hj => (ht j hj).2)
  rw [hs',sum_const,card_range,nsmul_eq_mul] at hlow hhigh
  have hp' : (0:ℝ) < h := by exact_mod_cast hp
  change |A - _| ≤ c
  apply abs_sub_le_iff.mpr
  constructor
  · rw [sub_le_comm,le_div_iff₀ hp']
    linarith only [hlow]
  · rw [sub_le_iff_le_add,div_le_iff₀ hp']
    linarith only [hhigh]

#print axioms test_average
end GoldbachCollab.MajorBridge
end
