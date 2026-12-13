import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


/- Projection at the common modulus in 440. -/

theorem tproj_crt (x y k d m z i : ℤ) (hk : k ≠ 0)
    (h : x-y=k*z) (h₁ : k*d ∣ m*(x-y))
    (hi : i*m ≡ 1 [ZMOD d]) : k*d ∣ x-y := by
  rw [h] at h₁ ⊢
  rw [show m*(k*z)=k*(m*z) by ring, mul_dvd_mul_iff_left hk] at h₁
  rw [mul_dvd_mul_iff_left hk]
  have hm : i*m*z ≡ 0 [ZMOD d] := by
    rw [Int.modEq_iff_dvd, zero_sub, dvd_neg, mul_assoc]
    exact dvd_mul_of_dvd_right h₁ i
  have h' : z ≡ 0 [ZMOD d] := by
    simpa only [one_mul] using (hi.symm.mul_right z).trans hm
  rwa [Int.modEq_iff_dvd, zero_sub, dvd_neg] at h'

theorem tproj_pair {ι κ : Type*} (I : Finset ι) (K : Finset κ)
    (f : ι → ℝ) (g : κ → ℝ) (s : ℝ)
    (hf : ∑ i ∈ I, f i = s) (hg : ∑ j ∈ K, g j = s) :
    ∑ i ∈ I, ∑ j ∈ K, f i*g j = s^2 := by
  simp_rw [← Finset.mul_sum, hg, ← Finset.sum_mul, hf, sq]

theorem tproj_phase (q k r j y w c : ℤ) (hi : q*k*w ≡ 1 [ZMOD c])
    (hy : k*y ≡ 1 [ZMOD c]) :
    j*y ≡ ((q*j-k*r)+k*r)*w [ZMOD c] := by
  rw [sub_add_cancel]
  have H := (hi.mul_right (j*y)).symm.trans
    (show q*k*w*(j*y) ≡ q*j*w*(k*y) [ZMOD c] by
      rw [show q*k*w*(j*y)=q*j*w*(k*y) by ring])
  simpa only [one_mul, mul_one] using H.trans (hy.mul_left (q*j*w))

theorem tproj_real (q k r j h : ℝ) (hq : 0 < q) (hk : 0 < k)
    (hh : 0 < h) :
    j/(h*k)=(q*j-k*r)/(q*h*k)+r/(q*h) := by
  field_simp
  ring

theorem tproj_mean (N M B P D Z : ℝ) (hn : 0 < N) (hm : 0 < M)
    (hb : 0 < B) (hp : 0 < P) (hd : 0 < D) (hz : 0 < Z) :
    P*(P*M)/(P*B*D)*(N^2/Z+N*P*B*D)/(M*N^2/B) =
      P/(D*Z)+P^2/(N/B) := by
  field_simp

theorem tproj_relative (D H C S G : ℝ) (hd : 0 < D) (hh : 0 < H)
    (hs : 0 < S) (hg : 0 < G) :
    let X := C/D
    let Y := X/S
    (D/H)^2*(G*X*Y)*(X*Y*S^2/G)=(C^2/H/D)^2 := by
  dsimp
  field_simp

theorem tproj_fourier (N M R B P a q : ℝ) (hn : 0 < N) (hm : 0 < M)
    (hr : 0 < R) (hb : 0 < B) (hp : 0 < P) (ha : 0 < a) :
    P*N^2*R^2/(M*N^2/B)*(P*M/(a*(P*B)^2*R^2))*(q*a*P*B*R/(P*M)) =
    q*R/M := by field_simp

end GoldbachCollab.MajorBridge
end
