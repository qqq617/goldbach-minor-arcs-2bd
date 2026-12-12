import CenteredWindows
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Ring

/-! Note 292. Exact gcd splitting and inequalities in logarithmic coordinates. -/
namespace GoldbachCollab.MajorBridge

-- The gcd of e and k need not be 1.
theorem inner_factor {δ e k : ℕ} (hδ : 0 < δ) :
    (δ ∣ e*k ↔ δ / δ.gcd e ∣ k) ∧
    (δ ∣ e*k → e*k / δ = (e / δ.gcd e) * (k / (δ / δ.gcd e))) := by
  let g := δ.gcd e
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hδ
  have h1 : g ∣ δ := Nat.gcd_dvd_left _ _
  have h2 : g ∣ e := Nat.gcd_dvd_right _ _
  have hc : (δ / g).Coprime (e / g) := Nat.coprime_div_gcd_div_gcd hg
  have hi : δ ∣ e*k ↔ δ / g ∣ k := by
    calc
      _ ↔ g * (δ/g) ∣ g * (e/g * k) := by
        rw [← mul_assoc, Nat.mul_div_cancel' h1, Nat.mul_div_cancel' h2]
      _ ↔ δ/g ∣ e/g * k := Nat.mul_dvd_mul_iff_left hg
      _ ↔ _ := hc.dvd_mul_left
  refine ⟨hi, fun hd => ?_⟩
  change e*k / δ = (e/g) * (k / (δ/g))
  apply Nat.eq_of_mul_eq_mul_left hδ
  rw [Nat.mul_div_cancel' hd]
  calc
    _ = g * (e/g) * ((δ/g) * (k/(δ/g))) := by
      rw [Nat.mul_div_cancel' h2, Nat.mul_div_cancel' (hi.mp hd)]
    _ = g * (δ/g) * ((e/g) * (k/(δ/g))) := by ring
    _ = _ := by rw [Nat.mul_div_cancel' h1]

-- x, b, e, t are log_A N, log_A B, log_A E, log_A P.
theorem inner_replacement {x b e t : ℝ}
    (hx : (1405/10000) ≤ x) (hx' : x ≤ (145/1000))
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000))
    (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (ht : 0 ≤ t) (ht' : t ≤ x-(5/100000)) :
    t-x ≤ -(5/100000) ∧ x+b+e-1 ≤ -(313/1000) ∧
    x+2*(b+e)-t-1 ≥ (7605/100000) ∧ b-t ≥ (33405/100000) ∧
    2*(b-t)-1 ≤ -(38/1000) ∧ (1995/10000) ≤ x+e ∧
    -1+7/64+3*x+4*e+t+max 0 (1/4-x-e) ≤ -(22675/1000000) := by
  rw [max_eq_right (show 0 ≤ 1/4-x-e by linarith)]
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩

theorem inner_bin {a x b f : ℝ} (hstart : b+(3/10000) ≤ a+2*x) (hf : x-(1/10000) ≤ f) :
    b+(2/10000) ≤ a+x+f := by linarith

theorem inner_after_replacement {a x y w b e f s : ℝ}
    (ha : (199/1000) ≤ a) (hx : (1405/10000) ≤ x)
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000)) (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (hw : (656/1000) ≤ w) (hw' : w ≤ (661/1000)) (hn : a+x+w ≤ 1)
    (hy : (316/1000) ≤ y) (hy' : 2*y ≤ w)
    (hstart : b+(2/10000) ≤ a+x+f) (hf : (14/100) ≤ f)
    (hs : f ≤ s) (hs' : s ≤ (241/1000)) :
    (s ≤ (166/1000) → WindowCosts (b+e) (a+x) (s+e)) ∧
    ((166/1000) ≤ s → s ≤ (205/1000) → WindowCosts (b+e) (y+e) s) ∧
    ((205/1000) ≤ s → WindowCosts (b+e) (a+x) s) := by
  have hq : (538/1000) ≤ b+e := by linarith
  have hq' : b+e ≤ (542/1000) := by linarith
  refine ⟨fun _ => ?_, fun _ _ => ?_, fun _ => ?_⟩
  all_goals apply window_costs hq hq' <;> linarith

-- The previously obstructed box, including all endpoints inside the parent window.
theorem inner_test_window {a x b y z : ℝ}
    (ha : (199/1000) ≤ a) (hx : (1429/10000) ≤ x) (hx' : x ≤ (1431/10000))
    (hb : b ≤ (481/1000)) (hy : (3209/10000) ≤ y) (hy' : y ≤ (3211/10000))
    (hz : (3369/10000) ≤ z) (hz' : z ≤ (3371/10000)) :
    (656/1000) < y+z ∧ y+z < (661/1000) ∧ b+(3/10000) ≤ a+2*x ∧
    (141/1000) ≤ x-(5/100000) ∧ b+(2/10000) ≤ a+x+(141/1000) ∧ 2*y ≤ y+z ∧
    x ≤ (145/1000) := by
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩

theorem inner_sixth {x b e : ℝ}
    (hx : (134/1000) ≤ x) (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000))
    (he : (59/1000) ≤ e) (he' : e ≤ (61/1000)) (hcost : 6*x+2*(b+e) ≤ 1927/1000) :
    4*x ≥ (536/1000) ∧ e-x ≤ -(73/1000) ∧ x+b+e-1 ≤ -(315/1000) ∧
    2*(x+e)-b ≤ -(72/1000) ∧ x+2*b+e-1 ≥ (151/1000) ∧
    (7/32)*(4*x+2*b-1)-(x+2*b+e-1) ≤ -(37/1000) ∧
    -2+7/96+2*(b+e)+6*x ≤ -(1/12000) := by
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith,
    by linarith, by linarith⟩

theorem inner_remainder {a x w b e : ℝ} (ha : (199/1000) ≤ a)
    (hb : b ≤ (481/1000)) (he : e ≤ (61/1000))
    (hl : (9999/10000) ≤ a+x+w) (hu : a+x+w ≤ 1)
    (hc : 1927/1000 < 6*x+2*(b+e)) (hf : a+2*x < b+(3/10000)) :
    (1405/10000) < x ∧ x < (14115/100000) ∧ (6591/10000) < w ∧ w < (6605/10000) ∧
    a < (2003/10000) ∧ (48022/100000) < b ∧ (5905/100000) < e := by
  exact ⟨by linarith, by linarith, by linarith, by linarith,
    by linarith, by linarith, by linarith⟩

end GoldbachCollab.MajorBridge
