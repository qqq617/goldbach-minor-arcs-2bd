import SemiprimeSwitch

/-! Note 316. Arithmetic of the two cusps and the level weights. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem level_w_inverse {a p u v : ℤ} (h : a*u-p*v=1) (x y t d : ℤ) :
    (a*x-p*y)*(u*d-p*t*v)-(u*y-v*x)*p*(a*t-d) = x*d-y*p*t := by
  linear_combination (x*d-y*p*t)*h

theorem level_w_residue {a p u v d : ℤ} (h : a*u-p*v=1)
    (hd : a ∣ d) (t : ℤ) : u*d-p*t*v ≡ t [ZMOD a] := by
  obtain ⟨k,hk⟩ := hd
  rw [Int.modEq_iff_dvd]
  exact ⟨u*(t-k), by linear_combination -t*h - u*hk⟩

theorem level_w_lift {a p u v : ℤ} (h : a*u-p*v=1) (k d : ℤ) :
    a*u*k+d ≡ d [ZMOD a] ∧ a ∣ p*a*k*v+a*d ∧
    -p*(a*u*k+d)*v+(p*a*k*v+a*d)*u=d := by
  refine ⟨?_, ⟨p*k*v+d, by ring⟩, ?_⟩
  · rw [Int.modEq_iff_dvd]
    exact ⟨-u*k, by ring⟩
  · linear_combination d*h

theorem level_bad_class {a p : ℤ} (hp : p ≠ 0) (t b d : ℤ) :
    a*p ∣ p*t-p*b*d ↔ t ≡ b*d [ZMOD a] := by
  rw [Int.modEq_iff_dvd]
  constructor
  · rintro ⟨k,h⟩
    refine ⟨-k, mul_left_cancel₀ hp ?_⟩
    linear_combination -h
  · rintro ⟨k,h⟩
    exact ⟨-k, by linear_combination -p*h⟩

theorem level_bad_width {a p : ℤ} (h : a ∣ p) (b : ℤ) :
    a*p ∣ -(p^2*b^2) ∧ 1+p*b ≡ 1 [ZMOD a] := by
  obtain ⟨k,hk⟩ := h
  rw [Int.modEq_iff_dvd]
  exact ⟨⟨-k*b^2, by linear_combination -p*b^2*hk⟩,
         ⟨-k*b, by linear_combination -b*hk⟩⟩

theorem level_bad_unique {a t d b c : ℤ} (h : IsCoprime a d)
    (hb : t ≡ b*d [ZMOD a]) (hc : t ≡ c*d [ZMOD a]) :
    b ≡ c [ZMOD a] := by
  obtain ⟨i,j,hij⟩ := h
  have hbc := hb.symm.trans hc
  rw [Int.modEq_iff_dvd] at hbc ⊢
  obtain ⟨k,hk⟩ := hbc
  exact ⟨i*(c-b)+j*k, by linear_combination j*hk - (c-b)*hij⟩

theorem level_bad_old {d e L a : ℤ} (h : L = d*e) (b c : ℤ)
    (hc : b*e ≡ c [ZMOD a]) (r : ℕ) :
    a^r*L*b ≡ d*(a^r*c) [ZMOD (a^(r+1)*d)] := by
  rw [Int.modEq_iff_dvd] at hc ⊢
  obtain ⟨k,hk⟩ := hc
  exact ⟨k, by rw [h, pow_succ]; linear_combination d*a^r*hk⟩

theorem level_normal_entry {a p x z k : ℤ} (hp : a ∣ p)
    (hx : x ≡ z [ZMOD a]) (b t : ℤ) :
    k*a + b*(x-z) - p*b^2*t ≡ 0 [ZMOD a] := by
  obtain ⟨l,hl⟩ := hp
  rw [Int.modEq_iff_dvd] at hx ⊢
  obtain ⟨m,hm⟩ := hx
  exact ⟨-k+b*m+l*b^2*t, by linear_combination b*hm + b^2*t*hl⟩

theorem level_quotient {B k s : ℕ} (hB : 0 < B) (h : B ∣ s*k) :
    B / Nat.gcd B s ∣ k :=
  (Nat.coprime_div_gcd_div_gcd (m := B) (n := s) (Nat.gcd_pos_of_pos_left s hB)).dvd_of_dvd_mul_left
    (by
      have hg := Nat.gcd_pos_of_pos_left s hB
      apply Nat.dvd_of_mul_dvd_mul_left hg
      rw [Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _), ← mul_assoc,
          Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)]
      exact h)

theorem level_weight_split {D K S U x : ℝ} (h₁ : x*U ≤ 1)
    (h₂ : x*K ≤ 1) (h₃ : 0 ≤ S) (h₄ : 0 ≤ D) :
    x * (U*S + K*D) ≤ S + D := by
  nlinarith [mul_le_mul_of_nonneg_right h₁ h₃, mul_le_mul_of_nonneg_right h₂ h₄]

end GoldbachCollab.MajorBridge
end
