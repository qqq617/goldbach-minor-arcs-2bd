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

/-! The labelled sector and exponents of 419. -/

theorem selsect_local (c₀ d₀ s s₀ l r : ℝ)
    (he : c₀-d₀*s = l*r) :
    c₀-d₀*s₀ = l*r + d₀*(s-s₀) := by linear_combination he

theorem selsect_scale (S u v s₀ c₀ d₀ : ℝ)
    (hs : 0 < S) (hv : 0 < v) (ht : 0 < s₀) :
    d₀*u - (S*u/(v*s₀))*(c₀*v)/S = u*(d₀-c₀/s₀) := by
  field_simp

theorem selsect_phase (j c₀ v s₀ : ℝ)
    (hc : 0 < c₀) (hv : 0 < v) (hs : 0 < s₀) :
    -j * (c₀/s₀) / (c₀*v) = -j/(v*s₀) := by
  field_simp

theorem selsect_log (P B M N Ω : ℝ) (hp : P = B*Ω) (hb : 0 < B)
    (ho : 0 < Ω) : (N/P*B*M)*(M*N*Ω) = M^2*N^2 := by
  rw [hp]
  field_simp

theorem selsect_half (x f h : ℝ) :
    f - (x-h)/2 = (2*f+h-x)/2 := by ring

theorem selsect_moment (μ φ κ k : ℝ) :
    φ+κ+k*μ/2-(k-1)*μ < μ ↔ κ < k*μ/2-φ := by
  constructor <;> intro hx <;> linarith

theorem selsect_center (g : ℝ) :
    2*(0.04-g)+(0.165-g)-0.23 = 0.015-3*g ∧
    3*(0.025+2*g)/2-(0.04-g) = -0.0025+4*g ∧
    4*(0.025+2*g)/2-(0.04-g) = 0.01+5*g := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

theorem selsect_22 (k : ℕ) :
    0.23 + (0.04:ℝ) < k*0.025/2 ↔ 22 ≤ k := by
  constructor
  · intro h
    by_contra hn
    have ht : k ≤ 21 := by omega
    have hu : (k:ℝ) ≤ 21 := by exact_mod_cast ht
    linarith
  · intro h
    have hu : (22:ℝ) ≤ k := by exact_mod_cast h
    linarith

theorem selsect_same (x w r f t h : ℝ) :
    2*r+x+(w-f)+(r+x)/2+(f+x+r)/2+3*h/2 -
    ((x+w+r)+(w+r)+2*t) = r+f/2-w-t+3*h/2+(x-f-t) := by ring

theorem selsect_diff (x w r f h : ℝ) :
    2*r+x+(x-f)+(w-f)+(r+2*x)/2+(f+x+r)/2+h -
    ((x+w+r)+(w+r)+2*(x-f)) = r+(f+x)/2+h-w := by ring

theorem selsect_bessel (x w r f h : ℝ)
    (hh : 1+f+h = 2*(x+w+r)) :
    1+(x+h)+(f+x+r)-(r+2*x)-2*(x+w+r) = 0 := by linarith

end GoldbachCollab.MajorBridge
end
