import MarkedPeak

/-! Note 313. A common finite set of integer endpoints for all columns. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge


def endGrid (A J : ℕ) : Finset ℕ :=
  (Icc 0 (Nat.log 2 A+1)).biUnion fun i =>
    (Icc 0 J).image fun j => j * 2^i / J

def fixedMass (A : ℕ) (S : Finset ℕ) (k : ℕ) : ℝ :=
  ∑ m ∈ Icc 1 A, (m:ℝ) * ‖markPrefix A S m k‖^2

def sampleSquare (A : ℕ) (S : Finset ℕ) (m : ℕ) : ℝ :=
  ∑ p ∈ S, ‖rightSample A p m‖^2

theorem endGrid_card (A J : ℕ) :
    (endGrid A J).card ≤ (Nat.log 2 A+2)*(J+1) := by
  unfold endGrid
  refine card_biUnion_le.trans ?_
  calc
    _ ≤ ∑ _i ∈ Icc 0 (Nat.log 2 A+1), (J+1) := by
      refine sum_le_sum fun i _ => card_image_le.trans ?_
      simp
    _ = _ := by simp [Nat.add_assoc]

theorem endGrid_round {A J k : ℕ} (hJ : 0 < J) (hk : k ≤ A) :
    ∃ t ∈ endGrid A J, k ≤ t ∧ (t-k)*J ≤ 2*k := by
  by_cases h : k = 0
  · subst k
    refine ⟨0,mem_biUnion.mpr ⟨0,mem_Icc.mpr ⟨le_rfl,Nat.zero_le _⟩,
      mem_image.mpr ⟨0,mem_Icc.mpr ⟨le_rfl,Nat.zero_le _⟩,by simp⟩⟩,le_rfl,by simp⟩
  let i := Nat.log 2 k + 1
  let Q := 2 ^ i
  have hQ : k < Q := Nat.lt_pow_succ_log_self (by decide) k
  have hQt : Q ≤ 2*k := by
    dsimp only [Q,i]
    rw [pow_succ,mul_comm]
    exact Nat.mul_le_mul_left _ (Nat.pow_log_le_self 2 h)
  have hq : 0 < Q := lt_of_le_of_lt (Nat.zero_le _) hQ
  let j := k*J/Q + 1
  have hj : j ≤ J := by
    change k*J/Q < J
    rw [Nat.div_lt_iff_lt_mul hq, mul_comm J]
    exact Nat.mul_lt_mul_of_pos_right hQ hJ
  have hh : k*J < j*Q := by
    change k*J < (k*J/Q+1)*Q
    rw [← Nat.div_lt_iff_lt_mul hq]
    exact Nat.lt_succ_self _
  have hle := (Nat.le_div_iff_mul_le hJ).mpr hh.le
  refine ⟨j*Q/J,mem_biUnion.mpr ⟨i,mem_Icc.mpr ⟨Nat.zero_le _,
    Nat.succ_le_succ (Nat.log_mono_right hk)⟩,mem_image.mpr
      ⟨j,mem_Icc.mpr ⟨Nat.zero_le _,hj⟩,rfl⟩⟩,hle,?_⟩
  rw [Nat.sub_mul]
  have ht := Nat.div_mul_le_self (j*Q) J
  have hu : j*Q ≤ k*J + 2*k := by
    dsimp only [j]
    rw [add_mul,one_mul]
    exact Nat.add_le_add (Nat.div_mul_le_self _ _) hQt
  omega

theorem markPrefix_clip {A m : ℕ} (S : Finset ℕ) (k : ℕ) (hm : 0 < m) :
    markPrefix A S m k = markPrefix A S m (min k (A/m)) := by
  unfold markPrefix
  rw [sum_filter,sum_filter]
  refine sum_congr rfl fun p _ => ?_
  by_cases hp : p ≤ A/m
  · simp [le_min_iff,hp]
  · have hh : p*m ∉ Ioo (edge A) (A-edge A) :=
      fun h => hp ((Nat.le_div_iff_mul_le hm).mpr
        ((mem_Ioo.mp h).2.le.trans (Nat.sub_le ..)))
    simp [rightSample,hh]

theorem markPrefix_diff {k t : ℕ} (hkt : k ≤ t) (A : ℕ) (S : Finset ℕ) (m : ℕ) :
    markPrefix A S m t - markPrefix A S m k =
      ∑ p ∈ S with p ∈ Ioc k t, rightSample A p m := by
  unfold markPrefix
  rw [sum_filter,sum_filter,sum_filter,← sum_sub_distrib]
  refine sum_congr rfl fun p _ => ?_
  by_cases hp : p ≤ k
  · simp [hp,hp.trans hkt,not_lt.mpr hp]
  · simp [hp,lt_of_not_ge hp]

theorem markPrefix_diff_sq {k t : ℕ} (hkt : k ≤ t) (A : ℕ) (S : Finset ℕ) (m : ℕ) :
    ‖markPrefix A S m t - markPrefix A S m k‖^2 ≤
      ((t-k:ℕ):ℝ) * sampleSquare A S m := by
  let T := S.filter fun p => p ∈ Ioc k t
  have hc : T.card ≤ t-k := by
    have hs : T ⊆ Ioc k t := fun p hp => (mem_filter.mp hp).2
    exact (card_le_card hs).trans_eq (Nat.card_Ioc ..)
  rw [markPrefix_diff hkt]
  refine (pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le _ _) 2).trans ?_
  have ha := sum_mul_sq_le_sq_mul_sq T (fun _ => (1:ℝ)) (fun p => ‖rightSample A p m‖)
  simp only [one_mul,one_pow,sum_const,nsmul_eq_mul,mul_one] at ha
  exact ha.trans (mul_le_mul (Nat.cast_le.mpr hc)
    (sum_le_sum_of_subset_of_nonneg (filter_subset ..) (fun _ _ _ => sq_nonneg _))
    (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg _))

theorem sampleSquare_nonneg (A : ℕ) (S : Finset ℕ) (m : ℕ) :
    0 ≤ sampleSquare A S m := sum_nonneg fun _ _ => sq_nonneg _

theorem norm_sq_pair (a b : ℂ) : ‖a‖^2 ≤ 2*‖b‖^2 + 2*‖b-a‖^2 := by
  have h : ‖a‖ ≤ ‖b‖ + ‖b-a‖ := by simpa only [sub_sub_cancel] using norm_sub_le b (b-a)
  exact (pow_le_pow_left₀ (norm_nonneg _) h 2).trans
    (by nlinarith only [sq_nonneg (‖b‖-‖b-a‖)])

theorem peak_grid_point {A J m : ℕ} (hJ : 0 < J) (hm : 0 < m) (S : Finset ℕ) :
    (J:ℝ) * ((m:ℝ) * primePeak A S m ^ 2) ≤
      2 * J * (∑ t ∈ endGrid A J, (m:ℝ) * ‖markPrefix A S m t‖^2) +
      4 * A * sampleSquare A S m := by
  obtain ⟨k,hk,he⟩ := exists_mem_eq_sup' (s := Icc 0 A)
      ⟨0,mem_Icc.mpr ⟨le_rfl,Nat.zero_le _⟩⟩ (fun k => ‖markPrefix A S m k‖)
  rw [primePeak,he,markPrefix_clip _ _ hm]
  let l := min k (A/m)
  obtain ⟨t,ht,hlt,hg⟩ := endGrid_round hJ ((min_le_left k (A/m)).trans (mem_Icc.mp hk).2)
  have hl : l*m ≤ A := (Nat.le_div_iff_mul_le hm).mp (min_le_right ..)
  have hmg : ((t-l:ℕ):ℝ) * J * m ≤ 2*(A:ℝ) := by
    have hN := (Nat.mul_le_mul_right m hg).trans
      (show 2*l*m ≤ 2*A by rw [mul_assoc]; exact Nat.mul_le_mul_left _ hl)
    exact_mod_cast hN
  have hs : (m:ℝ) * ‖markPrefix A S m t‖^2 ≤
      ∑ j ∈ endGrid A J, (m:ℝ) * ‖markPrefix A S m j‖^2 :=
    single_le_sum (f := fun j => (m:ℝ) * ‖markPrefix A S m j‖^2)
      (fun _ _ => by positivity) ht
  have he' := (norm_sq_pair (markPrefix A S m l) (markPrefix A S m t)).trans
    (add_le_add le_rfl (mul_le_mul_of_nonneg_left (markPrefix_diff_sq hlt A S m) (by norm_num)))
  apply (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left he' (Nat.cast_nonneg m)) (Nat.cast_nonneg J)).trans
  linarith only [mul_le_mul_of_nonneg_left hs (Nat.cast_nonneg (α := ℝ) J),
    mul_le_mul_of_nonneg_right hmg (sampleSquare_nonneg A S m)]

theorem peak_grid {A J : ℕ} (hJ : 0 < J) (S : Finset ℕ) :
    (J:ℝ) * peakMass A S ≤
      2 * J * (∑ t ∈ endGrid A J, fixedMass A S t) +
      4 * A * ∑ m ∈ Icc 1 A, sampleSquare A S m := by
  unfold peakMass fixedMass
  rw [sum_comm (s := endGrid A J),mul_sum,mul_sum,mul_sum,← sum_add_distrib]
  exact sum_le_sum fun m hm => peak_grid_point hJ (mem_Icc.mp hm).1 S

end GoldbachCollab.MajorBridge
end
