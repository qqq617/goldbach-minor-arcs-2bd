import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Notes 296 and 297. Exact finite identities and real power inequalities. -/
namespace GoldbachCollab.MajorBridge

-- Removing g = gcd(e₁,e₂) before the second completion.
theorem short_dual_reduce {g a b u v h k : ℤ} :
    h*(v*(g*b)) - k*(u*(g*a)) = g*(h*(v*b) - k*(u*a)) ∧
    (g*a)*(g*b) = g*(g*a*b) := by
  constructor <;> ring

-- Two congruences for the common inverse.
theorem short_dual_inverse {g a b u v d w i z : ℤ}
    (hi : g*a*b*w*i = 1 + u*v*d*z) :
    g*a*w*(b*i) = 1 + u*d*(v*z) ∧ g*b*w*(a*i) = 1 + v*d*(u*z) := by
  constructor <;> linear_combination hi

-- T is the reduced product, S the original product, L the spectral level.
theorem short_dual_sizes {T S L J J₀ g M H v D p : ℝ}
    (hl : L=T*S) (hj : J*g=J₀) (hm : M*H=p*S*D*v) :
    J*L*g = J₀*T*S ∧ J*M*H*T = J*p*D*v*L := by
  constructor
  · rw [hl]; linear_combination T*S*hj
  · rw [hl]; linear_combination J*T*hm

-- All variables below are exponents. x = log_A(M/length of a dual block).
theorem short_dual_orthogonality {p h s b x : ℝ}
    (hx : 0 ≤ x) (hb : 0 ≤ b) (hp : p ≤ s) :
    (7/32)*x + min (max (-x) (h-s-b)) (-x+p-h) ≤ 0 := by
  rcases le_total ((7/32)*x) (s+b-h) with h₁ | h₁
  · have h₂ : max (-x) (h-s-b) ≤ -(7/32)*x := max_le (by linarith) (by linarith)
    have h₃ := min_le_left (max (-x) (h-s-b)) (-x+p-h)
    linarith
  · have h₂ := min_le_right (max (-x) (h-s-b)) (-x+p-h)
    linarith

theorem short_dual_spectral {p t h s b x j : ℝ}
    (hx : 0 ≤ x) (hb : 0 ≤ b) (hh : h ≤ s) (hp : p ≤ t) :
    -b+(7/32)*x+(j+p+b-h-t-x)+max (-x) (h-s-b) ≤ j-h := by
  have h₁ : max (-x) (h-s-b) ≤ 0 := max_le (by linarith) (by linarith)
  linarith

theorem short_dual_absorb {s b d j j₀ h : ℝ}
    (hd : 0 ≤ d) (hdb : d ≤ b) (hb : b ≤ j+h-s) (hj : j ≤ j₀)
    (hc : (7/32)*(j₀+h-s)+j₀ ≤ h) :
    (7/32)*d + max (-b) (j-h) ≤ 0 := by
  have h₁ : max (-b) (j-h) ≤ -(7/32)*d := max_le (by linarith) (by linarith)
  linarith

theorem short_dual_zero {t s h b j : ℝ}
    (hj : j ≤ t) (hh : h ≤ s) (hb' : b ≤ j+h-s) :
    max (h-t-b) (j-2*t) ≤ max 0 (h-t) - b := by
  have h₁ := le_max_right (0:ℝ) (h-t)
  have h₂ := le_max_left (0:ℝ) (h-t)
  apply max_le <;> linarith

theorem short_dual_bad_index {j u a q : ℝ}
    (hu : 0 ≤ u) :
    j-u+max 0 (a/2+u-q) ≤ j+max 0 (a/2-q) := by
  have h₁ := le_max_left (0:ℝ) (a/2-q)
  have h₂ := le_max_right (0:ℝ) (a/2-q)
  have h₃ : max 0 (a/2+u-q) ≤ u + max 0 (a/2-q) := max_le (by linarith) (by linarith)
  linarith

-- The cost in the square of the final ratio, including the number of choices for g.
theorem short_dual_common {s h g : ℝ} (hg : 0 ≤ g) (hh : h ≤ s) :
    -g+max 0 (1/2-2*s+g)+max 0 (h-s+g) ≤ max 0 (max (1/2-2*s) (1/2+h-3*s+g)) := by
  have h₁ := le_max_left (0:ℝ) (max (1/2-2*s) (1/2+h-3*s+g))
  have h₂ := le_max_right (0:ℝ) (max (1/2-2*s) (1/2+h-3*s+g))
  have h₃ := le_max_left (1/2-2*s) (1/2+h-3*s+g)
  have h₄ := le_max_right (1/2-2*s) (1/2+h-3*s+g)
  rcases le_total (1/2-2*s+g) 0 with h₅|h₅
  · rw [max_eq_left h₅]
    rcases le_total (h-s+g) 0 with h₆|h₆
    · rw [max_eq_left h₆]; linarith
    · rw [max_eq_right h₆]; linarith
  · rw [max_eq_right h₅]
    rcases le_total (h-s+g) 0 with h₆|h₆
    · rw [max_eq_left h₆]; linarith
    · rw [max_eq_right h₆]; linarith

end GoldbachCollab.MajorBridge
