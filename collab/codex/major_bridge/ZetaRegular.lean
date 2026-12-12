import ZetaDiff

/-! Inversion of finite differences and a quantitative bound for a small remainder. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

theorem regular_constant (k : ℕ) (c : ℂ) : Regular J k (fun _ _ _ => c) := by
  have h (x : ℂ) : Slow J (fun _ _ _ => x) := by
    intro i
    refine ⟨1,?_⟩
    filter_upwards [large_R J ‖x‖] with T hT _ _
    simpa using hT
  induction k generalizing c with
  | zero => exact (regular_zero_iff J).mpr (h _)
  | succ k ih =>
    refine (regular_succ J).mpr ⟨h _,regular_congr J (ih 0) ?_⟩
    intro T _ t i
    simp [horiz]

theorem regular_sub {k : ℕ} {f g : Samples} (hf : Regular J k f) (hg : Regular J k g) :
    Regular J k (f-g) := by
  refine regular_congr J (regular_add J hf (regular_mul J (regular_constant J k (-1)) hg)) ?_
  intro T _ t i
  simp [sub_eq_add_neg]

theorem regular_inverse {k : ℕ} {f : Samples} (hf : Slow J (f⁻¹))
    (hz : ∀ T : ℝ, 1 ≤ T → ∀ t i, f T t i ≠ 0)
    (hd : ∀ j < k, Regular J j (horiz f)) : Regular J k (f⁻¹) := by
  induction k with
  | zero => exact (regular_zero_iff J).mpr hf
  | succ k ih =>
    have hp := ih (fun j hj => hd j (Nat.lt_succ_of_lt hj))
    refine (regular_succ J).mpr ⟨hf,?_⟩
    refine regular_congr J (regular_mul J (regular_mul J (regular_mul J (regular_constant J k (-1)) hp)
      (regular_shift J hp)) (hd k (Nat.lt_succ_self k))) ?_
    intro T ht t i
    have hi := hz T ht t i
    have hi' := hz T ht t (i+1)
    simp only [horiz,Pi.inv_apply,Pi.mul_apply,nextSample]
    field_simp
    ring

def Tiny (k : ℕ) (f : Samples) : Prop :=
  ∀ i : ℕ, ∀ᶠ T : ℝ in atTop, ∀ t : ℝ, |t| ≤ T^(freqDegree J) → ‖f T t i‖ * T^(2*k) ≤ 1

theorem tiny_step {k : ℕ} {f : Samples} (h : Tiny J (k+1) f) : Tiny J k (horiz f) := by
  intro i
  filter_upwards [h i,h (i+1),eventually_ge_atTop (2:ℝ)] with T h1 h2 ht t ht'
  have h0 : 0 < T := by linarith
  rw [horiz,norm_mul,Complex.norm_of_nonneg h0.le]
  apply le_of_mul_le_mul_right _ h0
  calc
    _ = ‖f T t i - f T t (i+1)‖ * T^(2*(k+1)) := by rw [mul_add,pow_add]; ring
    _ ≤ _ := by
      apply (mul_le_mul_of_nonneg_right (norm_sub_le ..) (by positivity)).trans
      rw [add_mul,one_mul]
      exact (add_le_add (h1 t ht') (h2 t ht')).trans (by linarith)

theorem tiny_regular {k : ℕ} {f : Samples} (h : Tiny J k f) : Regular J k f := by
  have hf : Slow J f := by
    refine slow_le_one J fun i => ?_
    filter_upwards [h i,eventually_ge_atTop (1:ℝ)] with T h1 ht t ht'
    exact (le_mul_of_one_le_right (norm_nonneg _) (one_le_pow₀ ht)).trans (h1 t ht')
  induction k generalizing f with
  | zero => exact (regular_zero_iff J).mpr hf
  | succ k ih =>
    have he := tiny_step J h
    refine (regular_succ J).mpr ⟨hf,ih he (slow_le_one J fun i => ?_)⟩
    filter_upwards [he i,eventually_ge_atTop (1:ℝ)] with T h1 ht t ht'
    exact (le_mul_of_one_le_right (norm_nonneg _) (one_le_pow₀ ht)).trans (h1 t ht')

end GoldbachCollab.MajorBridge
end
