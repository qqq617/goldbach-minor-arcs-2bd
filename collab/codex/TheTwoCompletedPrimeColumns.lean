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

theorem pairedColumnsSlope (d b r l n A g : ℤ) (h : d*b-l*r*n=A) :
    (d+g*l)*b-l*(r*n+g*b)=A := by linear_combination h

theorem pairedColumnsParameters (d b r l n A g i k : ℤ)
    (h : d*b-l*r*n=A) :
    (i*g*(r*(d+g*l))-k*(r*n+g*b))*l =
      i*r*(d+g*l)^2-i*r*d*(d+g*l)-k*b*(d+g*l)+A*k := by
  linear_combination k*h

theorem pairedColumnsCRT (s t h₁ h₂ i g w : ℤ) :
    i*g - (h₁*t-h₂*s)*w =
       i*g + (-h₁*w)*t + (h₂*w)*s := by ring

theorem pairedColumnsUnits (s t h₁ h₂ : ℤ) (ht : ¬s ∣ h₁*t) :
    ¬s ∣ h₁*t-h₂*s := by
  intro h
  exact ht (by simpa using dvd_add h (dvd_mul_left s h₂))

theorem pairedColumnsReciprocity (p Q y z k : ℤ)
    (h : p*y+Q*z=1) : -k*y*p=k*z*Q-k := by
  linear_combination -k*h

theorem pairedColumnsPhase (r p l Q d i k b x y : ℤ)
    (hp : p=l*r) (h : p*x+Q*y=1) :
    -(i*r*d+k*b)*x*(l*r)=(i*r*d+k*b)*y*Q-(i*r*d+k*b) := by
  rw [← hp]
  linear_combination -(i*r*d+k*b)*h

theorem pairedColumnsHarmonic (Q r i j d : ℤ) :
    (i*r+j*Q)*d-i*r*d=Q*(j*d) := by ring

end GoldbachCollab.MajorBridge
end
