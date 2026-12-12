import ZetaTwist

/-! A bounded multiplier which exactly removes the damping on the target window. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

def intervalCut (T y : ℝ) : Prop := T/2 ≤ y ∧ y ≤ T
def fall (T y : ℝ) := Real.exp ((1+1/T)*(y-T))
def boost (T y : ℝ) := (1-Real.exp (-(y/T)))⁻¹
def profile (T : ℝ) (k : ℕ) (y : ℝ) := fall T y * (boost T y)^k
def sharp (T : ℝ) (k : ℕ) (y : ℝ) := if intervalCut T y then profile T k y else 0

def OnWindow (T : ℝ) (f : ℝ → ℝ) (C : ℝ) : Prop :=
  (∀ y, intervalCut T y → |f y| ≤ C) ∧
  (∀ x y, intervalCut T x → intervalCut T y → |f x-f y| ≤ C * |x-y|)

theorem lipschitz_exp {a b : ℝ} (ha : a ≤ 0) (hb : b ≤ 0) :
    |Real.exp a - Real.exp b| ≤ |a-b| := by
  have h (x y : ℝ) (hx : x ≤ 0) : Real.exp x - Real.exp y ≤ |x-y| := by
    calc
      _ = Real.exp x * (1-Real.exp (y-x)) := by
        rw [mul_one_sub,←Real.exp_add,show x+(y-x)=y by ring]
      _ ≤ Real.exp x * |x-y| := mul_le_mul_of_nonneg_left
        (by linarith [Real.add_one_le_exp (y-x),le_abs_self (x-y)]) (Real.exp_pos x).le
      _ ≤ _ := mul_le_of_le_one_left (abs_nonneg _) (Real.exp_le_one_iff.mpr hx)
  rw [abs_le]
  exact ⟨by linarith [h b a hb,abs_sub_comm a b],h a b ha⟩

theorem fall_bound {T : ℝ} (hT : 1 ≤ T) : OnWindow T (fall T) 2 := by
  have h0 := zero_lt_one.trans_le hT
  have h1 : 1+1/T ≤ 2 := by linarith [div_le_one_of_le₀ hT h0.le]
  have h (y : ℝ) (hy : intervalCut T y) : (1+1/T)*(y-T) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (by positivity) (sub_nonpos.mpr hy.2)
  constructor
  · intro y hy
    rw [fall,abs_of_pos (Real.exp_pos _)]
    exact (Real.exp_le_one_iff.mpr (h _ hy)).trans (by norm_num)
  · intro x y hx hy
    apply (lipschitz_exp (h _ hx) (h _ hy)).trans
    rw [←mul_sub,sub_sub_sub_cancel_right,abs_mul,abs_of_pos (by positivity : 0 < 1+1/T)]
    exact mul_le_mul_of_nonneg_right h1 (abs_nonneg _)

theorem denom_bound {T y : ℝ} (hT : 1 ≤ T) (hy : intervalCut T y) :
    1/3 ≤ 1-Real.exp (-(y/T)) := by
  have h0 := zero_lt_one.trans_le hT
  have hx : 1/2 ≤ y/T := (le_div_iff₀ h0).mpr (by linarith [hy.1])
  have h1 : 3/2 ≤ Real.exp (y/T) := by linarith [Real.add_one_le_exp (y/T)]
  rw [Real.exp_neg,←one_div]
  linarith [one_div_le_one_div_of_le (by norm_num : (0:ℝ)<3/2) h1]

theorem boost_bound {T : ℝ} (hT : 1 ≤ T) : OnWindow T (boost T) 9 := by
  have h0 := zero_lt_one.trans_le hT
  have h (y : ℝ) (hy : intervalCut T y) : 0 < 1-Real.exp (-(y/T)) :=
    lt_of_lt_of_le (by norm_num : (0:ℝ)<1/3) (denom_bound hT hy)
  constructor
  · intro y hy
    rw [boost,abs_of_pos (inv_pos.mpr (h y hy)),←one_div]
    exact (one_div_le_one_div_of_le (by norm_num : (0:ℝ)<1/3) (denom_bound hT hy)).trans (by norm_num)
  · intro x y hx hy
    let a := 1-Real.exp (-(x/T))
    let b := 1-Real.exp (-(y/T))
    have ha : 0 < a := h x hx
    have hb : 0 < b := h y hy
    have hxy : |b-a| ≤ |x-y| := by
      unfold b a
      rw [sub_sub_sub_cancel_left]
      have hx0 : 0 ≤ x := by linarith [hx.1]
      have hy0 : 0 ≤ y := by linarith [hy.1]
      apply (lipschitz_exp (neg_nonpos.mpr (div_nonneg hx0 h0.le))
        (neg_nonpos.mpr (div_nonneg hy0 h0.le))).trans
      rw [neg_sub_neg,←sub_div,abs_div,abs_of_pos h0,abs_sub_comm]
      exact div_le_self (abs_nonneg _) hT
    have hprod : 1/3 * (1/3) ≤ a*b :=
      mul_le_mul (denom_bound hT hx) (denom_bound hT hy) (by norm_num) ha.le
    change |a⁻¹-b⁻¹| ≤ _
    rw [show a⁻¹-b⁻¹=(b-a)/(a*b) by field_simp,abs_div,abs_of_pos (mul_pos ha hb)]
    apply (div_le_div_of_nonneg_right hxy (mul_pos ha hb).le).trans
    apply (div_le_div_of_nonneg_left (abs_nonneg _) (by norm_num : (0:ℝ)<1/3*(1/3)) hprod).trans
    exact le_of_eq (by ring)

theorem window_product {T C D : ℝ} {f g : ℝ → ℝ} (hc : 0 ≤ C) (hd : 0 ≤ D)
    (hf : OnWindow T f C) (hg : OnWindow T g D) :
    OnWindow T (fun y => f y * g y) (2*C*D) := by
  constructor
  · intro y hy
    rw [abs_mul]
    exact (mul_le_mul (hf.1 _ hy) (hg.1 _ hy) (abs_nonneg _) hc).trans (by nlinarith)
  · intro x y hx hy
    rw [show f x*g x-f y*g y = (f x-f y)*g x + f y*(g x-g y) by ring]
    apply (abs_add_le ..).trans
    rw [abs_mul,abs_mul]
    apply (add_le_add (mul_le_mul (hf.2 _ _ hx hy) (hg.1 _ hx) (abs_nonneg _) (by positivity))
      (mul_le_mul (hf.1 _ hy) (hg.2 _ _ hx hy) (abs_nonneg _) hc)).trans
    exact le_of_eq (by ring)

theorem profile_bound (k : ℕ) : ∃ C : ℝ, 1 ≤ C ∧ ∀ T : ℝ, 1 ≤ T → OnWindow T (profile T k) C := by
  induction k with
  | zero => exact ⟨2,by norm_num,fun T hT => by rw [show profile T 0 = fall T by funext y; simp [profile]]; exact fall_bound hT⟩
  | succ k ih =>
    obtain ⟨C,hc,h⟩ := ih
    refine ⟨2*C*9,by linarith,fun T hT => ?_⟩
    have he : profile T (k+1) = fun y => profile T k y * boost T y := by
      funext y
      rw [profile,profile,pow_succ,mul_assoc]
    rw [he]
    exact window_product (zero_le_one.trans hc) (by norm_num) (h T hT) (boost_bound hT)

end GoldbachCollab.MajorBridge
end
