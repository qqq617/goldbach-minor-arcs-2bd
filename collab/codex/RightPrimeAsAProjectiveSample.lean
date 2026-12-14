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

theorem rps_coprime (u d l g a b : ℤ)
    (h : u-d=l*g) (hc : a*u+b*d=1) :
    (a*l)*g+(a+b)*d=1 := by linear_combination hc - a*h

theorem rps_cross (A g d c x v G D V : ℤ)
    (h : x*d=A*g+c*v) (h' : x*D=A*G+c*V) :
    A*(g*D-G*d)=c*(V*d-v*D) := by
  linear_combination d*h' - D*h

theorem rps_remove (A c a b e x : ℤ)
    (hb : a*A+b*c=1) (h : A*e=c*x) : c ∣ e :=
  ⟨a*x+b*e,by linear_combination -e*hb + a*h⟩

theorem rps_small (c e : ℤ) (h : c ∣ e) (he : |e| < c) : e=0 := by
  by_contra hn
  have h' : |c| ≤ |e| := Int.le_of_dvd (abs_pos.mpr hn) (by
    rw [abs_dvd, dvd_abs]
    exact h)
  linarith [le_abs_self c]

theorem rps_fraction (g d G D a b x y : ℤ) (hd : 0 < d) (hD : 0 < D)
    (hc : a*g+b*d=1) (hc' : x*G+y*D=1) (h : g*D=G*d) :
    g=G ∧ d=D := by
  have h₁ : d ∣ D := ⟨a*G+b*D,by linear_combination -D*hc+a*h⟩
  have h₂ : D ∣ d := ⟨x*g+y*d,by linear_combination -d*hc'-x*h⟩
  have hdD : d=D := le_antisymm (Int.le_of_dvd hD h₁) (Int.le_of_dvd hd h₂)
  rw [hdD] at h
  exact ⟨mul_right_cancel₀ hD.ne' h,hdD⟩

theorem rps_ratio (s n h : ℝ) (hs : 0 < s) (hn : 0 < n) :
    (n*s)^2*(s*h)^2*(1+s^2/(n*s))/(n^2*s*s^4) =
       h^2/s+h^2/n := by field_simp

theorem rps_tilt (n s q h : ℝ) (he : h=n+s+q-1) :
    2*h-s=2*n+s+2*q-2 ∧ 2*h-n=n+2*s+2*q-2 := by
  constructor <;> linarith

theorem rps_window (n s q : ℝ) (hq : q ≤ 5625/10000)
    (hq' : 5624/10000 ≤ q) (hn : 28695/100000 ≤ n)
    (hn' : n ≤ 28705/100000)
    (hs : 28965/100000 ≤ s) (hs' : s ≤ 2939/10000) :
    14/1000 < n+s-q ∧ n+s-q < 19/1000 ∧
       2*n+s+2*q-2 ≤ -(7:ℝ)/1000 ∧
       n+2*s+2*q-2 ≤ -(15:ℝ)/100000 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith
end GoldbachCollab.MajorBridge
end
