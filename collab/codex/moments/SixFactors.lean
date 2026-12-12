import Mathlib.NumberTheory.ArithmeticFunction.VonMangoldt
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

noncomputable section
open scoped ArithmeticFunction
open ArithmeticFunction
open scoped Classical
namespace GoldbachCollab.Moments.Six

/-- Prime divisors of n must exceed the real cutoff after flooring. -/
def Rough (R n : ℕ) := ∀ p : ℕ, p.Prime → p ∣ n → R < p

theorem rough_one (R : ℕ) : Rough R 1 := by
  intro p hp h
  exact (hp.not_dvd_one h).elim

theorem rough_mul (R m n : ℕ) : Rough R (m*n) ↔ Rough R m ∧ Rough R n := by
  constructor
  · intro h
    exact ⟨fun p hp hd => h p hp (dvd_mul_of_dvd_left hd n),
      fun p hp hd => h p hp (dvd_mul_of_dvd_right hd m)⟩
  · rintro ⟨hm,hn⟩ p hp hd
    exact (hp.dvd_mul.mp hd).elim (hm p hp) (hn p hp)

theorem rough_minFac {n : ℕ} (R : ℕ) (hn : n ≠ 1) :
    Rough R n ↔ R < n.minFac := by
  refine ⟨fun h => h _ (Nat.minFac_prime hn) (Nat.minFac_dvd _), ?_⟩
  intro h p hp hd
  exact h.trans_le (Nat.minFac_le_of_dvd hp.two_le hd)

abbrev AF := ArithmeticFunction ℝ

def sift (R : ℕ) (f : AF) : AF :=
  ⟨fun n => if Rough R n then f n else 0, by simp⟩

theorem sift_apply (R n : ℕ) (f : AF) :
    sift R f n = if Rough R n then f n else 0 := rfl

theorem sift_mul (R : ℕ) (f g : AF) :
    sift R (f*g) = sift R f * sift R g := by
  ext n
  rw [sift_apply,ArithmeticFunction.mul_apply,ArithmeticFunction.mul_apply]
  by_cases h : Rough R n
  · rw [ite_eq_left h]
    refine Finset.sum_congr rfl fun x hx => ?_
    have hxy := (Nat.mem_divisorsAntidiagonal.mp hx).1
    have hh := (rough_mul R x.1 x.2).mp (hxy.symm ▸ h)
    rw [sift_apply,sift_apply,ite_eq_left hh.1,ite_eq_left hh.2]
  · rw [ite_eq_right h]
    symm
    refine Finset.sum_eq_zero fun x hx => ?_
    have hxy := (Nat.mem_divisorsAntidiagonal.mp hx).1
    have hh : ¬ (Rough R x.1 ∧ Rough R x.2) := by
      rw [← rough_mul, hxy]
      exact h
    rw [sift_apply,sift_apply]
    by_cases h₁ : Rough R x.1
    · rw [ite_eq_right (show ¬Rough R x.2 from fun h₂ => hh ⟨h₁,h₂⟩),mul_zero]
    · rw [ite_eq_right h₁,zero_mul]

def slot (R : ℕ) : AF := sift R (ArithmeticFunction.zeta : AF) - 1
def weight (f : AF) : AF :=
  ⟨fun n => Real.log n * f n, by simp⟩

theorem weight_apply (f : AF) (n : ℕ) :
    weight f n = Real.log n * f n := rfl

theorem slot_apply (R n : ℕ) :
    slot R n = if 1 < n ∧ Rough R n then 1 else 0 := by
  rcases n with _|_|n
  · simp
  · simp [slot,sift_apply,rough_one,
      natCoe_apply,zeta_apply]
  · simp [slot,sift_apply,natCoe_apply,zeta_apply]

theorem weight_slot (R : ℕ) : weight (slot R) = sift R ArithmeticFunction.log := by
  ext n
  rw [weight_apply,slot_apply,sift_apply,log_apply]
  rcases n with _|_|n
  · simp
  · simp
  · by_cases h : Rough R (n+2) <;> simp [h]

theorem basic_conv (R : ℕ) :
    (1 + slot R) * sift R vonMangoldt = weight (slot R) := by
  rw [weight_slot,slot,add_sub_cancel,←sift_mul,zeta_mul_vonMangoldt]

theorem weight_mul (f g : AF) :
    weight (f*g) = weight f * g + f * weight g := by
  ext n
  rw [weight_apply,ArithmeticFunction.mul_apply,Finset.mul_sum,add_apply,
    ArithmeticFunction.mul_apply,ArithmeticFunction.mul_apply,←Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun x hx => ?_
  obtain ⟨he,h0⟩ := Nat.mem_divisorsAntidiagonal.mp hx
  have hh : x.1*x.2 ≠ 0 := he ▸ h0
  rw [weight_apply,weight_apply,←he, Nat.cast_mul, Real.log_mul
    (by exact_mod_cast left_ne_zero_of_mul hh) (by exact_mod_cast right_ne_zero_of_mul hh)]
  ring

theorem weight_pow (f : AF) (j n : ℕ) :
    weight (f^(j+1)) n = ((j:ℝ)+1) * (weight f * f^j) n := by
  induction j generalizing n with
  | zero => simp
  | succ j ih =>
    have hx : (weight (f^(j+1)) * f) n = ((j:ℝ)+1) * ((weight f * f^j) * f) n := by
      rw [ArithmeticFunction.mul_apply, ArithmeticFunction.mul_apply, Finset.mul_sum]
      refine Finset.sum_congr rfl fun x _ => ?_
      rw [ih,mul_assoc]
    rw [pow_succ _ (j+1),weight_mul,add_apply,hx,mul_assoc,←pow_succ,
      mul_comm (f^(j+1)) (weight f),Nat.cast_succ]
    ring

def supportedAbove (N : ℕ) (f : AF) := ∀ n : ℕ, n < N → f n = 0

theorem support_mul {f g : AF} {M N : ℕ} (hf : supportedAbove M f)
    (hg : supportedAbove N g) :
    supportedAbove (M*N) (f*g) := by
  intro n h
  rw [ArithmeticFunction.mul_apply]
  refine Finset.sum_eq_zero fun x hx => ?_
  have he := (Nat.mem_divisorsAntidiagonal.mp hx).1
  by_cases hm : x.1 < M
  · rw [hf _ hm,zero_mul]
  · have hn : x.2 < N := by
      by_contra! h'
      exact h.not_ge (he ▸ Nat.mul_le_mul (le_of_not_gt hm) h')
    rw [hg _ hn,mul_zero]

theorem slot_support (R : ℕ) : supportedAbove (R+1) (slot R) := by
  intro n hn
  rw [slot_apply,ite_eq_right]
  rintro ⟨hn',hh⟩
  have hv := (rough_minFac R hn'.ne').mp hh
  have hmin := Nat.minFac_le (by omega : 0 < n)
  omega

theorem mangoldt_support (R : ℕ) : supportedAbove (R+1) (sift R vonMangoldt) := by
  intro n hn
  by_cases h : 1 < n
  · rw [sift_apply,ite_eq_right]
    intro hh
    have hv := (rough_minFac R h.ne').mp hh
    have hmin := Nat.minFac_le (by omega : 0 < n)
    omega
  · have h01 : n = 0 ∨ n = 1 := by omega
    rcases h01 with rfl|rfl <;> simp [sift_apply]

theorem remainder_support (R j : ℕ) :
    supportedAbove ((R+1)^(j+1)) (slot R ^ j * sift R vonMangoldt) := by
  induction j with
  | zero => simpa using mangoldt_support R
  | succ j ih =>
    rw [pow_succ (R+1),pow_succ (slot R),mul_right_comm]
    exact support_mul ih (slot_support R)

/-- A finite inverse with the remainder retained in the convolution ring. -/
theorem six_inverse (f g w : AF) (h : (1+f)*g=w) :
    g = w-w*f+w*f^2-w*f^3+w*f^4-w*f^5+f^6*g := by
  rw [←h]
  ring

theorem mark_one (f : AF) (j n : ℕ) :
    (weight f * f^j) n = Real.log n * (f^(j+1)) n / ((j:ℝ)+1) := by
  rw [eq_div_iff (by positivity),mul_comm _ ((j:ℝ)+1),←weight_pow,weight_apply]

/-- Symmetric, ordered factorization sum. No squarefree hypothesis. -/
def six (R n : ℕ) : ℝ :=
  let f := slot R
  Real.log n * (f n - (f^2) n/2 + (f^3) n/3 - (f^4) n/4 + (f^5) n/5 - (f^6) n/6)

theorem six_exact {R n : ℕ} (hn : n < (R+1)^7) :
    (if Rough R n then vonMangoldt n else 0) = six R n := by
  have h := six_inverse _ _ _ (basic_conv R)
  have hh := congrArg (fun t : AF => t n) h
  have hz := remainder_support R 6 n hn
  change (sift R vonMangoldt) n = _
  simp only [sub_apply,add_apply,hz] at hh
  rw [hh]
  have h1 : weight (slot R) * slot R = weight (slot R) * slot R ^ 1 := by rw [pow_one]
  rw [h1,mark_one,mark_one,mark_one,mark_one,mark_one,weight_apply]
  unfold six
  norm_num
  ring

theorem eighth_power {A : ℕ} (hA : 1 ≤ A) :
    A < (⌊(A:ℝ)^(127/1000:ℝ)⌋₊ + 1)^8 := by
  have ha : (1:ℝ) ≤ A := by exact_mod_cast hA
  have hn : 0 ≤ (A:ℝ) := by positivity
  have h : (A:ℝ) < ((⌊(A:ℝ)^(127/1000:ℝ)⌋₊:ℕ) + (1:ℝ))^8 := by
    calc
      _ = (A:ℝ)^(1:ℝ) := (Real.rpow_one _).symm
      _ ≤ (A:ℝ)^((127/1000:ℝ)*(8:ℕ)) :=
        Real.rpow_le_rpow_of_exponent_le ha (by norm_num)
      _ = ((A:ℝ)^(127/1000:ℝ))^8 := Real.rpow_mul_natCast hn _ _
      _ < _ := pow_lt_pow_left₀ (Nat.lt_floor_add_one _) (by positivity) (by decide)
  exact_mod_cast h

/-- The integer floor and the strict lower endpoint from a19f. -/
theorem a19_six {A a v : ℕ} (hA : 1 ≤ A)
    (ha : ⌊(A:ℝ)^(127/1000:ℝ)⌋₊ < a) (hav : a*v ≤ A) :
    (if Rough ⌊(A:ℝ)^(127/1000:ℝ)⌋₊ v then vonMangoldt v else 0) =
    six ⌊(A:ℝ)^(127/1000:ℝ)⌋₊ v := by
  apply six_exact
  by_contra! h
  have ht := Nat.mul_le_mul (Nat.succ_le_of_lt ha) h
  have h8 := eighth_power hA
  rw [pow_succ' _ 7] at h8
  exact h8.not_ge (ht.trans hav)

#print axioms rough_one
#print axioms rough_mul
#print axioms rough_minFac
#print axioms sift_apply
#print axioms sift_mul
#print axioms weight_apply
#print axioms slot_apply
#print axioms weight_slot
#print axioms basic_conv
#print axioms weight_mul
#print axioms weight_pow
#print axioms support_mul
#print axioms slot_support
#print axioms mangoldt_support
#print axioms remainder_support
#print axioms six_inverse
#print axioms mark_one
#print axioms six_exact
#print axioms eighth_power
#print axioms a19_six

end GoldbachCollab.Moments.Six
end
