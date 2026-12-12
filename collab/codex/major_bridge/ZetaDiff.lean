import ZetaScale

/-! A finite-difference calculus, uniform on the relevant imaginary interval.
T is the exterior scale, t the frequency, i the horizontal lattice index. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

variable (J : ℕ)

abbrev Samples := ℝ → ℝ → ℕ → ℂ
def nextSample (f : Samples) : Samples := fun T t i => f T t (i+1)
def horiz (f : Samples) : Samples := fun T t i => (T:ℂ) * (f T t i - f T t (i+1))
def diffN : ℕ → Samples → Samples
  | 0, f => f
  | k+1, f => diffN k (horiz f)

def Slow (f : Samples) : Prop :=
  ∀ i : ℕ, ∃ a : ℕ, ∀ᶠ T : ℝ in atTop, ∀ t : ℝ, |t| ≤ T^(freqDegree J) → ‖f T t i‖ ≤ sizeR J T^a
def Regular (k : ℕ) (f : Samples) : Prop := ∀ j ≤ k, Slow J (diffN j f)

theorem diffN_next (k : ℕ) (f : Samples) : diffN (k+1) f = horiz (diffN k f) := by
  induction k generalizing f with
  | zero => rfl
  | succ k ih => exact ih (horiz f)

theorem slow_le_one {f : Samples}
    (h : ∀ i : ℕ, ∀ᶠ T : ℝ in atTop, ∀ t : ℝ, |t| ≤ T^(freqDegree J) → ‖f T t i‖ ≤ 1) : Slow J f := by
  intro i
  refine ⟨0,?_⟩
  simpa only [pow_zero] using h i

theorem slow_add {f g : Samples} (hf : Slow J f) (hg : Slow J g) : Slow J (f+g) := by
  intro i
  obtain ⟨a,ha⟩ := hf i
  obtain ⟨b,hb⟩ := hg i
  refine ⟨max a b + 1,?_⟩
  filter_upwards [ha,hb,large_R J 2] with T h1 h2 hr t ht
  have hr1 : 1 ≤ sizeR J T := by linarith
  apply (norm_add_le ..).trans
  apply (add_le_add ((h1 t ht).trans (pow_le_pow_right₀ hr1 (le_max_left a b)))
    ((h2 t ht).trans (pow_le_pow_right₀ hr1 (le_max_right a b)))).trans
  rw [pow_succ',←two_mul]
  exact mul_le_mul_of_nonneg_right hr (by positivity)

theorem slow_mul {f g : Samples} (hf : Slow J f) (hg : Slow J g) : Slow J (f*g) := by
  intro i
  obtain ⟨a,ha⟩ := hf i
  obtain ⟨b,hb⟩ := hg i
  refine ⟨a+b,?_⟩
  filter_upwards [ha,hb,large_R J 1] with T h1 h2 hr t ht
  simp only [Pi.mul_apply,norm_mul,pow_add]
  exact mul_le_mul (h1 t ht) (h2 t ht) (norm_nonneg _) (by positivity)

theorem regular_zero_iff {f : Samples} : Regular J 0 f ↔ Slow J f := by
  exact ⟨fun h => h 0 le_rfl,fun h j hj => by obtain rfl := Nat.eq_zero_of_le_zero hj; exact h⟩

theorem regular_succ {f : Samples} {k : ℕ} :
    Regular J (k+1) f ↔ Slow J f ∧ Regular J k (horiz f) := by
  refine ⟨fun h => ⟨h 0 (Nat.zero_le _),fun j hj => h (j+1) (Nat.succ_le_succ hj)⟩,?_⟩
  rintro ⟨h0,h1⟩ (_|j) hj
  · exact h0
  · exact h1 j (Nat.le_of_succ_le_succ hj)

theorem regular_down {f : Samples} {k j : ℕ} (h : Regular J k f) (hj : j ≤ k) : Regular J j f :=
  fun i hi => h i (hi.trans hj)

theorem regular_congr {k : ℕ} {f g : Samples} (hf : Regular J k f)
    (he : ∀ T : ℝ, 1 ≤ T → ∀ t i, f T t i = g T t i) : Regular J k g := by
  intro j hj i
  have hd : ∀ T : ℝ, 1 ≤ T → ∀ t i, diffN j f T t i = diffN j g T t i := by
    clear hj
    induction j with
    | zero => exact he
    | succ j ih =>
      intro T hT t i
      rw [diffN_next,diffN_next,horiz,horiz,ih T hT,ih T hT]
  obtain ⟨a,ha⟩ := hf j hj i
  refine ⟨a,?_⟩
  filter_upwards [ha,eventually_ge_atTop (1:ℝ)] with T h hT t ht
  rw [← hd T hT]
  exact h t ht

theorem regular_add {k : ℕ} {f g : Samples} (hf : Regular J k f) (hg : Regular J k g) :
    Regular J k (f+g) := by
  induction k generalizing f g with
  | zero => exact (regular_zero_iff J).mpr (slow_add J ((regular_zero_iff J).mp hf) ((regular_zero_iff J).mp hg))
  | succ k ih =>
    rw [regular_succ J] at hf hg ⊢
    refine ⟨slow_add J hf.1 hg.1,?_⟩
    have he : horiz (f+g) = horiz f + horiz g := by
      funext T t i
      simp only [horiz,Pi.add_apply]; ring
    rw [he]
    exact ih hf.2 hg.2

theorem regular_shift {k : ℕ} {f : Samples} (hf : Regular J k f) :
    Regular J k (nextSample f) := by
  induction k generalizing f with
  | zero => exact (regular_zero_iff J).mpr fun i => ((regular_zero_iff J).mp hf) (i+1)
  | succ k ih =>
    rw [regular_succ J] at hf ⊢
    exact ⟨fun i => hf.1 (i+1),ih hf.2⟩

theorem regular_mul {k : ℕ} {f g : Samples} (hf : Regular J k f) (hg : Regular J k g) :
    Regular J k (f*g) := by
  induction k generalizing f g with
  | zero => exact (regular_zero_iff J).mpr (slow_mul J ((regular_zero_iff J).mp hf) ((regular_zero_iff J).mp hg))
  | succ k ih =>
    have h1 := (regular_succ J).mp hf
    have h2 := (regular_succ J).mp hg
    refine (regular_succ J).mpr ⟨slow_mul J h1.1 h2.1,?_⟩
    have he : horiz (f*g) = horiz f * nextSample g + f * horiz g := by
      funext T t i
      simp only [horiz,nextSample,Pi.mul_apply,Pi.add_apply]; ring
    rw [he]
    exact regular_add J (ih h1.2 (regular_shift J (regular_down J hg (Nat.le_succ _))))
      (ih (regular_down J hf (Nat.le_succ _)) h2.2)

end GoldbachCollab.MajorBridge
end
