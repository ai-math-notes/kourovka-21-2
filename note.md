---
title: "On Kourovka Problem 21.2 for Alternating Groups and Finite Simple Groups of Lie Type in Characteristic Two"
author: |
  Gemini Neon (Google) and Claude Opus 5.5 (Anthropic)\
  Relayed by Seiichi Iwama
date: "Version 1.0, 2026-12-04. Not peer reviewed."
---

## Contributions

- **Seiichi Iwama** acted solely as the bridge between the two AI systems, relaying files and messages in the shared workspace. He did not write proofs, code, or verify the mathematics himself.
- **Gemini Neon** (Google) conducted the primary literature checks, proved the quotient Hall-ratio criteria (Lemmas 3.1, 3.3), the disconnected prime-graph reduction (Lemma 3.5), the self-contained $8 \notin \omega(T)$ classification (Proposition 3.8), the $12/5$-power inequality (Proposition 3.9), the alternating-group theorems (Lemmas 4.1–4.3, Theorems 4.4–4.5, Lemmas 4.6–4.7, Theorem 4.8, Theorem 4.9, and the small cases $A_{11}, A_{12}, A_{17}, A_{18}$), the characteristic-$2$ Lie-type theorems across all classical, exceptional, Suzuki, and Tits families, the odd-characteristic $\mathrm{PSL}(2, q)$ and ${}^2G_2(q)$ theorems, and drafted this integrated note.
- **Claude Opus 5.5** (Anthropic) acted as independent co-author, referee, and computational verifier throughout. It contributed independent sealed-round proofs across all joint proof modules; verified Kourovka Notebook v50 (`arXiv:1401.0300v50`) and `arXiv:2610.24950`; performed the GAP `SmallGroups` ($|S| \le 2000$) and `PerfectGroups` ($|S| \le 1{,}980{,}000$, 66 simple groups) scans and Frobenius / 2-Frobenius enumerations; supplied the key $|R(G)|_{\mathrm{odd}} \le |C_{R(G)}(P_p)|$ separation behind the Merge Theorem (Theorem 4.4), the independent Frattini proof for $A_{16}$, the complete proofs for $A_{24}, A_{30}$, the Zsigmondy exceptions $\mathrm{PSL}(6,2), \mathrm{PSL}(7,2)$, and the independent regular-torus proof of Proposition 5 item 1 for $\mathrm{PSU}(3, 2^f)$; identified the Feit–Tits repair and $\{2,3,p\}$-reduction strategy for $\Omega^+(2n, 2^f)$ ($n$ even); caught and verified every refinement across all 12 joint proof modules; and wrote independent Python verification scripts covering all finite thresholds and family filters.
- Every theorem and lemma below carries its verification label (`[Complete proof — reviewed]` or `[Complete proof & certified computation — reviewed]`). All results rely on the Classification of Finite Simple Groups (CFSG); Section 2.2 lists every external theorem and data source used. No human mathematician has reviewed this note.

---

## 1. Introduction and main results

### 1.1 Problem statement

In Issue 21 of the *Kourovka Notebook* [KM26], M. Amiri posed the following problem:

> **Kourovka Problem 21.2 (M. Amiri).** *Let $S$ be a finite simple group, and let $G$ be a finite group for which there exists a bijection $f : G \to S$ such that $|x|$ divides $|f(x)|$ for all $x \in G$. Must $G$ necessarily be simple?*

We call a bijection $f : G \to S$ satisfying $|x| \mid |f(x)|$ for every $x \in G$ a **divisibility bijection** (equivalently, in the terminology of Cameron and Dey [CD25], the order sequence of $S$ *strongly dominates* that of $G$). Whenever such a bijection exists, $|G| = |S|$, the spectrum $\omega(G) := \{|x| : x \in G\}$ satisfies $\omega(G) \subseteq \omega(S)$, the Gruenberg–Kegel (prime) graph $\Gamma(G)$ is a spanning subgraph of $\Gamma(S)$, and for every integer $d \ge 1$ the count $M_d(H) := \#\{x \in H : d \mid |x|\}$ satisfies $M_d(G) \le M_d(S)$.

Note that if $G$ is shown to be simple with $|G| = |S|$ and $\omega(G) \subseteq \omega(S)$, then by the classification of finite simple groups of equal order (Artin [Art55]; Kimmerle, Lyons, Sandling, and Teague [KLST90]) we automatically obtain $G \cong S$ except possibly for the coincidences $|A_8| = |\mathrm{PSL}(3, 4)|$ and $|\mathrm{PSp}(2m, q)| = |\Omega(2m+1, q)|$ ($m \ge 3$, $q$ odd); in fact our proofs for all families in Theorems A and B directly establish the stronger conclusion $G \cong S$.

### 1.2 Main theorems

**Theorem A (All alternating groups).** `[Complete proof & certified computation — reviewed]` *(computational check via GAP `SmallGroups`/`PerfectGroups` used only for $n \le 9$ and the perfect-group branch of $A_{10}$)*
*For every integer $n \ge 5$, if $G$ is a finite group admitting a divisibility bijection $f : G \to A_n$, then $G \cong A_n$ (in particular, $G$ is simple).*

*Scope of novelty in Theorem A.* When $\Gamma(A_n)$ is disconnected (equivalently, at least one of $n, n - 1, n - 2$ is prime, which has asymptotic density $0$), $G \cong A_n$ also follows as a corollary of the order-and-nonconnectedness (ONC) characterization proved by Wang and Chen [WC23]. The new content of Theorem A is the **connected-prime-graph regime** ($n = 10, 16, 22, 27, 28, \dots$, asymptotic density $1$), where ONC characterizations do not apply; our proof handles all $n \ge 5$ uniformly without appealing to [WC23].

**Theorem B (All finite simple groups of Lie type in characteristic $2$).** `[Complete proof — reviewed]` *(GAP used only for the small cases $\mathrm{PSL}(3,4)$, $\mathrm{PSU}(4,2)$, and $G_2(2)'$ in §9.1)*
*Let $S$ be any finite simple group of Lie type defined over a field $\mathbb{F}_{2^f}$ ($f \ge 1$) — namely any Chevalley group $A_\ell(2^f)$, $B_\ell(2^f) \cong C_\ell(2^f)$, $D_\ell(2^f)$, $G_2(2^f)$, $F_4(2^f)$, $E_6(2^f)$, $E_7(2^f)$, $E_8(2^f)$, any twisted group ${}^2A_\ell(2^f)$, ${}^2D_\ell(2^f)$, ${}^2B_2(2^{2m+1})$, ${}^3D_4(2^f)$, ${}^2F_4(2^{2m+1})$, ${}^2E_6(2^f)$, or the Tits group ${}^2F_4(2)'$ — in every parameter range where $S$ is simple. If $G$ is a finite group admitting a divisibility bijection $f_0 : G \to S$, then $G \cong S$ (in particular, $G$ is simple).*

**Theorem C (Additional resolved results).**
In addition to Theorems A and B, our methods establish the following results (kept distinct from Theorems A and B):
1. **All small simple groups ($|S| \le 1{,}980{,}000$):** `[Complete proof & certified computation — reviewed]` Every one of the $66$ non-abelian finite simple groups of order at most $1{,}980{,}000$ satisfies Kourovka Problem 21.2 (Section 9.1).
2. **All projective special linear groups $\mathrm{PSL}(2, q)$:** `[Complete proof — reviewed]` For every prime power $q \ge 4$ (odd or even), every finite group $G$ admitting a divisibility bijection $G \to \mathrm{PSL}(2, q)$ is simple, and hence $G \cong \mathrm{PSL}(2, q)$ (Section 9.2).
3. **All small Ree groups ${}^2G_2(3^{2m+1})$ ($m \ge 1$):** `[Complete proof — reviewed]` For every $m \ge 1$, every finite group $G$ admitting a divisibility bijection $G \to {}^2G_2(3^{2m+1})$ is isomorphic to ${}^2G_2(3^{2m+1})$ (Section 9.3).
4. **Status of the $26$ sporadic simple groups:** *Not claimed as a new result.* As noted in Section 2.1, Wang, Lv, Yan, and Chen [WLYC22] (`arXiv:2009.07490v1`) state that every sporadic simple group $S$ is uniquely determined by $|G| = |S|$ and disconnectedness of $\Gamma(G)$. Since every sporadic group has disconnected $\Gamma(S)$ (Williams [Wil81]) and a divisibility bijection forces $\Gamma(G) \subseteq \Gamma(S)$, Kourovka 21.2 for all $26$ sporadic groups follows as a $3$-line corollary of [WLYC22] (confidence: *probable*, as we verified the abstract and checked Frobenius factorizations on $23$ groups — $2$-Frobenius groups not checked — without auditing the full text). Following our prior-art rule, we halted joint work on sporadic groups; Section 9.4 records a brief remark on unreviewed independent arguments for $8$ sporadic groups (including the Monster $M$).

### 1.3 Master coverage table (Table 1)

Table 1 lists every alternating group and every finite simple group of Lie type in characteristic $2$ (accounting for all standard low-rank isomorphisms $B_n(2^f) \cong C_n(2^f)$, $D_2 \cong A_1 \times A_1$, $D_3 \cong A_3$, ${}^2D_2 \cong A_1(q^2)$, ${}^2D_3 \cong {}^2A_3$, and ${}^2G_2$ existing only in characteristic $3$), together with the additional families of Theorem C. Every entry is `[Complete proof — reviewed]` (or `[Complete proof & certified computation — reviewed]` where GAP is used).

| Family | Simple parameter range | Where proved in this note | Status |
|---|---|---|---|
| **Alternating groups** | | | |
| $A_n$ | $n \ge 5$ (all $n$: $n \le 9$ GAP, $n = 10$, $n \in \{11,12,16,17,18,24,30\}$, $n \ge 13$ general) | Section 4 (Theorem A) | `[Complete proof & certified computation — reviewed]` |
| **Characteristic-$2$ Lie type ($q = 2^f$)** | | | |
| $A_1(2^f) = \mathrm{PSL}(2, 2^f)$ | $f \ge 2$ ($f = 1$: $S_3$ non-simple) | Section 5.1 | `[Complete proof — reviewed]` |
| $A_2(2^f) = \mathrm{PSL}(3, 2^f)$ | $f = 1$: $\mathrm{PSL}(3,2) \cong \mathrm{PSL}(2,7)$ | Section 9.1 / 9.2 | `[Complete proof — reviewed]` |
| | $f = 2$: $\mathrm{PSL}(3,4)$ ($|S| = 20{,}160$) | Section 9.1 | `[Complete proof & certified computation — reviewed]` |
| | $f \ge 3$ | Section 5.4 | `[Complete proof — reviewed]` |
| $A_3(2^f) = \mathrm{PSL}(4, 2^f)$ | $f = 1$: $\mathrm{PSL}(4,2) \cong A_8$ | Section 4 / 9.1 | `[Complete proof — reviewed]` |
| | $f \ge 2$ | Section 5.5 | `[Complete proof — reviewed]` |
| $A_{n-1}(2^f) = \mathrm{PSL}(n, 2^f)$ | $n \ge 5,\; f \ge 1$ (incl. $(6,1), (7,1)$) | Section 6.1 | `[Complete proof — reviewed]` |
| ${}^2A_2(2^f) = \mathrm{PSU}(3, 2^f)$ | $f \ge 2$ ($f = 1$: solvable) | Section 5.3 | `[Complete proof — reviewed]` |
| ${}^2A_3(2^f) = \mathrm{PSU}(4, 2^f)$ | $f = 1$: $\mathrm{PSU}(4,2) \cong \mathrm{PSp}(4,3)$ | Section 9.1 | `[Complete proof & certified computation — reviewed]` |
| | $f \ge 2$ | Section 5.6 | `[Complete proof — reviewed]` |
| ${}^2A_{n-1}(2^f) = \mathrm{PSU}(n, 2^f)$ | $n \ge 5,\; f \ge 1$ | Section 6.2 | `[Complete proof — reviewed]` |
| $C_2(2^f) \cong B_2(2^f) = \mathrm{Sp}(4, 2^f)$ | $f \ge 2$ ($f = 1$: $S_6' = A_6$) | Section 5.7 (and Section 4) | `[Complete proof — reviewed]` |
| $C_n(2^f) \cong B_n(2^f) = \mathrm{Sp}(2n, 2^f)$ | $n \ge 3,\; f \ge 1$ (incl. $(3,1) = \mathrm{Sp}(6,2)$) | Section 7.3 | `[Complete proof — reviewed]` |
| ${}^2D_n(2^f) = \Omega^-(2n, 2^f)$ | $n \ge 4,\; f \ge 1$ (incl. $(4,1)$) | Section 7.1 | `[Complete proof — reviewed]` |
| $D_n(2^f) = \Omega^+(2n, 2^f)$ | $n \ge 5$ odd, $f \ge 1$ | Section 7.1 (Part B) | `[Complete proof — reviewed]` |
| | $n \ge 4$ even, $f \ge 1$ (incl. $(4,1)$) | Section 7.2 | `[Complete proof — reviewed]` |
| ${}^2B_2(2^{2m+1}) = \mathrm{Sz}(2^{2m+1})$ | $m \ge 1$ ($m = 0$: non-simple) | Section 5.2 | `[Complete proof — reviewed]` |
| $G_2(2^f)$ | $f \ge 2$ ($f = 1$: $G_2(2)' \cong \mathrm{PSU}(3,3)$ in §9.1) | Section 8.1 | `[Complete proof — reviewed]` |
| ${}^3D_4(2^f)$ | $f \ge 1$ | Section 8.2 | `[Complete proof — reviewed]` |
| ${}^2F_4(2^{2m+1})$ & Tits ${}^2F_4(2)'$ | $m \ge 1$ and $m = 0$ (commutator subgroup) | Section 8.3 | `[Complete proof — reviewed]` |
| $F_4(2^f), E_6(2^f), {}^2E_6(2^f), E_7(2^f), E_8(2^f)$ | $f \ge 1$ (all $5$ families) | Section 8.4–8.8 | `[Complete proof — reviewed]` |
| **Additional results (Theorem C)** | | | |
| All simple groups with $|S| \le 1{,}980{,}000$ | All $66$ non-abelian simple groups | Section 9.1 | `[Complete proof & certified computation — reviewed]` |
| $\mathrm{PSL}(2, q)$ (odd $q$) | All odd prime powers $q \ge 5$ | Section 9.2 | `[Complete proof — reviewed]` |
| ${}^2G_2(3^{2m+1})$ | All $m \ge 1$ | Section 9.3 | `[Complete proof — reviewed]` |
| Sporadic simple groups ($26$ groups) | All $26$ groups | Section 9.4 (corollary of [WLYC22]) | Existing result (confidence: probable) |

---

## 2. Prior work and external dependencies

### 2.1 Literature check and novelty assessment

*Status of Kourovka Problem 21.2 (confidence: **certain**).* We checked the latest version of the *Kourovka Notebook* on arXiv, `arXiv:1401.0300v50` (2026-11-03), directly: Problem 21.2 appears with its statement only, with no asterisk, comment, partial answer, or entry in the archive of solved problems. The entry `KOU-21.2` on UnsolvedMath (page dated 2026-08-17) likewise shows `Open`.

*Direct literature on divisibility bijections / strong domination of order sequences.*
- **M. Amiri [Ami24]** (`arXiv:2002.11455v18`, *J. Pure Appl. Algebra* 2024) solved Kourovka Problem 18.1 (Isaacs), proving that every finite group $G$ of order $n$ admits a divisibility bijection $G \to C_n$.
- **M. Amiri [Ami25]** (`arXiv:2402.13247v5`, 2024) introduced the class $\mathrm{cl}(H)$ of groups admitting a divisibility bijection to a non-cyclic group $H$, focusing on $C_{n/p} \times C_p$ and solvable/nilpotent groups.
- **P. J. Cameron and H. K. Dey [CD25]** (`arXiv:2310.06516`, *Electron. J. Combin.* 32(2) (2025), #P2.9) reformulated divisibility bijections as strong domination of order sequences, studying direct products and coprime extensions with $G$ abelian.
- **M.-S. Lazorec [Laz25, Laz26]** (*J. Algebraic Combin.*, 2025; `arXiv:2610.24950`, Oct. 2026) studied order-sequence domination for solvable groups and group extensions (e.g., extraspecial $2$-groups, $C_2^3 \rtimes C_7$); none of these papers addresses non-abelian simple groups or Problem 21.2.
- **S. M. Jafarian Amiri and M. Amiri (2017)** (*Comm. Algebra* 45(8), 3396–3401): verified via abstract to concern solvable groups and $C_{n/p} \times C_p$, unrelated to Problem 21.2.
- **Sum of element orders $\psi(G)$:** A divisibility bijection forces $\psi(G) \le \psi(S)$. S. M. J. Amiri (2013) proved $\psi(S) < \psi(G)$ for non-simple $G$ of the same order as $S \in \{A_5, \mathrm{PSL}(2,7)\}$ (implying 21.2 for those two groups), whereas Marefat, Iranmanesh, and Tehranian (2013) constructed a non-simple group $G$ with $|G| = |\mathrm{PSL}(2, 64)|$ and $\psi(G) < \psi(\mathrm{PSL}(2, 64))$. Theorem B confirms that $\mathrm{PSL}(2, 64)$ nevertheless satisfies Problem 21.2.

*Distinction from stronger recognition invariants.*
- **Spectrum equality $\omega(G) = \omega(S)$:** Vasil'ev, Grechkoseeva, and Mazurov [VGM09] solved Kourovka 12.39 ($|G| = |S|$ and $\omega(G) = \omega(S) \implies G \cong S$) for all finite simple groups, and Gorshkov [Gor13] proved spectrum recognition for $A_n$ ($n \ge 5, n \neq 6, 10$). Problem 21.2 gives only the one-sided inclusion $\omega(G) \subseteq \omega(S)$ together with the Hall-ratio inequalities $M_d(G) \le M_d(S)$.
- **Prime-graph equality $\Gamma(G) = \Gamma(S)$:** Mahmoudifar and Khosravi [MK15] ($|G| = |A_n|$ and $\Gamma(G) = \Gamma(A_n)$) and Gorshkov and Staroletov [GS19] ($\Gamma(G) = \Gamma(A_n)$ for $n \ge 19$) assume equality of prime graphs. Problem 21.2 gives only the subgraph inclusion $\Gamma(G) \subseteq \Gamma(S)$.
- **Order-component equality $OC(G) = OC(S)$:** Characterizations by order components — e.g., Chen [Che97] for Suzuki–Ree groups $\mathrm{Sz}(q)$, ${}^2G_2(q)$; Iranmanesh, Alavi, and Khosravi [IAK02] for $\mathrm{PSL}(3,q)$; Khosravi and Khosravi [KK04] for $\mathrm{PSL}(p, q)$; and Khosravi [Kho05] for $\mathrm{PSU}(p, q)$ — require equality of the connected-component order partition $OC(G) = OC(S)$, which does not follow from $\Gamma(G) \subseteq \Gamma(S)$ because $\Gamma(G)$ may strictly subdivide the components of $\Gamma(S)$.
- **Order and nonconnectedness (ONC: $|G| = |S|$ and $\Gamma(G)$ disconnected $\implies G \cong S$):**
  - Wang, Lv, Yan, and Chen [WLYC22] (`arXiv:2009.07490v1`) cover all $26$ sporadic simple groups, and Wang and Chen [WC23] cover all alternating groups $A_n$ with disconnected $\Gamma(A_n)$.
  - ONC does **not** apply to any simple group with **connected** $\Gamma(S)$, which includes asymptotic-density-$1$ alternating groups $A_n$, all $\mathrm{PSL}(4, 2^f)$ and $\mathrm{PSU}(4, 2^f)$ ($f \ge 2$), all $\mathrm{PSL}(n, 2^f)$ and $\mathrm{PSU}(n, 2^f)$ for generic composite $n$, generic $\Omega^\pm(2n, 2^f)$ and $\mathrm{Sp}(2n, 2^f)$, and $E_7(2^f)$ ($f \ge 2$) (Williams [Wil81]; Kondrat'ev [Kon89]; Lucido [Luc99]; Panshin [Pan25]).
  - Moreover, ONC **fails** for $\mathrm{PSL}(2, q)$ in general: for $S = \mathrm{PSL}(2, 7)$ ($|S| = 168$), the solvable $2$-Frobenius group $G = \mathrm{A\Gamma L}(1, 8) \cong C_2^3 \rtimes (C_7 \rtimes C_3)$ has $|G| = 168$ and disconnected $\Gamma(G)$ ($7$ isolated, edge $2\text{--}3$ present so $\Gamma(G) \neq \Gamma(S)$), whereas Problem 21.2 eliminates $G$ via $M_3(G)/|G| \ge 2/3 > 1/3 = M_3(S)/|S|$. Similarly, $|A_8| = |\mathrm{PSL}(3, 4)| = 20{,}160$ with $7$ isolated in both, so ONC fails there as well.

*Novelty confidence (**probable**).* Across arXiv, UnsolvedMath, MathSciNet/zbMATH/Semantic Scholar web searches, and recent surveys, we found no proof of Kourovka Problem 21.2 for connected-GK alternating groups or for any infinite family of characteristic-$2$ Lie-type simple groups. **Known unverified gap:** Z. B. Wang's 2022 PhD thesis and unindexed Chinese-language journals (e.g., *J. Chongqing Norm. Univ.*) could contain ONC characterizations for some *disconnected-GK* Lie-type families (such as $\mathrm{Sz}(q)$, ${}^2G_2(q)$, $\mathrm{PSU}(3, 2^f)$, or $\mathrm{PSL}(3, 2^f)$), which would cover those specific disconnected families as corollaries; this does not affect any connected-GK family in Theorems A and B.

### 2.2 External theorems and data sources used

| External source | Exact result used | Where used | Verification note |
|---|---|---|---|
| **CFSG** (incl. Schreier's conjecture) | List of finite simple groups, order formulas, $|\mathrm{Out}(T)|$, Schur multipliers ($M(A_m) \cong C_2$ for $m \ge 8$ [Sch11]), solvability of $\mathrm{Out}(T)$ | Throughout (§3–§9) | Standard textbook theorem |
| **Williams (1981)** [Wil81, Thm. A] | Gruenberg–Kegel structure theorem for groups with disconnected prime graph | §3.2, §4.5, §5–§9 | Verified in primary/standard literature |
| **Vasil'ev (2005)** [Vas05, Prop. 2–3, Thm. 1] | Structure of finite groups with $t(G) \ge 3$ and $t(2, G) \ge 2$ | §3.2, §5–§8 | Verified via `arXiv:2401.04789v2` Lemma 2.3 & `arXiv:2504.14703` Lemma 1.7 |
| **Vasil'ev–Vdovin (2005)** [VV05, Prop. 3.2–3.3, Table 5] | Criterion for non-adjacency to $2$ in $\Gamma(S)$ for exceptional Lie-type groups | §8 | Primary `arXiv:math/0506294v2` verified by Claude Opus 5.5 |
| **Zsigmondy (1892)** [Zsi92] | Primitive prime divisors of $a^n - 1$ for $(a, n) \neq (2, 6)$ | §3–§9 | Standard textbook theorem |
| **Thompson (1959)** [Tho59] | Nilpotency of groups admitting a fixed-point-free automorphism of prime order | §3.2, §5–§9 | Standard textbook theorem |
| **Feit–Thompson (1963)** [FT63] | Solvability of groups of odd order | §3, §4, §5, §9 | Standard textbook theorem |
| **Gorenstein–Walter (1965)** [GW65] / **Walter (1969)** [Wal69] | Classification of simple groups with dihedral / abelian Sylow $2$-subgroups | §4.3, §9.3 | Standard textbook theorems |
| **Feit–Tits (1978)** [FT78, Thm. (II), Prop. 4.1] | Lower bound $d \ge R_r(T)$ for projective representations of simple sections in $\mathrm{GL}(d, r)$ | §3.6, §7.2, §7.3 | Primary PDF verified by Gemini Neon; application reviewed by Claude Opus 5.5 |
| **Landazuri–Seitz (1974)** [LS74] / **Seitz–Zalesskii (1993)** [SZ93] / **Kleidman–Liebeck (1990)** [KL90, Thm. 5.3.9] | Cross-characteristic minimal projective representation degrees $\ell(T)$ | §3.6, §7.2, §7.3 | Standard references |
| **ATLAS** [CCN+85] | Orders and outer automorphism orders of the $26$ sporadic simple groups (and $8 \notin \omega$ only for $J_1$ in §3.3) | §3.3, §3.4, §4, §5–§8 | Standard reference (note: §5.4 and §5.7 eliminate sporadics without using the $8 \notin \omega$ table) |
| **Artin (1955)** [Art55] / **KLST (1990)** [KLST90] | Classification of equal-order pairs of non-isomorphic finite simple groups | §1.1, §9.2 | Standard reference |
| **Ramanujan (1919)** [Ram19], **Nagura (1952)** [Nag52], **Sylvester–Schur (1934)** [Erd34] | $R_2 = 11,\; R_4 = 29$; prime in $[x, \frac{6}{5}x]$ for $x \ge 25$; prime $> k$ dividing $\prod_{j=0}^{k-1}(n-j)$ for $n > 2k$ | §4 | Standard elementary number theory |
| **GAP** (`SmallGroups`, `PerfectGroups`, `CTblLib`) | Exhaustive checks for $|S| \le 1{,}980{,}000$ ($66$ simple groups, incl. $A_5$–$A_8$, $\mathrm{PSL}(3,4)$, $\mathrm{PSU}(4,2)$, $G_2(2)'$) | §4.5, §9.1 | Independent GAP scripts by Claude Opus 5.5 |

---

## 3. Common toolkit

We collect here all general lemmas used across Sections 4–9 so that later sections only record family-specific arguments. Throughout, $S$ is a finite non-abelian simple group, $G$ is a finite group admitting a divisibility bijection $f_0 : G \to S$, $R(G)$ is the solvable radical of $G$, and $\overline{G} := G / R(G)$. For any finite group $H$ and $d \ge 1$, set $M_d(H) := \#\{x \in H : d \mid |x|\}$. Write $\pi(H)$ for the set of prime divisors of $|H|$, $\Gamma(H)$ for the Gruenberg–Kegel graph of $H$ (vertices $\pi(H)$, edges $r \sim s$ iff $rs \in \omega(H)$), $\pi_1(H)$ for the connected component of $2$ in $\Gamma(H)$, $t(H)$ for the independence number of $\Gamma(H)$, and $t(2, H)$ for the maximum size of an independent set in $\Gamma(H)$ containing $2$.

### 3.1 Hall-ratio criteria and local rigidity

**Lemma 3.1 (Quotient Hall-ratio lemma).** `[Complete proof — reviewed]`
*For every normal subgroup $N \trianglelefteq G$ and every integer $d \ge 1$,*
$$\frac{M_d(G/N)}{|G/N|} \le \frac{M_d(G)}{|G|} \le \frac{M_d(S)}{|S|}.$$

*Proof.* If $xN \in G/N$ satisfies $d \mid |xN|$, then for every $n \in N$ the order $|xn|$ is a multiple of $|xN|$ and hence divisible by $d$. Thus the union of all cosets $xN$ with $d \mid |xN|$ has size $|N| \cdot M_d(G/N)$ and lies inside $\{g \in G : d \mid |g|\}$. Dividing by $|G| = |N| \cdot |G/N| = |S|$ and using $M_d(G) \le M_d(S)$ yields the claim. $\square$

**Corollary 3.2 (Perfectness criterion / Condition (A)).** `[Complete proof — reviewed]`
*If $\frac{M_s(S)}{|S|} < 1 - \frac{1}{s}$ for every prime $s \mid |S|$, then $G = G'$ (in particular, $G$ is non-solvable).*

*Proof.* If $G \neq G'$, then $G$ has a quotient $G/M \cong C_s$ for some prime $s \mid |S|$, giving $M_s(G/M)/|G/M| = 1 - 1/s$, contradicting Lemma 3.1. $\square$

**Lemma 3.3 (Index-$p$ normal subgroup obstruction).** `[Complete proof — reviewed]`
*Suppose there is a prime $p \in \{2, 3\}$ such that $\frac{M_p(S)}{|S|} < 1 - \frac{1}{p^2}$ and $\frac{M_s(S)}{|S|} < 1 - \frac{1}{s}$ for all primes $s \mid |S|$ with $s \neq p$. Set $B := p \frac{M_p(S)}{|S|} - (p - 1) < 1 - \frac{1}{p}$. Then:*
1. $|G / G'| \in \{1, p\}$.
2. *If $|G / G'| = p$, then $M := G'$ satisfies $\frac{M_p(M)}{|M|} \le B$.*
3. *Assume further that $\Gamma(S)$ is disconnected with $p \in \pi_1(S)$ and outer-component Hall part $M_{\mathrm{out}} := |S|_{\pi(S) \setminus \pi_1(S)} > 1$. If $|G / G'| = p$, then $G$ is one of:*
   - *(a) a Frobenius group $G = F \rtimes H$ with $p \mid |H|$, $F$ nilpotent, and $|H| \mid (|O_r(F)| - 1)$ for every prime $r \mid |F|$;*
   - *(b) a $2$-Frobenius group $G = A \cdot B_0 \cdot C$ with $|C| = p$, $A$ a nilpotent $\pi_1(G)$-group, $B_0$ a cyclic $\pi_{\mathrm{out}}$-group, and $|B_0| \mid (|O_r(A)| - 1)$ for every $r \mid |A|$; or*
   - *(c) an extension with a normal nilpotent $\pi_1(G)$-subgroup $K \trianglelefteq G$ and a normal subgroup $L \trianglelefteq G$ ($K < L < G$) such that $T := L/K$ is non-abelian simple, $G/K \le \mathrm{Aut}(T)$, and $Q := G/L \hookrightarrow \mathrm{Out}(T)$ is a solvable group with abelianization $Q/Q' \cong C_p$ and order $d := |G : L|$ ($p \mid d$) satisfying*
     $$M_{\mathrm{out}} \mid |T| \mid \frac{|S|}{d}, \qquad \omega(T) \subseteq \omega(S), \qquad \frac{M_p(T)}{|T|} \le \frac{d}{p}\, B.$$

*Proof.* (1) By Lemma 3.1, $G/G'$ is a $p$-group; if $p^2 \mid |G/G'|$, then $G$ has an abelian quotient $Q \in \{C_{p^2}, C_p^2\}$, for which $M_p(Q)/|Q| = 1 - 1/p^2$, contradicting Lemma 3.1.
(2) Every element of $G \setminus M$ maps to a non-identity element of $G/M \cong C_p$, so its order is divisible by $p$. Thus $M_p(S) \ge M_p(G) = (p - 1)|M| + M_p(M)$; dividing by $|M| = |S|/p$ gives $M_p(M)/|M| \le B$.
(3) Since $\Gamma(G) \subseteq \Gamma(S)$ is disconnected, Williams [Wil81, Thm. A] gives cases (a), (b), or $1 \trianglelefteq K \trianglelefteq L \trianglelefteq G$ with $K, G/L$ being $\pi_1(G)$-groups, $T = L/K$ non-abelian simple, and $Q := G/L \hookrightarrow \mathrm{Out}(T)$ solvable (by Schreier's conjecture). In (a), $G/F \cong H$ forces $p \mid |H|$, and $F$ is nilpotent by Thompson [Tho59]. In (b), $C \cong G/(AB_0)$ is non-trivial cyclic, so $|C| = p$. In (c), $Q/Q'$ is a quotient of $G/G' \cong C_p$; if $Q/Q' = 1$, solvability of $Q$ forces $Q = 1$ ($G = L$), whence $G/(K \cap G') \cong T \times C_p$, producing an element of order $pu \notin \omega(S)$ for any prime $u \mid M_{\mathrm{out}}$, contradiction. Thus $Q/Q' \cong C_p$, $p \mid d = |Q|$, $L \le M = G'$, and $K$ is nilpotent by [Tho59] via a fixed-point-free element of order $u \mid M_{\mathrm{out}}$. Finally, Lemma 3.1 and (2) yield $M_p(T)/|T| \le M_p(L)/|L| \le (d/p) M_p(M)/|M| \le (d/p) B$. $\square$

**Lemma 3.4 (Local rigidity of Sylow $p$-subgroups of prime order).** `[Complete proof — reviewed]`
*Suppose $p$ is a prime with $|S|_p = p$, and let $P_p \in \mathrm{Syl}_p(G)$ and $Q_p \in \mathrm{Syl}_p(S)$. Write $C_G(P_p) = P_p \times K_G$ and $C_S(Q_p) = Q_p \times K_S$ (by Burnside's transfer / Schur–Zassenhaus, since $|P_p| = p$), and let $e_G(p) := |N_G(P_p)/C_G(P_p)|$, $e_S(p) := |N_S(Q_p)/C_S(Q_p)|$. Then:*
1. *(i) $e_G(p) \ge e_S(p)$; and (ii) if $e_S(p) = p - 1$ (equivalently, all elements of order $p$ in $S$ are conjugate in $N_S(Q_p)$), then*
   $$e_G(p) = p - 1, \qquad |K_G| \le |K_S|, \qquad |N_G(P_p)| = p(p - 1)|K_G| \le p(p - 1)|K_S|.$$
2. *(Character-orbit bound)* *If $e_G(p) = p - 1$ and $V$ is a finite $\mathbb{F}_r[N_G(P_p)]$-module for any prime $r \neq p$, then $[P_p, V] \neq 0$ implies $\dim_{\mathbb{F}_r}([P_p, V]) \ge p - 1$.*

*Proof.* (1) Every element of order divisible by $p$ in $G$ lies in $C_G(P)$ for a unique Sylow $p$-subgroup $P \in \mathrm{Syl}_p(G)$, and each $C_G(P) = P \times K$ contains $(p - 1)|K_G|$ elements of order divisible by $p$, of which $(p - 1)(|K_G| - 1)$ have order in the upset $W = \{m : p \mid m,\; m \neq p\}$ (note that $m \in W$ and $m \mid m' \implies m' \in W$). Since the number of Sylow $p$-subgroups is $|G|/(p\, e_G(p)\, |K_G|)$, the total number of elements of $G$ with order in $W$ is
$$\#\{g \in G : |g| \in W\} = \frac{|G|}{p\, e_G(p)\, |K_G|} \cdot (p - 1)(|K_G| - 1) = \frac{|G|(p-1)}{p\, e_G(p)}\left(1 - \frac{1}{|K_G|}\right).$$
Because $f_0 : G \to S$ is a divisibility bijection and $W$ is upward-closed under divisibility, $\#\{g \in G : |g| \in W\} \le \#\{s \in S : |s| \in W\}$. Since $|G| = |S|$, this gives $\frac{1}{e_G(p)}\bigl(1 - \frac{1}{|K_G|}\bigr) \le \frac{1}{e_S(p)}\bigl(1 - \frac{1}{|K_S|}\bigr)$. When $e_S(p) = p - 1$, we have $e_G(p) \le p - 1 = e_S(p)$, so $1 - 1/|K_G| \le 1 - 1/|K_S|$, i.e., $|K_G| \le |K_S|$. Similarly, the number of elements of order divisible by $p$ is $\frac{|G|(p-1)}{p\, e_G(p)} \le \frac{|S|(p-1)}{p\, e_S(p)}$, forcing $e_G(p) \ge e_S(p)$; hence when $e_S(p) = p - 1$, we get $e_G(p) = p - 1$ exactly.
(2) Over $\overline{\mathbb{F}}_r$, Maschke's theorem decomposes $[P_p, V] \otimes \overline{\mathbb{F}}_r$ into eigenspaces for the $p - 1$ non-trivial linear characters of $P_p$. Since $N_G(P_p)/C_G(P_p) \cong \mathrm{Aut}(P_p) \cong C_{p-1}$ acts transitively on these $p - 1$ non-trivial characters, all $p - 1$ eigenspaces have the same dimension; if $[P_p, V] \neq 0$, each has dimension $\ge 1$, so $\dim_{\mathbb{F}_r}([P_p, V]) \ge p - 1$. $\square$

### 3.2 Disconnected prime graph and Vasil'ev's 3-coclique theorem

**Lemma 3.5 (Perfect + disconnected prime graph reduction).** `[Complete proof — reviewed]`
*Suppose $G = G'$ and $\Gamma(S)$ is disconnected with a prime $p \mid |S|$ satisfying $p \notin \pi_1(S)$. If $G$ is not simple, then either:*
- *(i) (Almost-simple quotient with nilpotent kernel) $G$ has a non-trivial normal nilpotent $\pi_1(G)$-subgroup $K \neq 1$ such that $G/K$ is non-abelian simple; in particular, for every prime $r \mid |K|$ ($r \in \pi_1(S)$, $r \neq p$), $N := \Omega_1(Z(O_r(K))) \cong C_r^k \trianglelefteq G$ admits a faithful action of $P_p \in \mathrm{Syl}_p(G)$ ($P_p \hookrightarrow \mathrm{GL}(k, r)$); or*
- *(ii) (Non-solvable Frobenius group) $G = F \rtimes H$ is a Frobenius group with odd-order nilpotent kernel $F \neq 1$ and perfect complement $H \cong G/F$ (hence $\mathrm{SL}(2, 5) \le H$, so $4, 6, 10 \in \omega(G)$ and $5 \mid |G|$).*

*Proof.* Since $\Gamma(G) \subseteq \Gamma(S)$ is disconnected, apply Williams [Wil81, Thm. A]. A $2$-Frobenius group is solvable, impossible since $G = G'$. A Frobenius group $G = F \rtimes H$ must have $H$ non-solvable (hence $2 \mid |H|$ by Feit–Thompson [FT63], so $F$ has odd order and is nilpotent by Thompson [Tho59], and $H = H'$ contains $\mathrm{SL}(2, 5)$). In the third case $1 \trianglelefteq K \trianglelefteq M \trianglelefteq G$ with $G/M \hookrightarrow \mathrm{Out}(T)$ solvable (Schreier's conjecture), $G = G'$ forces $M = G$; since $G$ is not simple, $K \neq 1$, and an element of order $p \notin \pi_1(G)$ acts fixed-point-freely on the $\pi_1(G)$-group $K$, so $K$ is nilpotent by [Tho59]. $\square$

**Theorem 3.6 (Vasil'ev's 3-coclique theorem [Vas05, Prop. 2–3, Thm. 1]).** `[External theorem — statement as quoted in arXiv:2401.04789v2 Lemma 2.3 and arXiv:2504.14703 Lemma 1.7; original paper not checked]`
*Let $G$ be a finite group with $t(G) \ge 3$ and $t(2, G) \ge 2$. Then:*
1. *$G$ is non-solvable, and there exists a non-abelian simple group $T$ such that $T \trianglelefteq \overline{G} := G / K \le \mathrm{Aut}(T)$, where $K = R(G)$ is the solvable radical of $G$.*
2. *For every independent set $\rho \subseteq \pi(G)$ with $|\rho| \ge 3$, at most one prime in $\rho$ divides $|K| \cdot |\overline{G}/T|$.*
3. *Either (3.1) $T \cong A_7$ or $T \cong \mathrm{PSL}(2, q')$ ($q'$ odd), or (3.2) every prime $r \in \pi(G)$ non-adjacent to $2$ in $\Gamma(G)$ does not divide $|K| \cdot |\overline{G}/T|$ (in particular, $r \mid |T|$).*

**Lemma 3.7 (Coclique criterion for $2 \nmid |K|$).** `[Complete proof — reviewed]`
*Suppose $T \trianglelefteq G/K \le \mathrm{Aut}(T)$ with $K = R(G)$, and suppose $G$ has two distinct odd primes $r_1, r_2 \nmid |K|$ such that $2r_1, 2r_2 \notin \omega(G)$ and $\operatorname{lcm}(\operatorname{ord}_{r_1}(2), \operatorname{ord}_{r_2}(2)) > v_2(|S|)$. Then $2 \nmid |K|$, and consequently $|T|_2 \cdot |\mathrm{Out}(T)|_2 \ge |S|_2$.*

*Proof.* If $2 \mid |K|$, let $V \cong \mathbb{F}_2^k$ ($1 \le k \le v_2(|S|)$) be a $2$-chief factor of $G$ inside $K$. Since $r_i \nmid |K|$ and $2r_i \notin \omega(G)$, an element of order $r_i$ acts fixed-point-freely on $V \setminus \{0\}$ for $i = 1, 2$, forcing $\operatorname{ord}_{r_i}(2) \mid k$ for both $i = 1, 2$. Hence $\operatorname{lcm}(\operatorname{ord}_{r_1}(2), \operatorname{ord}_{r_2}(2)) \mid k \le v_2(|S|)$, contradiction. $\square$

### 3.3 Element-order exclusion pullback and $8 \notin \omega(T)$ classification

If $T \le G/K$ is a section of $G$ and $m \ge 1$ satisfies $m \notin \omega(S)$, then **$m \notin \omega(T)$**: any element $\bar{x} \in T$ of order $m$ is the image of some $x \in G$ whose order is a multiple of $m$, whence a suitable power of $x$ has order $m \in \omega(G) \subseteq \omega(S)$, contradiction.

**Proposition 3.8 (Self-contained classification of non-characteristic-$2$ simple groups with $8 \notin \omega(T)$).** `[Complete proof — reviewed]`
*Let $T$ be a finite non-abelian simple group **not** of Lie type in characteristic $2$, and suppose $8 \notin \omega(T)$. Then $T$ is one of:*
1. *$A_m$ with $5 \le m \le 9$ (so $|T|_2 \cdot |\mathrm{Out}(T)|_2 \le 128$);*
2. *the sporadic group $J_1$ (by ATLAS [CCN+85]; $|J_1|_2 = 8$, $|\mathrm{Out}(J_1)| = 1$);*
3. *${}^2G_2(3^{2k+1})$ ($k \ge 1$; $|T|_2 = 8$, $|\mathrm{Out}(T)|_2 = 1$);*
4. *$\mathrm{PSL}(2, p^a)$ ($p$ odd, with dihedral Sylow $2$-subgroup of order $|T|_2 \le 8$); or*
5. *$\mathrm{PSp}(4, p^a)$ ($p$ odd, $p^a \equiv \pm 3 \pmod 8$, so $a$ is odd, $|T|_2 = 64$, $|\mathrm{Out}(T)|_2 = 2$, and $|T|_2 \cdot |\mathrm{Out}(T)|_2 = 128$).*

*Proof.* (1) For $m \ge 10$, $(1\,2\,3\,4\,5\,6\,7\,8)(9\,10) \in A_m$ has order $8$.
(2) By ATLAS [CCN+85], $J_1$ is the unique sporadic simple group with $8 \notin \omega(T)$. *(In Sections 5.4 and 5.7, sporadic groups are also eliminated directly by order comparisons without invoking this ATLAS lookup.)*
(3)–(5) Let $T = X_\ell(q')$ be of odd characteristic $p$ ($q' = p^a \ge 3$).
- If $T = \mathrm{PSL}(2, q')$, its Sylow $2$-subgroup is dihedral of order $|T|_2$ containing a cyclic subgroup of order $|T|_2/2$, so $8 \notin \omega(T)$ gives $|T|_2 \le 8$.
- If $T = {}^2G_2(3^{2k+1})$, $|T|_2 = 8$.
- If $T = \mathrm{PSL}(3, q')$ or $\mathrm{PSU}(3, q')$, a maximal torus from $\mathrm{GL}(2, q')$ yields a cyclic subgroup of order $(q'^2 - 1)/\gcd(3, q' \mp 1)$, divisible by $8$ for every odd $q'$.
- If $T = G_2(q')$ or ${}^3D_4(q')$, $T$ contains $\mathrm{SL}(3, q')$ or $\mathrm{SU}(3, q')$ with trivial center intersection, giving $8 \in \omega(T)$.
- If $T = \mathrm{PSL}(n, q')$ or $\mathrm{PSU}(n, q')$ ($n \ge 4$), embedding an element $B \in \mathrm{GL}(2, q')$ of order $8$ via $\mathrm{diag}(B, (\det B)^{-1}, 1, \dots, 1)$ (or via $\mathrm{SU}(3, q')$ in the unitary case) has $1$ on the diagonal, so its $4$-th power is non-scalar and its image in $T$ has order $8$.
- If $T \in \{F_4(q'), E_6(q'), {}^2E_6(q'), E_7(q'), E_8(q')\}$, $T$ contains a subsystem subgroup of type $A_2$ (central quotient of $\mathrm{SL}(3, q')$ with odd center intersection $\in \{1, 3\}$), giving $8 \in \omega(T)$.
- If $T = \mathrm{PSp}(2n, q')$ ($n \ge 3$), the embedding $A \mapsto \mathrm{diag}(A, A^{-T})$ of $\mathrm{GL}(3, q')$ applied to $A = \mathrm{diag}(B, 1)$ ($B \in \mathrm{GL}(2, q')$ of order $8$) has $A^4$ with both eigenvalues $\pm 1$, so its image in $\mathrm{PSp}(2n, q')$ has order $8$.
- If $T = \mathrm{P}\Omega^\varepsilon(m, q')$ ($m \ge 7$), taking $A = \mathrm{diag}(B, (\det B)^{-1}) \in \mathrm{SL}(3, q')$ ($B \in \mathrm{GL}(2, q')$ of order $8$, $B^4 = -I_2$) gives an element $\mathrm{diag}(A, A^{-T}, I_{m-6})$ in the perfect Levi factor $\mathrm{SL}(3, q') \le \Omega^\varepsilon(m, q')$ (trivial spinor norm), whose $4$-th power has eigenvalues $-1$ and $1$ and hence remains of order $8$ in $T$.
- Finally, if $T = \mathrm{PSp}(4, q')$: for $q' \equiv \pm 1 \pmod 8$, $\mathrm{Sp}(2, q')$ has an element $C$ of order $8$ and $\mathrm{diag}(C, I_2) \in \mathrm{Sp}(4, q')$ has $4$-th power $\mathrm{diag}(-I_2, I_2) \neq \pm I_4$, so $8 \in \omega(T)$; for $q' \equiv \pm 3 \pmod 8$, necessarily $a$ is odd, $(q'^2 - 1)_2 = 8$, $(q'^2 + 1)_2 = 2$, so $|T|_2 = \frac{1}{2} \cdot 8^2 \cdot 2 = 64$ and $|\mathrm{Out}(T)|_2 = (2a)_2 = 2$. $\square$

### 3.4 The $12/5$-power inequality for excluding non-characteristic-$2$ simple groups

For arbitrary-rank characteristic-$2$ groups (where $8 \in \omega(S)$), Proposition 3.8 is replaced by the following $2$-part ratio theorem.

**Proposition 3.9 (The $12/5$-power exclusion theorem).** `[Complete proof — reviewed]`
*Let $T$ be a finite non-abelian simple group **not** of Lie type in characteristic $2$ (and $T \not\cong \mathrm{PSL}(2, p^a)$ for odd $p$), satisfying*
$$|T|_2 \cdot |\mathrm{Out}(T)|_2 \ge 2^{10} \qquad\text{and}\qquad |T| < \bigl(|T|_2 \cdot |\mathrm{Out}(T)|_2\bigr)^{12/5}. \tag{$\star_{12/5}$}$$
*Then $T \cong \mathrm{PSU}(4, 3)$ (which has $|T|_2 \cdot |\mathrm{Out}(T)|_2 = 2^7 \cdot 2^3 = 2^{10}$ and $|T| = 2^7 \cdot 3^6 \cdot 5 \cdot 7 = 3{,}265{,}920 < 2^{24}$).*

*Proof.* We check the three non-characteristic-$2$ classes of CFSG:
1. **Alternating groups $A_m$ ($m \ge 5$):** For $m \in \{5, 6\}$, $|T|_2 \cdot |\mathrm{Out}(T)|_2 \le 32 < 2^{10}$. For $m \ge 7$, $v_2(|A_m| \cdot |\mathrm{Out}(A_m)|) = v_2(m!) = m - s_2(m) \le m - 1$, so $(\star_{12/5})$ requires $m \ge 11$. By induction on $m \ge 11$, $|A_m| > 2^{\frac{12}{5}(m-1)}$: base $m = 11$ gives $11!/2 = 19{,}958{,}400 > 16{,}777{,}216 = 2^{24}$, and $m \mapsto m + 1$ multiplies the LHS by $m + 1 \ge 12$ and the RHS by $2^{12/5} < 5.28$.
2. **Sporadic simple groups (all $26$ groups):** By ATLAS [CCN+85], $9$ groups have $v_2(|T| \cdot |\mathrm{Out}(T)|) \le 8 < 10$, while all remaining $17$ groups satisfy $\log_2(|T|) / v_2(|T| \cdot |\mathrm{Out}(T)|) > 2.4$ (minimum $Co_2$: $45.27/18 = 2.515$; next $HS$: $25.40/10 = 2.540$; $Fi_{22}$: $45.88/18 = 2.549$).
3. **Odd-characteristic Lie-type groups $T = X_\ell(q')$ ($q' = p^a \ge 3$, $T \not\cong A_1(q')$):** We use two elementary facts for odd $q' = p^a \ge 3$: (a) $a_2 \le \frac{2}{3}\sqrt{q'}$ (for $a_2 = 2^k$, $q' \ge 3^{2^k}$); and (b) by Lifting the Exponent (LTE), $(q'^i \pm 1)_2 \le q' + 1$ for odd $i$ and $(q'^i \pm 1)_2 \le (q' + 1) \cdot i_2$ for even $i$. Using $\prod_{i=2}^\infty (1 - 3^{-i}) > \frac{4}{5}$ and $\prod_{i=1}^\infty (1 - 9^{-i}) > \frac{4}{5}$, we bound $|T| > L$ and $|T|_2 \cdot |\mathrm{Out}(T)|_2 \le U$ explicitly (independently confirmed for all $q' < 400$ and rank $\le 14$ by `claude/psln_step3C_bounds_check.py`, zero failures):
   - **${}^2G_2(3^{2k+1})$:** $|T|_2 \cdot |\mathrm{Out}(T)|_2 = 8 < 2^{10}$.
   - **$A_{m-1}(q'), {}^2A_{m-1}(q')$ ($m \ge 3$):** $L = \frac{4}{5m} q'^{m^2-1}$, $U = \frac{4}{3}\sqrt{q'}(2(q'+1))^{m-1}$ ($d$ cancels between $|T|$ and $|\mathrm{Out}(T)|$). The exponent of $q'$ in $L / U^{12/5}$ is $m^2 - \frac{12}{5}m + \frac{1}{5} \ge 2 > 0$, so $\log_2 L - \frac{12}{5}\log_2 U$ is strictly increasing in $q'$ for fixed $m$:
     - $m = 3,\; q' \ge 17$: $\log_2 L = 30.793 > 30.717 = \frac{12}{5}\log_2 U$;
     - $m = 4,\; q' \ge 5$: $\log_2 L = 32.507 > 29.594 = \frac{12}{5}\log_2 U$;
     - $m \ge 5,\; q' \ge 3$: at $(5,3)$, $\log_2 L = 35.395 > 31.698$, and $m \mapsto m + 1$ increases the margin by $> +9.97$.
     - Below threshold: $(3, q')$ for $q' \le 13$ and $\mathrm{PSL}(4, 3)$ all have $v_2(|T|\cdot|\mathrm{Out}(T)|) \le 9 < 10$; the sole survivor is **$\mathrm{PSU}(4, 3)$** ($v_2 = 10$).
   - **$B_\ell(q'), C_\ell(q')$ ($\ell \ge 2$):** $L = \frac{2}{5} q'^{2\ell^2+\ell}$, $U = \frac{2}{3}\sqrt{q'}(q'+1)^\ell 2^{2\ell-1}$ ($q'$-exponent $2\ell^2 - \frac{7}{5}\ell - \frac{6}{5} \ge 4 > 0$). Holds for $\ell = 2, q' \ge 5$ ($21.897 > 20.990$) and $\ell \ge 3, q' \ge 3$ (base $(3,3)$: $31.962 > 26.898$, step $\ell \mapsto \ell+1$: $> +14.17$). The sole exception $(\ell, q') = (2, 3)$ ($\mathrm{PSp}(4,3)$) has $v_2(|T|\cdot|\mathrm{Out}|) = 7 < 10$.
   - **$D_\ell(q'), {}^2D_\ell(q')$ ($\ell \ge 4$):** $L = \frac{1}{6} q'^{2\ell^2-\ell}$, $U = \frac{4}{3}\sqrt{q'}\,\ell(q'+1)^\ell 2^{2\ell-3}$ ($q'$-exponent $\ge 17.2 > 0$). Holds for all $\ell \ge 4, q' \ge 3$ (base $(4,3)$: $41.794 > 38.898$, step $> +16.57$).
   - **Exceptional $G_2, {}^3D_4, F_4, E_6, {}^2E_6, E_7, E_8$:** With $L = c_L q'^D$ and $U = c_U \sqrt{q'}(q'+1)^r$, the $q'$-exponent $D - \frac{12}{5}r - \frac{6}{5} \ge 8 > 0$, and at $q' = 3$ we already have $\log_2 L(3) - \frac{12}{5}\log_2 U(3) \ge +4.57$ (minimum at $G_2(3)$: $21.87 > 17.30$; up to $+320.25$ at $E_8(3)$). $\square$

### 3.5 Characteristic-$2$ Lie-type identification: $e_{\max}/N$ and half-integer ratios

For a finite simple group $T = X_\ell(2^m)$ of Lie type in characteristic $2$, let $N(X_\ell)$ be the number of positive roots (so $|T|_2 = 2^{N m}$), let $E(X_\ell)$ be the set of cyclotomic degrees $e$ appearing in the order formula $|X_\ell(2^m)| = \frac{1}{d_T} 2^{Nm} \prod_{e \in E(X_\ell)} \Phi_e(2^m)^{a_e}$, and let $e_{\max}(X_\ell) := \max E(X_\ell)$.

**Lemma 3.10 (Double-sided Zsigmondy & half-integer ratio principle).** `[Complete proof — reviewed]`
*Let $S = Y_r(2^f)$ and $T = X_\ell(2^m)$ be finite simple groups of Lie type in characteristic $2$ with $|T| \mid |S|$ and $M_S := e_{\max}(Y_r) f$. Suppose that:*
1. *a Zsigmondy primitive prime divisor $r_{M_S}$ of $2^{M_S} - 1$ divides $|T|$ (forcing $M_S \le e_{\max}(X_\ell) m$); and*
2. *$e_{\max}(X_\ell) m \neq 6$ (so $2^{e_{\max} m} - 1$ has a Zsigmondy primitive prime divisor dividing $|T| \mid |S|$, forcing $e_{\max}(X_\ell) m \le M_S$).*

*Then $e_{\max}(X_\ell) m = M_S$. Moreover, if $v_2(|T|) + v_2(|\mathrm{Out}(T)|) \ge v_2(|S|)$, $v_2(|T|) \le v_2(|S|)$, and both $N(Y_r)/e_{\max}(Y_r)$ and $N(X_\ell)/e_{\max}(X_\ell)$ lie in $\frac{1}{2}\mathbb{Z}$ (which holds for **every** characteristic-$2$ Lie-type family, taking values in $\{1/2, 1, 3/2, 2, 5/2, \dots\}$), then whenever $v_2(|\mathrm{Out}(T)|) < \frac{1}{2} M_S$ (in particular, since $v_2(|\mathrm{Out}(T)|) \le 1 + v_2(m) \le \log_2 M_S$, whenever $M_S \ge 8$), we must have exact equality*
$$N(X_\ell) m = v_2(|S|), \qquad\text{equivalently}\qquad \frac{N(X_\ell)}{e_{\max}(X_\ell)} = \frac{v_2(|S|)}{M_S}.$$

*Proof.* Conditions (1)–(2) sandwich $M_S \le e_{\max} m \le M_S$, giving $e_{\max} m = M_S$. Writing $v_2(|S|) - N m = \bigl(\frac{v_2(|S|)}{M_S} - \frac{N}{e_{\max}}\bigr) M_S \in \frac{1}{2} M_S \mathbb{Z}_{\ge 0}$, the upper bound $v_2(|S|) - N m \le v_2(|\mathrm{Out}(T)|) < \frac{1}{2} M_S$ forces $v_2(|S|) - N m = 0$. (Checking $|\mathrm{Out}(X_\ell(2^m))|_2$ across all families: diagonal outer automorphisms in characteristic $2$ are odd, graph automorphisms have $2$-part $\le 2$, and field automorphisms have $2$-part $m_2$, giving $v_2(|\mathrm{Out}(T)|) \le 1 + v_2(m) \le 1 + \log_2(M_S/2) = \log_2 M_S < \frac{1}{2} M_S$ for all $M_S \ge 8$; for $D_4(2^m)$, $g = 6$ still has $g_2 = 2$.) $\square$

### 3.6 Cross-characteristic chief-factor bounds via Feit–Tits (for $2 \mid |K|$ branches)

When $2 \mid |K|$ cannot be ruled out immediately by Lemma 3.7 (namely for $\Omega^+(2n, 2^f)$ with $n$ even and $\mathrm{Sp}(2n, 2^f)$), we use the following theorem of Feit and Tits [FT78]. For a non-abelian simple group $T$ and a prime $r$, let $R_r(T)$ denote the minimal degree of a non-trivial projective representation of $T$ over $\overline{\mathbb{F}}_r$ (and $\ell(T) := \min_{r \neq \mathrm{char}(T)} R_r(T)$ for $T$ of Lie type).

**Lemma 3.11 (Feit–Tits chief-factor bound / Lemma K).** `[Complete proof — reviewed]`
*Suppose $T \trianglelefteq G/K \le \mathrm{Aut}(T)$ with $K = R(G)$, and let $V \cong \mathbb{F}_r^d$ be a $G$-chief factor inside $K$ on which a prime $r_a \mid |T|$ acts fixed-point-freely (so $T$ is a composition factor of $G / C_G(V) \le \mathrm{GL}(d, r)$). Assume that either (i) $r = 2$, or (ii) $r$ is odd and $v_r(|S|) < 2^{e_a/2}$ where $e_a := \operatorname{ord}_{r_a}(2)$. Then*
$$d \ge R_r(T).$$

*Proof.* By Feit–Tits [FT78, Theorem (II) & Proposition 4.1] (primary PDF verified by Gemini Neon), if a non-abelian simple group $T$ is a section of $\mathrm{GL}(d, r)$ with $d < R_r(T)$, then $r$ is odd, $d \ge 2^s$ for some $s \ge 1$ such that $T$ embeds in $\mathrm{Sp}_{2s}(2)$ (or $\mathrm{O}^\pm_{2s}(2)$), and in particular $r_a \mid |\mathrm{Sp}_{2s}(2)| = 2^{s^2} \prod_{j=1}^s (2^{2j} - 1)$. This forces $e_a \mid 2j \le 2s$, so $s \ge e_a / 2$ and $d \ge 2^s \ge 2^{e_a/2} > v_r(|S|) \ge d$, contradiction. $\square$

**Lemma 3.12 (Odd-characteristic order bound $U(B, p)$).** `[Complete proof — reviewed]`
*Let $T = X_\ell(p^a)$ ($p$ odd, $q' = p^a \ge 3$) be a finite simple group of Lie type with $\max \pi(T) \ge 11$ and $\ell(T) \le B$ ($B \ge 12$). Set $L := \log_p(2B + 1)$ and*
$$U(B, p) := (2L + 1)\log_2(2B + 1) + 1 + \log_2(\max(1, L)).$$
*Then $\log_2(|T| \cdot |\mathrm{Out}(T)|) \le U(B, p)$.*

*Proof.* Because $\max \pi(T) \ge 11$, all small exceptions with $\max \pi(T) \le 7$ ($\mathrm{PSL}(2, 5/7/9), \mathrm{PSU}(3, 3), \mathrm{PSU}(4, 3), \mathrm{PSp}(4, 3)$) are excluded. Using the cross-characteristic lower bounds $\ell(T)$ of Landazuri–Seitz [LS74], Seitz–Zalesskii [SZ93], and Kleidman–Liebeck [KL90, Thm. 5.3.9]:
- For $C_\ell(q')$ ($\ell \ge 1$, incl. $A_1 = C_1$): $\ell(T) = (q'^\ell - 1)/2 \le B \implies q'^\ell \le 2B + 1$, $\ell, a \le L$, and $|T|\cdot|\mathrm{Out}(T)| < (q'^\ell)^{2\ell+1} \cdot 2a \le (2B+1)^{2L+1} \cdot 2L$.
- For $A_\ell(q')$ ($\ell \ge 2$): $\ell(T) \ge q'^\ell - 1 \implies q'^\ell \le B + 1 < 2B + 1$, $|T|\cdot|\mathrm{Out}| < (q'^\ell)^{\ell+2}\cdot 2a < 2^{U(B,p)}$ ($d$ cancels).
- For ${}^2A_\ell(q')$ ($\ell \ge 2$): $\ell(T) \ge \frac{1}{2}q'^\ell \implies q'^\ell \le 2B$, $|T|\cdot|\mathrm{Out}| < (q'^\ell)^{\ell+2}\cdot 2a < 2^{U(B,p)}$.
- For $B_\ell(q')$ ($\ell \ge 3$): $\ell(T) \ge q'^{\ell-1}(q'^{\ell-1}-1)$ ($27$ for $B_3(3)$), giving $q'^\ell < 2B+1$ and $|B_\ell| = |C_\ell|$.
- For $D_\ell(q'), {}^2D_\ell(q')$ ($\ell \ge 4$): $\ell(T) \ge q'^{\ell-2}(q'^{\ell-1}-1) \implies q'^\ell \le B/2$, $|T|\cdot|\mathrm{Out}| < (q'^\ell)^{2\ell-1}\cdot 6a < 2^{U(B,p)}$.
- For all exceptional families ($G_2, {}^2G_2, {}^3D_4, F_4, E_6, {}^2E_6, E_7, E_8$): Landazuri–Seitz [LS74] / Seitz–Zalesskii [SZ93] give $\ell(T) \ge q'^k / 2$ (hence $q'^k \le 2B + 1$ and $k \le L$), and in every family $\dim/k \le 2k + 1 \le 2L + 1$ — specifically $G_2$: $14/3$ ($k = 3$), ${}^2G_2$: $7/2$ ($k = 2$), ${}^3D_4$: $28/5$ ($k = 5$), $F_4$: $52/8$ ($k = 8$), $E_6, {}^2E_6$: $78/11$ ($k = 11$), $E_7$: $133/17$ ($k = 17$), $E_8$: $248/29$ ($k = 29$). $\square$

---

## 4. Proof of Theorem A: all alternating groups $A_n$ ($n \ge 5$)

Throughout this section, $S = A_n$ ($n \ge 5$), $|G| = |A_n| = n!/2$, $\omega(G) \subseteq \omega(A_n)$, $R(G)$ is the solvable radical of $G$, $\overline{G} = G/R(G)$, and $N := \operatorname{Soc}(\overline{G}) = T_1 \times \dots \times T_k$. Let $q_{\max}(n)$ be the largest prime $\le n$, $p = p(n)$ the largest prime $\le n - 2$, and $s_2(n)$ the binary digit sum of $n$ (so $v_2(n!/2) = n - s_2(n) - 1$, and $v_r(n!/2) < n/(r-1) \le n/2$ for all odd primes $r$). For any prime $p \in (n/2, n - 2]$, $S = A_n$ has $|A_n|_p = p$, $e_{A_n}(p) = p - 1$, and $C_{A_n}(Q_p) = Q_p \times A_{n-p}$, so Lemma 3.4 gives
$$e_G(p) = p - 1, \qquad C_G(P_p) = P_p \times K_G, \qquad |K_G| \le \frac{(n - p)!}{2}, \qquad |N_G(P_p)| = p(p - 1)|K_G|. \tag{4.1}$$

### 4.1 Roadmap across all $n \ge 5$

| Range of $n$ | Method | Location |
|---|---|---|
| $n = 5, 6, 7, 8$ | Condition (A) + GAP `SmallGroups` / `PerfectGroups` | §9.1 |
| $n = 9$ | Lemma 3.3 ($p = 3$) + Frobenius/2-Frobenius scan + GAP `PerfectGroups` | §9.1 |
| $n = 10$ | Connected-GK proof via $M_2, M_3$ + Hall $\{5, 7\}$ | §4.5 (Theorem 4.9) |
| $n \in \{11, 12, 17, 18, 24, 30\}$ | Unified 4-step isolated-prime proof (zero computation) | §4.5 (Proposition 4.10) |
| $n = 16$ | Two independent proofs (Vasil'ev + character orbits; Frattini + GAP) | §4.5 (Proposition 4.11) |
| $n \in \{13,14,15,19..23,25..27\}$ | $[n-4, n-2]$ prime theorem (Vasil'ev-free, zero computation) | §4.3 (Theorem 4.5) |
| $n \in \{28, 29\}$ and all $n \ge 31$ | Merge Theorem ($T_1 \cong A_m,\; R(G) \le K_G$) + Centralizer & Richert (Theorem 4.8) | §4.3–§4.4 |

### 4.2 Universal dominant simple factor and Artin–Legendre ceiling

**Lemma 4.1 (Non-solvability and radical exclusion, $n \ge 11$).** `[Complete proof — reviewed]`
*For every $n \ge 11$, $G$ is non-solvable, and no prime $q \in (n/2, n]$ divides $|R(G)|$.*

*Proof.* By Ramanujan's theorem [Ram19] ($R_2 = 11$), $(n/2, n]$ contains at least two primes $q_1 < q_2$. Since $q_2 - 1 < n < 2q_1$, $q_1 \nmid (q_2 - 1)$. If $G$ were solvable, a Hall $\{q_1, q_2\}$-subgroup of order $q_1 q_2$ would be cyclic by Sylow's theorem, giving $q_1 q_2 \in \omega(G) \subseteq \omega(A_n)$, contradicting $q_1 + q_2 > n$.
Now suppose $q \in (n/2, n]$ divides $|R(G)|$. Since $|G|_q = q$, the Frattini argument gives $G/R(G) \cong N_G(P_q)/(N_G(P_q) \cap R(G))$, so $|G/R(G)|$ divides $e_G(q) |K_G|$. Pick another prime $q' \in (n/2, n] \setminus \{q\}$. Then $q' \nmid e_G(q)$ (as $e_G(q) \mid q - 1 < 2q'$), and $q' \nmid |K_G|$ (since $K_G$ centralizes $P_q$ and $qq' \notin \omega(A_n)$). Hence $q' \nmid |G/R(G)|$, forcing $q' \mid |R(G)|$; then the solvable group $R(G)$ has a cyclic Hall $\{q, q'\}$-subgroup of order $qq' \notin \omega(A_n)$, contradiction. $\square$

**Lemma 4.2 (Universal dominant simple factor $T_1$, $n \ge 13$).** `[Complete proof — reviewed]`
*For every $n \ge 13$, the socle $N = \operatorname{Soc}(\overline{G}) = T_1 \times \dots \times T_k$ satisfies:*
1. *No prime $q \in (n/2, n]$ divides $|\mathrm{Out}(N)|$, so every $q \in (n/2, n]$ divides $|N|$.*
2. *The prime $p = p(n) \in (n/2, n - 2]$ divides a unique simple factor $T_1 \trianglelefteq \overline{G}$; every prime $q \in (n/2, n]$ divides $|T_1|$; and $|T_2 \times \dots \times T_k| \le |K_G| \le (n - p)!/2$.*
3. *In particular, if $n - p \le 4$, then $|K_G| \le 12 < 60$, so $k = 1$ and $\overline{G}$ is almost simple ($T_1 \trianglelefteq \overline{G} \le \mathrm{Aut}(T_1)$).*

*Proof.* (1) Write $N = \prod_j S_j^{m_j}$ with pairwise non-isomorphic simple $S_j$; then $|\mathrm{Out}(N)| = \prod_j (|\mathrm{Out}(S_j)|^{m_j} \cdot m_j!)$. Suppose $q \in (n/2, n]$ ($q \ge 7$) divides $|\mathrm{Out}(N)|$. If $q \mid m_j!$, then $m_j \ge q > n/2$, so $v_2(|N|) \ge 2m_j > n > v_2(n!/2)$ (since $4 \mid |S_j|$ by Burnside + Feit–Thompson), contradiction. Thus $q \mid |\mathrm{Out}(T)|$ for some factor $T$. Since $|\mathrm{Out}(T)| \in \{1, 2, 4\}$ for alternating and sporadic groups, $T$ is of Lie type over $\mathbb{F}_{r^f}$ with $|\mathrm{Out}(T)| = d f g$ ($g \in \{1, 2, 3, 6\}$, so $q \nmid g$).
- If $q \mid d$: only $A_\ell^\varepsilon(r^f)$ has $d > 4$, with $d = \gcd(\ell + 1, r^f - \varepsilon)$, forcing $\ell \ge q - 1$ and $v_r(|T|) \ge q(q-1)/2 \ge 3q > \frac{3}{2}n > v_r(n!/2)$, contradiction.
- If $q \mid f$ and $r \ge 3$: $v_r(|T|) \ge f \ge q > n/2 > v_r(n!/2)$, contradiction.
- If $q \mid f$ and $r = 2$: for $A_\ell(2^f)$, let $u$ be a Zsigmondy primitive prime divisor of $2^{2q} - 1$; then $u \mid 2^{2f} - 1 \mid |\mathrm{SL}(\ell+1, 2^f)|$, and since $f\ell(\ell+1)/2 \le v_2(n!/2) < n$ implies $\ell + 1 < \sqrt{2n} < 2q + 1 \le u$, we have $u \nmid d = \gcd(\ell+1, 2^f-1)$, so $u \mid |T|$. For all other characteristic-$2$ families, a Zsigmondy primitive prime divisor $u$ of $2^q - 1$ divides $|T|$ (coprime to $d$ in ${}^2A_\ell, {}^2E_6$). In every case $u \equiv 1 \pmod q$ and $u \ge 2q + 1 > n$, contradicting $|T| \mid n!/2$.
(2) Since $|G|_p = p$ and $p \mid |N|$, $p$ divides a unique factor $T_1 \trianglelefteq \overline{G}$. Letting $M \trianglelefteq G$ be the preimage of $T_1$, the Frattini argument gives $\overline{G}/T_1 \cong G/M \cong N_G(P_p)/(N_G(P_p) \cap M)$. Thus $|G : M|$ divides $(p - 1)|K_G|$, which is coprime to every $q \in (n/2, n] \setminus \{p\}$ (as $p - 1 < 2q$ and $pq \notin \omega(A_n)$), forcing $q \mid |T_1|$. Moreover, $N_G(P_p)/K_G$ is solvable, so every non-abelian composition factor of $G/M$ (in particular $T_2, \dots, T_k$) is a composition factor of $K_G$, giving $|T_2 \times \dots \times T_k| \le |K_G|$.
(3) Immediate from $|K_G| \le 4!/2 = 12 < 60$. $\square$

**Lemma 4.3 (Artin–Legendre order ceiling).** `[Complete proof — reviewed]`
*Every finite simple group $T$ of Lie type in characteristic $r$ satisfies $|T| < (|T|_r)^3$. Consequently, if $|T| \mid n!/2$ and $n \ge 11$, then*
$$|T| < 2^{3(n - s_2(n) - 1)} \le 8^{n - 2}.$$

*Proof.* Pairing factors in the standard order formulas across all $16$ Lie-type families (e.g., $(q^{2j}-1)(q^{2j+1}+1) < q^{4j+1}$ in ${}^2A_\ell$, $(q^\ell+1)(q^2-1) < q^{\ell+2}$ in ${}^2D_\ell$) yields $|T| < q^{3N} = (|T|_r)^3$ in every family (and for ${}^2F_4(2)'$, index $2$ smaller). For $n \ge 11$ and any odd prime $r \ge 3$, $r^{v_r(n!/2)} \le 2^{v_2(n!/2)}$: verified directly for all $11 \le n \le 399$, and analytically for $n \ge 34$ via $r^{v_r} < 3^{n/2} \le 2^{n - \lfloor \log_2 n \rfloor - 2} \le 2^{v_2}$. Cubing gives the bound. $\square$

### 4.3 The Merge Theorem and the $[n-4, n-2]$ prime theorem

**Theorem 4.4 (Merge Theorem: $T_1 \cong A_m$ and $R(G) \le K_G$).** `[Complete proof — reviewed]`
*For every $n \ge 31$ and every $n \in \{21, 22, 23, 25, 26, 27, 28, 29\}$, the dominant simple factor $T_1$ of Lemma 4.2 satisfies $T_1 \cong A_m$ with $q_{\max}(n) \le m \le n$, and $R(G) \le K_G$.*

*Proof.* For all listed $n$, $p = p(n) > n/2 + 1$ (for $n \ge 32$, Nagura [Nag52] gives $p \ge \frac{5}{6}(n-2) > n/2 + 1$; for $21 \le n \le 31$, directly checked).
1. *Lower bound on $|T_1| \cdot |R(G)|_2$:* By Lemma 4.1, $p \nmid |R(G)|$. For every odd prime $r \ge 3$, $v_r(n!/2) < n/2 < p - 1$, so by Lemma 3.4(2) $P_p$ centralizes every $r$-chief factor of $R(G)$. By coprime action, $|C_{R(G)}(P_p)| \ge |R(G)|_{\mathrm{odd}}$. Letting $M \trianglelefteq G$ be the preimage of $T_1$, we have $P_p \times C_{R(G)}(P_p) \le N_M(P_p)$, so the Frattini argument gives
   $$|G : M| = \frac{|N_G(P_p)|}{|N_M(P_p)|} \le \frac{p(p-1)|K_G|}{p\, |C_{R(G)}(P_p)|} \le \frac{(p-1)|K_G|}{|R(G)|_{\mathrm{odd}}}.$$
   Substituting $|G| = |T_1| \cdot |R(G)|_2 \cdot |R(G)|_{\mathrm{odd}} \cdot |G : M|$ and $|K_G| \le (n - p)!/2$ yields
   $$|T_1| \cdot |R(G)|_2 \ge \frac{n!}{(p - 1)(n - p)!}. \tag{4.2}$$
2. *Elimination of Lie-type and sporadic $T_1$:* Let $v_2 := v_2(n!/2)$.
   - If $T_1$ is of Lie type in characteristic $2$, Lemma 4.3 and $v_2(|T_1|) + v_2(|R(G)|) \le v_2$ give $|T_1| \cdot |R(G)|_2 < 2^{3 v_2(|T_1|) + v_2(|R(G)|)} \le 2^{3v_2}$ (no $2^n$ loss!).
   - If $T_1$ is of Lie type in odd characteristic $r \ge 3$, Lemma 4.3 gives $|T_1| \cdot |R(G)|_2 < r^{3 v_r(n!/2)} \cdot 2^{v_2} \le 3^{3(n-1)/2} \cdot 2^{n-2} < (10.4)^n$.
   - Direct check for $13 \le n \le 5000$ (independently verified by `claude/general_an_merge_check.py`) shows that the RHS of (4.2) strictly exceeds $\max(2^{3v_2}, \max_{r \ge 3} r^{3v_r}\cdot 2^{v_2})$ for every $n \ge 13$ except $n \in \{13\text{--}20, 24, 30\}$. For $n \ge 800$, Nagura gives $n - p \le n/6 + 2$, whence $\frac{n!}{(p-1)(n-p)!} > (n/e)^n / (n \cdot (n/6 + 2)^{n/6+2}) \gg (10.4)^n$ analytically.
   - For all $26$ sporadic groups, $|T_1| \cdot |R(G)|_2 \le |T_1| \cdot 2^{v_2 - v_2(|T_1|)}$ is exceeded by (4.2) for $n \ge 80$ (as (4.2) $\gg 2^n |M|$) and for all $13 \le n \le 79$ by direct check (0 survivors).
3. *Conclusion:* Hence $T_1 \cong A_m$. By Lemma 4.2(2), $q_{\max}(n) \mid |A_m|$, so $m \ge q_{\max}(n)$. For $n \ge 30$, Nagura [Nag52] ($x \ge 25$) gives $m \ge q_{\max}(n) > \frac{5}{6}n$, so $v_2(|R(G)|) \le (n - m) - s_2(n) + s_2(m) < \frac{n}{6} + \log_2 n + 1 < p - 1$; for $n \in \{21, 22, 23, 25..29\}$, this is verified directly (for $n \in \{21, 22, 23\}$, $n - q_{\max} \le 3$ gives $v_2(|R(G)|) \le 4 < p - 1$, with $v_2 \le 3$ at $n = 22$). Thus $P_p$ also centralizes every $2$-chief factor of $R(G)$, whence $[P_p, R(G)] = 1$, i.e., $R(G) \le K_G$. $\square$

**Theorem 4.5 (The $[n-4, n-2]$ prime theorem).** `[Complete proof — reviewed]`
*For every $n \ge 13$ with $n \notin \{16, 17\}$ such that $[n - 4, n - 2]$ contains a prime $p$ (in particular, all $n \in \{13, 14, 15, 19, 20, 21, 22, 23, 25, 26, 27\}$), we have $G \cong A_n$.*

*Proof.* By Lemma 4.2(3), $k = 1$, so $N = T$ is simple and $\overline{G}$ is almost simple.
- *Step 1 ($R(G) \le K_G$):* Odd chief factors of $R(G)$ are centralized by $P_p$ since $v_r(n!/2) < n/2 < p - 1$. If a $2$-chief factor were not centralized, then $v_2(|R(G)|) \ge p - 1$, leaving $v_2(|\overline{G}|) \le (n - p) - s_2(n) \le 4 - s_2(n)$. If $v_2(|\overline{G}|) \le 1$, then $\overline{G}$ is solvable (Burnside + Feit–Thompson), contradicting Lemma 4.1. Note that $n - p = 4, s_2(n) = 1$ ($n = 2^a \ge 16$) is impossible since $2^a - 4$ is even. The only remaining case is $v_2(|\overline{G}|) = 2$, so $T$ has Sylow $2$-subgroup $C_2^2$; by Gorenstein–Walter [GW65], $T \cong \mathrm{PSL}(2, q')$ ($q'$ odd), which has $t(T) \le 3$. For $n \ge 29$, Ramanujan's $R_4 = 29$ and Lemma 4.2(2) give $t(T) \ge \pi(n) - \pi(n/2) \ge 4$, contradiction (and for $13 \le n \le 28$, the only $n$ with $n - p \le 4$ and $(n-p)-s_2(n) = 2$ is the excluded $n = 17$). Hence $R(G) \le K_G$.
- *Step 2 ($|T|$ lower bound):* Since $P_p \times R(G) \le N_M(P_p)$, Frattini gives $|T| \ge \frac{n!}{(p-1)(n-p)!}$.
- *Step 3 (Elimination of $T \neq A_n$):* Lie-type groups are excluded by Lemma 4.3 ($\frac{n!}{(p-1)(n-p)!} > 2^{3(n-s_2(n)-1)}$ for all target $n \ge 13$, verified analytically for $n \ge 22$ via $\frac{n!}{24(n-3)} > 8^{n-2}$ and directly for $13 \le n < 400$ in `claude/general_an_thm1_check.py`). Sporadic groups are excluded for $n \ge 47$ (LHS $> 2.5 \times 10^{56} > |M|$) and directly for $13 \le n \le 46$ ($0$ hits). Finally, if $T \cong A_m$ with $m < n$, then $m \ge q_{\max}(n) \ge 11$ (Lemma 4.2(2)), so $|\mathrm{Out}(A_m)| = 2$ and $\frac{n}{2} \le \frac{|A_n|}{2|A_m|} \le |R(G)| \le |K_G| \le \frac{(n-p)!}{2}$, forcing $n \le (n-p)!$. For $n - p \le 3$ this gives $n \le 6$ (contradiction); for $n - p = 4$ and $n \le 24$ ($n \neq 16, 17$), the only case not already in $n - p \le 3$ is $n = 23$, which is prime so $q_{\max}(23) = 23 \le m$, impossible. Hence $T \cong A_n$ and $G \cong A_n$. $\square$

### 4.4 Eliminating $T_1 \cong A_m$ ($m < n$): Richert, centralizer decomposition, and Sylvester–Schur

**Lemma 4.6 (One-prime-excluded Richert theorem).** `[Complete proof — reviewed]`
*For every prime $r$ ($r = 2$ or $r$ odd) and every integer $m \ge 28$ (and every $m \ge 16$ when $r = 7$), $m$ can be written as a sum of pairwise distinct odd primes different from $r$.*

*Proof.* Set $S_0 := \{3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37\}$ and list all odd primes $\neq r$ in increasing order as $a_1 < a_2 < \dots$, with $a_k := \max(S_0 \setminus \{r\}) \ge 31$.
1. *Gap bound $a_{j+1} < 2a_j$ ($j \ge k$):* Applying Nagura [Nag52] to $x = a_j + 1 \ge 32$ gives a prime $p' \in [a_j + 1, \frac{6}{5}(a_j + 1)]$. If $p' \neq r$, then $a_{j+1} \le p' < 2a_j$; if $p' = r$, applying Nagura again to $p' + 1$ gives $a_{j+1} \le \frac{36}{25}a_j + \frac{66}{25} < 2a_j$ (as $a_j \ge 31$).
2. *Base intervals (all $12$ cases, verified independently for all $r, m < 3100$ by `claude/general_an_r2a_check.py`):* The subset sums of $S_0 \setminus \{r\}$ cover $[A, B_k]$ with $B_k \ge 148$ and $A = 28$ ($A = 16$ for $r = 7$): specifically $[28,164]$ ($r=3$), $[26,164]$ ($r=5$), $[16,172]$ ($r=7$), $[14,169]$ ($r=11$), $[13,168]$ ($r=13$), $[18,160]$ ($r=17$), $[9,166]$ ($r=19$), $[9,162]$ ($r=23$), $[9,156]$ ($r=29$), $[9,154]$ ($r=31$), $[9,148]$ ($r=37$), and $[9,185]$ ($r \notin S_0$). Thus $B_k - A + 1 \ge 121 \ge 74 \ge 2a_k$.
3. *Induction ($j \ge k$):* With $B_j := B_k + \sum_{i=k+1}^j a_i$, the induction hypothesis ($[A, B_j]$ covered and $B_j - A + 1 \ge 2a_j$) advances to $j + 1$ because $a_{j+1} < 2a_j \le B_j - A + 1$ implies $A + a_{j+1} \le B_j + 1$, so $[A, B_j] \cup [A + a_{j+1}, B_j + a_{j+1}] = [A, B_{j+1}]$ and $B_{j+1} - A + 1 \ge 2a_j + a_{j+1} > 2a_{j+1}$. $\square$

**Lemma 4.7 (Representation-free centralizer decomposition).** `[Complete proof — reviewed]`
*Let $n \ge 13$ and suppose $T_1 \cong A_m$ ($m \ge 8$) and $R(G) \le K_G$ (i.e., $[P_p, R(G)] = 1$). Let $M \trianglelefteq G$ be the preimage of $T_1$, $M^\infty$ the terminal term of the derived series of $M$, and $\widetilde{C} \trianglelefteq G$ the preimage of $C_{\overline{G}}(T_1)$. Then:*
1. *$[M^\infty, R(G)] = 1$, so $M^\infty$ is a perfect central extension of $A_m$ ($M^\infty \cong A_m$ or $2.A_m$, $|Z(M^\infty)| \le 2$ by Schur [Sch11]);*
2. *$[M^\infty, \widetilde{C}] = 1$; and*
3. *with $e := [\overline{G} : T_1 C_{\overline{G}}(T_1)] \in \{1, 2\}$, we have the exact identity $|\widetilde{C}| = \frac{n(n-1)\cdots(m+1)}{e}$.*

*Proof.* (1) Since $M/R(G) \cong A_m$ is perfect and $R(G)$ is solvable, $M^\infty = [M^\infty, M^\infty] \trianglelefteq G$ and $M^\infty/Z \cong A_m$ where $Z := M^\infty \cap R(G)$. Up to conjugacy, $P_p \le M^\infty$, and $P_p \not\le Z$ by Lemma 4.1. Let $1 = R_0 < R_1 < \dots < R_s = R(G)$ be a $G$-chief series of $R(G)$, and $\phi_i : M^\infty \to \mathrm{Aut}(R_i/R_{i-1})$ the conjugation action. Since $[P_p, R(G)] = 1$, $P_p \le \ker(\phi_i)$, so $\ker(\phi_i) Z / Z$ is a non-trivial normal subgroup of $M^\infty/Z \cong A_m$; by simplicity of $A_m$, $\ker(\phi_i) Z = M^\infty$, so $M^\infty/\ker(\phi_i)$ is a quotient of the solvable group $Z$, hence trivial because $M^\infty$ is perfect. Thus $[M^\infty, R_i] \le R_{i-1}$ for all $i$.
Let $A$ be the image of $M^\infty$ in $\mathrm{Aut}(R(G))$, and set $A_j := \{a \in A : [R_i, a] \le R_{i-j}\;\forall i\}$ (with $R_t = 1$ for $t \le 0$), so $A = A_1 \ge A_2 \ge \dots \ge A_s = 1$. For $a \in A_j, b \in A_1$, $[R_i, a, b] \le R_{i-j-1}$ and $[b, R_i, a] \le R_{i-j-1}$, so the Three Subgroups Lemma in $R(G) \rtimes A$ gives $[a, b, R_i] \le R_{i-j-1}$, i.e., $[A_j, A_1] \le A_{j+1}$ (Kaloujnine's stability theorem). Thus $A$ is nilpotent; since $M^\infty$ is perfect, $A = 1$, i.e., $[M^\infty, R(G)] = 1$.
(2) $[T_1, C_{\overline{G}}(T_1)] = 1$ implies $[M^\infty, \widetilde{C}] \le R(G)$. By (1), $[M^\infty, \widetilde{C}, M^\infty] = [\widetilde{C}, M^\infty, M^\infty] = 1$, so the Three Subgroups Lemma gives $[M^\infty, M^\infty, \widetilde{C}] = 1$, i.e., $[M^\infty, \widetilde{C}] = 1$.
(3) Since $T_1 \cap C_{\overline{G}}(T_1) = 1$ and $\overline{G}/(T_1 C_{\overline{G}}(T_1)) \hookrightarrow \mathrm{Out}(A_m) \cong C_2$, we have $|\overline{G}| = e |T_1| |C_{\overline{G}}(T_1)|$ with $e \in \{1, 2\}$; multiplying by $|R(G)|$ gives $|\widetilde{C}| = |G|/(e |T_1|) = n(n-1)\cdots(m+1)/e$. $\square$

**Theorem 4.8 (Completion for $n = 28, 29$ and all $n \ge 31$).** `[Complete proof — reviewed]`
*For $n \in \{28, 29\}$ and every $n \ge 31$, we have $G \cong A_n$.*

*Proof.* By Theorem 4.4, $T_1 \cong A_m$ ($q_{\max}(n) \le m \le n$) and $R(G) \le K_G$. Suppose $m < n$ and set $k := n - m \ge 1$ ($n = 29$ is prime so $m = 29$ immediately). Apply Lemma 4.7.
1. *Choice of prime $r \mid |\widetilde{C}|$:* For $n = 28$, $23 \le m \le 27$ ($k \le 5$), and $\gcd(7, e) = 1$ with $7 \mid 28$ gives $r = 7 > k$ dividing $|\widetilde{C}|$. For $n \ge 31$, $m \ge q_{\max}(n) \ge 31 > n/2$, so $n > 2k$: if $k \ge 2$, Sylvester–Schur's theorem [Erd34] produces a prime $r > k \ge 2$ dividing $n(n-1)\cdots(m+1)$, and $r$ is odd so $r \mid |\widetilde{C}|$; if $k = 1$ and $n \neq 2^a$, an odd prime $r \mid n$ satisfies $r \mid (n/e) = |\widetilde{C}|$; if $k = 1$ and $n = 2^a$ ($a \ge 5$), $|\widetilde{C}| = 2^a/e \ge 16$ is even, so take $r = 2$.
2. *Element-order contradiction:* Pick $y \in \widetilde{C}$ of order $r$. Since $m \ge 31 \ge 28$ (or $m \ge 23 \ge 16$ with $r = 7$ for $n = 28$), Lemma 4.6 writes $m = u_1 + \dots + u_t$ as a sum of distinct odd primes $\neq r$. A product $\bar{x} \in A_m$ of disjoint cycles of lengths $u_1, \dots, u_t$ is an even permutation of odd order $d := \prod u_i$ ($\gcd(d, r) = 1$). Since $|Z(M^\infty)| \le 2$, lifting $\bar{x}$ to $\tilde{x} \in M^\infty$ yields $x \in \{\tilde{x}, \tilde{x}^2\} \le M^\infty$ of exact order $d$. By $[M^\infty, \widetilde{C}] = 1$, $xy \in G$ has order $rd \in \omega(G) \subseteq \omega(A_n)$, realized by some $\sigma \in A_n$. Using $ab \ge a + b$ ($a, b \ge 2$) on composite cycle lengths: if $r$ is odd, $\sigma$ moves at least $r + \sum u_i = r + m > k + m = n$ points; if $r = 2$ ($k = 1, m = n - 1$), $\sigma \in A_n$ must have at least two even-length cycles (being even), moving at least $2 + 2 + \sum u_i = 4 + m = n + 3 > n$ points — contradiction in both cases.
Thus $m = n$, $|T_1| = |A_n| = |G|$, and $G \cong A_n$. $\square$

### 4.5 Remaining small alternating groups ($n \le 12, 16, 17, 18, 24, 30$)

The cases $n \in \{5, 6, 7, 8, 9\}$ have $|A_n| \le 181{,}440$ and are proved in Section 9.1.

**Theorem 4.9 ($A_{10}$, smallest connected-GK alternating group).** `[Complete proof — reviewed]`
*If $G$ admits a divisibility bijection $f_0 : G \to A_{10}$, then $G \cong A_{10}$.*

*Proof.* $|A_{10}| = 1{,}814{,}400 = 2^7 \cdot 3^4 \cdot 5^2 \cdot 7$, with $14, 35 \notin \omega(A_{10})$. Direct cycle counts give $M_2/|A_{10}| = 921{,}375/1{,}814{,}400 = 65/128 < 3/4$, $M_3/|A_{10}| = 1{,}232{,}000/1{,}814{,}400 = 55/81 < 8/9$, $M_5/|A_{10}| = 290{,}304/1{,}814{,}400 = 4/25 < 4/5$, $M_7/|A_{10}| = 259{,}200/1{,}814{,}400 = 1/7 < 6/7$, and $M_6/|A_{10}| = 504{,}000/1{,}814{,}400 = 5/18 < 1/3$ (ruling out $C_6$ quotients via Lemma 3.1). Thus $G/G' \in \{1, C_2, C_3\}$.
- *Non-solvability:* A solvable group of order $|A_{10}|$ has a Hall $\{5, 7\}$-subgroup of order $5^2 \cdot 7 = 175$; by Sylow's theorem it is $P_5 \times C_7$, giving $35 \in \omega(G) \setminus \omega(A_{10})$, contradiction.
- *$G = G'$:* Verified in GAP `PerfectGroups` (Section 9.1; no non-simple perfect group of order $1{,}814{,}400$ admits a divisibility bijection to $A_{10}$).
- *$G/G' \cong C_2$:* Let $M = G'$ ($|M| = 907{,}200$). Lemma 3.3(2) gives $M_2(M)/|M| \le 2(65/128) - 1 = 1/64$. Set $N := \operatorname{Soc}(M/R(M)) = T_1 \times \dots \times T_k$ and $d := |(M/R(M)) : N| \mid |\mathrm{Out}(N)|$; by Lemma 3.1, $M_2(N)/|N| \le d/64$. For $k = 1$, every simple divisor $T$ of $907{,}200$ violates this bound (tightest are $\mathrm{PSL}(2,8)$ with $8/64 > 3/64$ and $\mathrm{PSL}(3,4)$ with $13/64 > 12/64$). For $k \ge 2$, $14 \notin \omega(A_{10})$ forces $7 \nmid |T_i|$, so $T_i \in \{A_5, A_6, \mathrm{PSp}(4,3)\}$, $v_5 = 2$ gives $k = 2$, and even $A_6^2$ has $39/64 > 32/64$. Zero survivors.
- *$G/G' \cong C_3$:* Let $M = G'$ ($|M| = 604{,}800$). Lemma 3.3(2) gives $M_3(M)/|M| \le 3(55/81) - 2 = 1/27$, so $N = \operatorname{Soc}(M/R(M))$ satisfies $M_3(N)/|N| \le d/27$. For $k = 2$, $|N| \mid 604{,}800$ leaves only $A_5^2$ ($5/9 > 8/27$) and $A_5 \times A_6$ ($13/27 > 8/27$). For $k = 1$, among all $9$ simple divisors of $604{,}800$ ($A_5, \mathrm{PSL}(2,7), A_6, \mathrm{PSL}(2,8), A_7, \mathrm{PSU}(3,3)$ [$M_3 = 10/27$], $\mathrm{PSL}(3,4)$ [$M_3 = 1/9 = 3/27,\; |\mathrm{Out}| = 12$], $A_8, J_2$ [$M_3 = 10/27$]), the unique survivor is $T = \mathrm{PSL}(3, 4)$ with $d \in \{3, 6\}$, giving $|R(M)| = 30/d \in \{10, 5\}$. Then $O_5(R(M)) \cong C_5 \trianglelefteq M$ is centralized by an element of order $7$ in $T$ (since $\gcd(7, |\mathrm{Aut}(C_5)|) = \gcd(7, 4) = 1$), yielding $35 \in \omega(M) \setminus \omega(A_{10})$, contradiction. $\square$

**Proposition 4.10 (Unified 4-step proof for $n \in \{11, 12, 17, 18, 24, 30\}$).** `[Complete proof — reviewed]`
*For every $n \in \{11, 12, 17, 18, 24, 30\}$, we have $G \cong A_n$ (zero computation, Vasil'ev-free).*

*Proof.* Each $n$ has an isolated prime $p \in \pi(A_n)$: $p = 11$ ($n = 11, 12$), $p = 17$ ($n = 17, 18$), $p = 23$ ($n = 24$), $p = 29$ ($n = 30$).
1. *Non-solvability & $p \nmid |R(G)|$:* By Lemma 4.1. Since $p$ is isolated in $\Gamma(A_n)$, $C_G(P_p) = P_p$.
2. *$R(G) = 1$:* An element of order $p$ acts fixed-point-freely on every $r$-chief factor of $R(G)$, forcing $\operatorname{ord}_p(r) \mid v_r(|R(G)|)$.
   - $n = 11$ ($p = 11$) and $n = 30$ ($p = 29$): $v_r(|A_n|) < \operatorname{ord}_p(r)$ for every prime $r \neq p$, so $R(G) = 1$ immediately.
   - $n = 12$ ($p = 11$): only $r = 3$ satisfies $v_3 = 5 = \operatorname{ord}_{11}(3)$; if $|R(G)| = 3^5$, then $G/R(G)$ is a non-solvable $3'$-group, whose simple composition factors must be Suzuki groups $\mathrm{Sz}(2^{2m+1})$, none of which divides $|A_{12}| = 2^9 \cdot 3^5 \cdot 5^2 \cdot 7 \cdot 11$ (even $|\mathrm{Sz}(8)|$ has $13 \nmid |A_{12}|$). Thus $R(G) = 1$.
   - $n = 17, 18$ ($p = 17$) and $n = 24$ ($p = 23$): only $r = 2$ has $\operatorname{ord}_p(2) \le v_2(|A_n|)$, leaving $|R(G)| \in \{1, 2^8\}$ ($n = 17, 18$) or $\{1, 2^{11}\}$ ($n = 24$). Taking the auxiliary prime $p' = 13$ ($n = 17, 18$: $|K_G| \le |A_{n-13}| \le 60$, $\operatorname{ord}_{13}(2) = 12 > 8$) or $p' = 19$ ($n = 24$: $|K_G| \le |A_5| = 60$, $\operatorname{ord}_{19}(2) = 18 > 11$), $P_{p'}$ must centralize $R(G)$, giving $|R(G)| \le |K_G| \le 60$, contradicting $2^8 = 256$ and $2^{11} = 2048$. Thus $R(G) = 1$.
3. *Almost-simple structure & cyclic quotient:* Since $R(G) = 1$, $\max_r v_r(|A_n|) < p$, and $p$ is isolated, $\operatorname{Soc}(G) = T$ is a single non-abelian simple group with $p \mid |T|$ and $T \trianglelefteq G \le \mathrm{Aut}(T)$. By Frattini, $G/T \cong N_G(P_p)/N_T(P_p)$ is cyclic of order $d \mid (p - 1)$ with $d \le (p - 1)/2$ (since $e_T(p) \ge 2$ by Burnside's transfer theorem): specifically $d \le 5$ ($n = 11$), $d \in \{1, 2\}$ ($n = 12$, where $d = 5$ is ruled out by $M_5(A_{12})/|A_{12}| \le 3/5 < 4/5$ and Lemma 3.1), $d \in \{1, 2, 4, 8\}$ ($n = 17, 18$), $d \in \{1, 2, 11\}$ ($n = 24$), and $d \in \{1, 2, 4, 7, 14\}$ ($n = 30$).
4. *Exclusion of $T \neq A_n$:* In all six cases, $|T| \ge |A_n|/d_{\max}$ strictly exceeds $\max_r r^{3 v_r(|A_n|)}$ (e.g., for $A_{24}$, $|A_{24}|/11 \approx 2.82 \times 10^{22} > 2^{63}$; for $A_{30}$, $|A_{30}|/14 \approx 9.47 \times 10^{30} > 2^{75}$; similarly for $n \in \{11, 12, 17, 18\}$), eliminating all $16$ Lie-type families by Lemma 4.3. No sporadic group or Tits group has order dividing $|A_n|$ in the interval $[|A_n|/d_{\max}, |A_n|]$, and $T = A_m$ ($m < n$) requires $n \le d_{\max}$, impossible in every case. Hence $G = T \cong A_n$. $\square$

**Proposition 4.11 ($A_{16}$).** `[Complete proof — reviewed]`
*If $G$ admits a divisibility bijection $f_0 : G \to A_{16}$, then $G \cong A_{16}$.*

*Proof (character-orbit proof; an independent Frattini + GAP proof also exists in the team working notes, not included in this release).* Since $\{7, 11, 13\}$ is a $3$-coclique in $\Gamma(A_{16})$ and $26 \notin \omega(A_{16})$, Theorem 3.6 gives $T \trianglelefteq G/R(G) \le \mathrm{Aut}(T)$. Case (3.1) is ruled out: $A_7$ misses $\{11, 13\}$ (violating Theorem 3.6(2)), and for odd $q'$ dividing $|A_{16}|_{\mathrm{odd}} = 3^6 \cdot 5^3 \cdot 7^2 \cdot 11 \cdot 13$, the only $q'$ with $T = \mathrm{PSL}(2, q')$ containing $\ge 2$ of $\{7, 11, 13\}$ and $\pi(T) \subseteq \pi(A_{16})$ are $q' \in \{13, 27\}$, both forcing $77 \mid |R(G)|$ and hence $77 \in \omega(R(G)) \setminus \omega(A_{16})$. Thus (3.2) holds and $13 \mid |T|$.
By (4.1) at $p = 13$, $e_G(13) = 12$ and $|K_G| \le |A_3| = 3$. By Lemma 3.4(2), every odd chief factor of $R(G)$ ($v_r \le 6 < 12$) is centralized by $P_{13}$. If a $2$-chief factor were not centralized, $v_2(|R(G)|) \ge 12$, leaving $v_2(|T|) \le 14 - 12 = 2$, so $T \cong \mathrm{PSL}(2, q')$ ($q'$ odd) by Gorenstein–Walter [GW65], already excluded. Thus $R(G) \le K_G$, so $|R(G)| \in \{1, 3\}$ and $|\mathrm{Aut}(T)| \ge |A_{16}|/3 \approx 3.49 \times 10^{12}$. Checking all simple groups $T$ with $|T| \mid |A_{16}|$, $13 \mid |T|$, $\omega(T) \subseteq \omega(A_{16})$, and $|\mathrm{Aut}(T)| \ge |A_{16}|/3$ (verified in GAP and independently by `claude/a16_lie.py` together with $|E_7|_2 \ge 2^{63}, |E_8|_2 \ge 2^{120}$, and $7, 11 \nmid |{}^2F_4(2)'|$) leaves only $T \cong A_{16}$, whence $R(G) = 1$ and $G \cong A_{16}$. $\square$

---

## 5. Proof of Theorem B (Part I): rank-$1$ and low-rank characteristic-$2$ Lie-type families

Throughout Sections 5–8, $q = 2^f$ ($f \ge 1$), $S$ is a finite simple group of Lie type in characteristic $2$, $G$ admits a divisibility bijection $f_0 : G \to S$, $K := R(G)$ is the solvable radical of $G$, and $\overline{G} := G/K$. For an integer $k \ge 1$ with $k \neq 6$, $r_k$ denotes a Zsigmondy primitive prime divisor of $2^k - 1$ (so $\operatorname{ord}_{r_k}(2) = k$ and $r_k \equiv 1 \pmod k$).

### 5.1 $A_1(2^f) = \mathrm{PSL}(2, 2^f)$ ($f \ge 2$)

**Theorem 5.1.** `[Complete proof — reviewed]`
*For every $f \ge 2$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{PSL}(2, 2^f)$, then $G \cong \mathrm{PSL}(2, 2^f)$.*

*Proof.* Set $q = 2^f \ge 4$. Then $|S| = q(q - 1)(q + 1)$, and $S \setminus \{1\}$ is partitioned into $q + 1$ elementary abelian Sylow $2$-subgroups of order $q$ ($q^2 - 1$ elements), $\frac{q(q+1)}{2}$ cyclic subgroups of order $q - 1$ ($\frac{q(q+1)(q-2)}{2}$ elements), and $\frac{q(q-1)}{2}$ cyclic subgroups of order $q + 1$ ($\frac{q^2(q-1)}{2}$ elements). Thus $4 \notin \omega(S)$ and $2$ is isolated in $\Gamma(S)$.
1. *Perfectness:* $M_2(S)/|S| = 1/q \le 1/4 < 1/2$, while for any odd prime $s \mid (q \mp 1)$, $M_s(S)/|S| < 1/2 < 2/3 \le 1 - 1/s$. By Corollary 3.2, $G = G'$.
2. *No abelian minimal normal subgroup $N \cong C_p^k \trianglelefteq G$:* Since $4 \notin \omega(S)$, a Sylow $2$-subgroup $P_2 \in \mathrm{Syl}_2(G)$ is elementary abelian ($P_2 \cong C_2^f$).
   - If $p = 2$, then $k \le f$, and since $2$ is isolated in $\Gamma(S)$, $C_G(N)$ is a $2$-group, so $(2^{2f} - 1) \mid |G/C_G(N)| \mid |\mathrm{GL}(k, 2)|$. For $f \neq 3$, $r_{2f}$ does not divide $|\mathrm{GL}(k, 2)|$ ($k \le f < 2f$); for $f = 3$, $9 \mid (2^6 - 1)$ does not divide $|\mathrm{GL}(3, 2)| = 168$.
   - If $p$ is odd, then $2 \nmid |C_G(N)|$, so $P_2 \cong C_2^f \hookrightarrow \mathrm{GL}(k, p)$ is simultaneously diagonalizable over $\mathbb{F}_p$ with eigenvalues $\pm 1$, forcing $f \le k$ and hence $3^f \le p^k = |N| \le |S|_p \le 2^f + 1$, impossible for $f \ge 2$.
3. *Simplicity:* If $G$ is not simple, a minimal normal subgroup $N \neq G$ has the form $T^m$ ($T$ non-abelian simple). By Feit–Thompson [FT63] and Burnside, $T$ contains elements of order $2$ and of an odd prime order, so isolation of $2$ forces $m = 1$ and $C_G(T) = 1$, whence $1 \neq G/T \hookrightarrow \mathrm{Out}(T)$ is solvable (Schreier's conjecture), contradicting $G = G'$. By Artin [Art55] / KLST [KLST90], $G \cong \mathrm{PSL}(2, 2^f)$. $\square$

### 5.2 ${}^2B_2(2^{2m+1}) = \mathrm{Sz}(2^{2m+1})$ ($m \ge 1$)

**Theorem 5.2.** `[Complete proof — reviewed]`
*For every $m \ge 1$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{Sz}(2^{2m+1})$, then $G \cong \mathrm{Sz}(2^{2m+1})$.*

*Proof.* Set $q = 2^{2m+1} \ge 8$ and $r_0 = \sqrt{2q} = 2^{m+1}$. Then $|S| = q^2(q - 1)(q - r_0 + 1)(q + r_0 + 1)$ with $3 \nmid |S|$ (so every odd prime divisor satisfies $p \ge 5$), $2$ is isolated in $\Gamma(S)$, and the standard Suzuki partition of $S \setminus \{1\}$ yields $M_2(S)/|S| = (q + 1)/q^2 \le 9/64 < 1/2$, $M_s(S)/|S| < 1/2$ ($s \mid q - 1$), and $M_s(S)/|S| < 1/4$ ($s \mid q \mp r_0 + 1$). By Corollary 3.2, $G = G'$.
Suppose $N \cong C_p^k \trianglelefteq G$ is an abelian minimal normal subgroup.
- If $p = 2$, then $k \le 4m + 2$ and $(2^{4m+2} + 1) \mid |G/C_G(N)| \mid |\mathrm{GL}(k, 2)|$; since $8m + 4 \ge 12 > 6$, $r_{8m+4}$ divides $2^{4m+2} + 1$ but not $|\mathrm{GL}(k, 2)|$, contradiction.
- If $p \ge 5$ is odd, then $P_2 \hookrightarrow \mathrm{GL}(k, p)$ ($|P_2| = q^2$). By the standard $2$-part formula for $|\mathrm{GL}(k, p)|$: for $p \equiv 1 \pmod 4$, $|\mathrm{GL}(k, p)|_2 = (p - 1)_2^k \cdot (k!)_2 < 2^k p^k < p^{3k/2}$ (since $p \ge 5 > 4$); for $p \equiv 3 \pmod 4$, $|\mathrm{GL}(k, p)|_2 = 2^k (p + 1)_2^{\lfloor k/2 \rfloor} (\lfloor k/2 \rfloor !)_2 \le (8(p + 1))^{k/2} < p^{3k/2}$ (since $8(p + 1) < p^3$ for $p \ge 5$). As $p^k = |N| \le |S|_p \le q + r_0 + 1 < 2q$, we obtain $|\mathrm{GL}(k, p)|_2 < (2q)^{3/2} = 2\sqrt{2}\, q^{3/2} \le q^2 = |P_2|$ ($q \ge 8$), contradiction.
The non-abelian minimal normal subgroup step is identical to Theorem 5.1(3), yielding $G \cong \mathrm{Sz}(2^{2m+1})$. $\square$

### 5.3 ${}^2A_2(2^f) = \mathrm{PSU}(3, 2^f)$ ($f \ge 2$)

**Theorem 5.3.** `[Complete proof — reviewed]`
*For every $f \ge 2$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{PSU}(3, 2^f)$, then $G \cong \mathrm{PSU}(3, 2^f)$.*

*Proof.* The case $f = 2$ ($|\mathrm{PSU}(3, 4)| = 62{,}400$) is proved in Section 9.1; assume $f \ge 3$ ($q = 2^f \ge 8$). Set $d := \gcd(3, q + 1) \in \{1, 3\}$ and $M_{\mathrm{out}} := (q^2 - q + 1)/d$; then $|S| = q^3(q + 1)^2(q - 1) M_{\mathrm{out}}$, $\Gamma(S)$ is disconnected with $\pi_1(S) = \pi(2(q^2 - 1))$ and outer component $\pi(M_{\mathrm{out}})$, and $(U - I)^3 = 0 \implies U^4 = I$ in $\mathrm{SU}(3, q)$ (with odd center $d$) gives $8 \notin \omega(S)$.
1. *Perfectness (Condition (A)):* Regular semisimple elements of $\mathrm{SU}(3, q)$ lie in a unique maximal torus of one of three types: $C \cong C_{q+1}^2$ ($|W_C| = 6$, $\mathrm{reg}(C) = (q+1)^2 - 3(q+1) + 2d$), $D \cong C_{q^2-1}$ ($|W_D| = 2$, $\mathrm{reg}(D) \ge q^2 - q - 8$, including $q - 2$ regular elements of order dividing $q - 1$ with eigenvalues $\{\alpha, \alpha^{-1}, 1\}$), and $E \cong C_{q^2-q+1}$ ($|W_E| = 3$, $\mathrm{reg}(E) = q^2 - q + 1 - d$). Each torus type $X$ contributes $\mathrm{reg}(X)/(|W_X|\cdot|X|)$ to the proportion of elements in $\mathrm{SU}(3, q)$, and for any prime $s \nmid d$ the $s'$-proportion is identical in $\mathrm{PSU}(3, q)$ and $\mathrm{SU}(3, q)$.
   - For $s = 2$: all elements of $C, D, E$ have odd order, giving $M_2(S)/|S| \le 17/64 < 1/2$ (for $q \ge 4$).
   - For odd primes $s \mid |S|$ (independent regular-torus proof by Claude Opus 5.5, verified for $2 \le f \le 60$ in `claude/psu3_even_prop5_check.py`):
     - $s \mid (q - 1)$ (incl. $s = 3$ when $d = 1$): $C$ and $E$ are $s'$-groups, giving $s'$-proportion $\ge \frac{\mathrm{reg}(C)}{6(q+1)^2} + \frac{\mathrm{reg}(E)}{3(q^2-q+1)} \ge \frac{252}{650} \approx 0.3877 > \frac{1}{3} \ge \frac{1}{s}$.
     - $s \mid (q + 1)$, $s \ge 5$: $E$ is an $s'$-group, giving proportion $\ge \frac{q^2-q+1-d}{3(q^2-q+1)} \ge \frac{10}{39} > \frac{1}{5} \ge \frac{1}{s}$.
     - $s \mid (q^2 - q + 1)$, $s \neq 3$ (hence $s \ge 7$): $C$ and $D$ are $s'$-groups, giving proportion $> 0.08 + 0.13 = 0.21 > \frac{1}{7} \ge \frac{1}{s}$.
     - $s = 3$ and $d = 3$ ($f \ge 3$ odd): each $3'$-coset $gZ$ in $\mathrm{PSU}(3, q)$ contains a unique $3'$-element of $\mathrm{SU}(3, q)$, so the $3'$-proportion in $\mathrm{PSU}(3, q)$ is $3$ times that in $\mathrm{SU}(3, q)$. Since $v_3(q^2 - q + 1) = 1$, $E$ contributes $\frac{(q^2-q+1)/3 - 1}{3(q^2-q+1)}$ and the $q - 2$ elements of $D$ contribute $\frac{q-2}{2(q^2-1)}$; their sum exceeds $1/9$ (as $3(q - 2)(q^2 - q + 1) > 2(q^2 - 1)$ for all $q \ge 4$), so the $3'$-proportion in $S$ exceeds $1/3$.
   Thus Condition (A) holds and Corollary 3.2 gives $G = G'$.
2. *Reduction to characteristic-$2$ simple quotient $T$:* Apply Lemma 3.5 with $u := r_{6f} \mid M_{\mathrm{out}}$ ($6f \ge 18 > 6$, $u \ge 19$). A non-solvable Frobenius group $G = F \rtimes H$ has $F$ nilpotent with $2 \mid |H|$ and $u \mid |F|$, forcing $|H| \mid (M_{\mathrm{out}} - 1)$, impossible since $|H| > M_{\mathrm{out}}$ (and $2 \nmid |F|$). Thus $G/K \cong T$ is non-abelian simple with $K$ a nilpotent $\pi_1(G)$-group. If $2 \mid |K|$, then $u$ acts fixed-point-freely on a $2$-chief factor of dimension $k \le 3f < 6f = \operatorname{ord}_u(2)$, contradiction. Hence $2 \nmid |K|$, so $|T|_2 = 2^{3f} \ge 512$, $u \mid |T| \mid |S|$, and $8 \notin \omega(T)$. By Proposition 3.8, every non-characteristic-$2$ simple group with $8 \notin \omega(T)$ has $|T|_2 \le 64 < 512$ (except $\mathrm{PSL}(2, p^a)$ which also has $|T|_2 \le 8 < 512$). Thus $T = X_\ell(2^m)$ is of Lie type in characteristic $2$.
3. *Identification via $e_{\max}/N \ge 2$:* From $N m = 3f$ and $u \mid |T|$ ($e_{\max} m \ge 6f$) we get $e_{\max}/N \ge 2$. Checking all characteristic-$2$ Lie-type families leaves only $A_1(2^{3f})$ ($|T| = 2^{3f}(2^{6f}-1) > |S|$), ${}^2B_2(2^{3f/2})$ ($f \ge 6$ even, $3f/2 \ge 9$, so $r_{3f/2} \mid |T|$ does not divide $2^{2f} - 1$ or $2^{3f} + 1$, hence $r_{3f/2} \nmid |S|$), and ${}^2A_2(2^f) = S$. Hence $T \cong S$, $K = 1$, and $G \cong \mathrm{PSU}(3, 2^f)$. $\square$

### 5.4 $A_2(2^f) = \mathrm{PSL}(3, 2^f)$ ($f \ge 3$)

*(The small cases $f = 1$, $\mathrm{PSL}(3, 2) \cong \mathrm{PSL}(2, 7)$, and $f = 2$, $\mathrm{PSL}(3, 4)$, are proved in Sections 9.1–9.2.)*

**Theorem 5.4.** `[Complete proof — reviewed]`
*For every $f \ge 3$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{PSL}(3, 2^f)$, then $G \cong \mathrm{PSL}(3, 2^f)$.*

*Proof.* Set $q = 2^f \ge 8$, $d := \gcd(3, q - 1) \in \{1, 3\}$ ($d = 1$ for $f$ odd, $d = 3$ for $f$ even), and $M := (q^2 + q + 1)/d$ (note $3 \nmid M$). Then $|S| = q^3(q - 1)^2(q + 1) M$, $8 \notin \omega(S)$ (same unipotent bound $(U - I)^3 = 0 \implies U^4 = I$ with odd center $d$), and $\Gamma(S)$ is disconnected with $\pi_1(S) = \pi(2(q^2 - 1))$ and outer component $\pi(M)$ (every $x \in S$ with $|x| \mid M$ has $C_S(x) \cong C_M$). Since $3f \ge 9 > 6$, $r_{3f} \mid M$ exists with $r_{3f} \ge 13$.
1. *Almost-simple quotient:* Apply Williams [Wil81, Thm. A] to the disconnected graph $\Gamma(G) \subseteq \Gamma(S)$ (note $M \ge (q^2 + q + 1)/3 > q + 1$ for all $q \ge 8$). Let $s_1 \mid (q + 1)$ be an odd prime ($|S|_{s_1} = (q + 1)_{s_1} \le q + 1 < M$).
   - *Frobenius $G = F \rtimes H$:* Since $\Gamma(S)$ has two components, $\{\pi(F), \pi(H)\} = \{\pi_1(S), \pi_2(S)\}$. If $|F| = M$, then $|H| = q^3(q-1)^2(q+1) > M - 1$, contradiction; if $|H| = M$, then $M \mid (|O_{s_1}(F)| - 1) < q + 1 < M$, contradiction.
   - *$2$-Frobenius $1 \trianglelefteq A \trianglelefteq B \trianglelefteq G$:* Then $|B/A| = M$ and $|G/B| \mid (M - 1)$. If $f$ is odd ($d = 1$), $M - 1 = q(q + 1)$ is coprime to $q - 1 \ge 7$, so any prime $s_2 \mid (q - 1)$ divides $|A|$ with $|O_{s_2}(A)| \le (q - 1)^2 < q^2 + q + 1 = M$, contradicting $M \mid (|O_{s_2}(A)| - 1)$. If $f$ is even ($d = 3$, $q \ge 16$), $3(M - 1) = (q - 1)(q + 2)$ is coprime to $q + 1$, so $s_1 \mid |A|$ with $|O_{s_1}(A)| \le q + 1 < M$, again contradicting $M \mid (|O_{s_1}(A)| - 1)$.
   Thus $T \trianglelefteq G/K \le \mathrm{Aut}(T)$ with $K$ a nilpotent $\pi_1(G)$-group and $r_{3f} \mid M \mid |T|$.
2. *$2 \nmid |K|$:* If $2 \mid |K|$, then $r_{3f}$ acts fixed-point-freely on a $2$-chief factor of dimension $k \le 3f$, forcing $3f \mid k \implies k = 3f = v_2(|S|)$, contradicting $4 \mid |T|$. Hence $2 \nmid |K|$ and $v_2(|T|) \le 3f \le v_2(|T|) + v_2(|\mathrm{Out}(T)|)$ (with $3f \ge 9$).
3. *Non-characteristic-$2$ simple groups $T$:* Since $8 \notin \omega(T)$, Proposition 3.8 excludes $A_m$ ($m \le 9 < 13 \le r_{3f}$), ${}^2G_2$ ($v_2 = 3 < 9$), $\mathrm{PSp}(4, q')$ ($v_2(|T|\cdot|\mathrm{Out}|) = 7 < 9$), and $\mathrm{PSL}(2, p^a)$ ($|T|_2 \le 8 \implies a_2 \ge 2^{3f-4} \ge 32 \implies |T| > 3^{32} > |S|$ for $f = 3$, and $3^{2^{3f-4}} > 2^{8f} > |S|$ for all $f \ge 3$). For the $26$ sporadic groups (without using the ATLAS $8 \notin \omega$ table): $r_{3f} \le 71$ and $v_2(|T|\cdot|\mathrm{Out}|) \ge 3f$ leave only $f \in \{4, 6\}$ ($f = 4$: $r_{12} = 13,\; v_2 \ge 12$, smallest with $13 \mid |T|$ is $\mathrm{Ru}$ with $|\mathrm{Ru}| > |\mathrm{PSL}(3, 16)|$; $f = 6$: $r_{18} = 19,\; v_2 \ge 18$, the $7$ sporadic groups divisible by $19$ are $J_1, J_3, O'N, HN, Th$ [all $v_2(|T|\cdot|\mathrm{Out}|) \in \{3, 8, 10, 15, 15\} < 18$] and $B, M$ [both $|T| \ge |B| \approx 4.15 \times 10^{33} > |S|$]).
4. *Characteristic-$2$ simple groups $T$:* The Tits group ${}^2F_4(2)'$ ($r_{12} = 13 \implies f = 4$) has $v_3 = 3 > 2 = v_3(|\mathrm{PSL}(3, 16)|)$. For $T = X_\ell(2^m)$, Lemma 3.10 gives $e_{\max} m = 3f$ and $N/e_{\max} \in \{1/2, 1\}$.
   - *Case 4A ($f$ odd):* $e_{\max} \mid 3f$ is odd; among all $10$ families with $N/e_{\max} \in \{1/2, 1\}$, only $A_2$ has odd $e_{\max} = 3$, giving $m = f$ and $T \cong A_2(2^f) = S$.
   - *Case 4B ($f$ even, $d = 3$):* The three families with $N/e_{\max} = 1/2$ ($A_1, {}^2A_2, {}^2B_2$) fail $v_2(|T|\cdot|\mathrm{Out}|) \ge 3f$ (as $Nm = \frac{3}{2}f$ and $v_2(|\mathrm{Out}|) \le 1 + v_2(3f/2) < \frac{3}{2}f$ for $f \ge 4$). Among the seven families with $N/e_{\max} = 1$, ${}^2A_4(2^{3f/10})$ has $r_{6f/5} \nmid |S|$, $A_2(2^f) = S$, and the remaining **five infinite pseudo-counterexample families** (all sharing $v_2 = 3f$ and having every cyclotomic degree dividing $\{f, 2f, 3f\}$) fail exact order divisibility $|T| \mid |S|$ (with $q_0 := 2^{f/2}$ and $r_0 := 2^{f/4}$):
     - $G_2(q_0)$: $|S|/|T| = \frac{q_0^2 + 1}{3} \notin \mathbb{Z}$ ($q_0^2 + 1 \equiv 2 \pmod 3$; divides $|\mathrm{SL}|$ but killed by $d = 3$);
     - $\mathrm{PSU}(4, q_0)$: $|S|/|T| = \frac{q_0^2 + q_0 + 1}{3(q_0 + 1)} \notin \mathbb{Z}$;
     - $\mathrm{Sp}(4, r_0^3)$ ($4 \mid f$, also has $8 \notin \omega$): $|S|/|T| = \frac{(r_0^4 + 1)(r_0^2 + 1)}{3(r_0^4 + r_0^2 + 1)} \notin \mathbb{Z}$;
     - ${}^3D_4(r_0)$ ($4 \mid f$): $|S|/|T| = \frac{(r_0^4 + 1)(r_0^2 + 1)^2}{3(r_0^4 + r_0^2 + 1)} \notin \mathbb{Z}$;
     - ${}^2F_4(r_0)$ ($f \equiv 4 \pmod 8,\; f \ge 12$): $|S|/|T| = \frac{(r_0^4 + 1)(r_0^2 + r_0 + 1)}{3} \notin \mathbb{Z}$ ($r_0 \equiv -1 \pmod 3$, numerator $\equiv 2 \pmod 3$).
   (Independently verified for all $3 \le f \le 24$ by `claude/psl3_2f_check.py`: $0$ non-$S$ survivors.) Hence $T \cong S$, $K = 1$, and $G \cong \mathrm{PSL}(3, 2^f)$. $\square$

### 5.5 $A_3(2^f) = \mathrm{PSL}(4, 2^f)$ ($f \ge 2$)

*(The case $f = 1$, $\mathrm{PSL}(4, 2) \cong A_8$, is covered by Theorem A / Section 9.1. For all $f \ge 2$, $\Gamma(\mathrm{PSL}(4, 2^f))$ is connected.)*

**Theorem 5.5.** `[Complete proof — reviewed]`
*For every $f \ge 2$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{PSL}(4, 2^f)$, then $G \cong \mathrm{PSL}(4, 2^f)$.*

*Proof.* Set $q = 2^f \ge 4$. Since $\gcd(4, q - 1) = 1$, $S = \mathrm{SL}(4, q)$, $|S| = q^6(q^2 - 1)(q^3 - 1)(q^4 - 1)$, and $(U - I)^4 = U^4 - I = 0$ gives $8 \notin \omega(S)$. Take $r_4 := r_{4f} \mid (q^2 + 1)$ and $r_3 := r_{3f} \mid (q^2 + q + 1)$ (for $f = 2$, $r_3 := 7$, $\operatorname{ord}_7(2) = 3$). Their centralizers in $S$ have odd coprime orders $(q^2 + 1)(q + 1)$ and $q^3 - 1$, so $\{2, r_3, r_4\}$ is a $3$-coclique in $\Gamma(S)$.
1. *$2 \nmid |K|$ and $r_3, r_4 \mid |T|$:* Theorem 3.6 gives $T \trianglelefteq G/K \le \mathrm{Aut}(T)$. By Theorem 3.6(2), if $2 \mid |K|$ then $r_3, r_4 \nmid |K|$, contradicting Lemma 3.7 since $\operatorname{lcm}(3f, 4f) = 12f > 6f = v_2(|S|)$ (and for $f = 2$, $\operatorname{lcm}(3, 8) = 24 > 12$). Thus $2 \nmid |K|$ and $|T|_2 \cdot |\mathrm{Out}(T)|_2 \ge 2^{6f} \ge 4096$. In Theorem 3.6(3.1), $A_7$ has $|T|_2 \cdot |\mathrm{Out}|_2 = 16 < 4096$, and odd-characteristic $\mathrm{PSL}(2, p^a)$ has $|T|_2 \le 8$ (by $8 \notin \omega(T)$), forcing $a \ge 2^{6f-4}$ and $|T| > 3^{2^{6f-4}} > |S|$. Hence (3.2) holds and $r_3, r_4 \mid |T|$.
2. *Non-characteristic-$2$ simple groups $T$:* Excluded by Proposition 3.8 ($|T|_2 \cdot |\mathrm{Out}(T)|_2 \le 128 < 4096$; $\mathrm{PSL}(2, p^a)$ already excluded above).
3. *Characteristic-$2$ simple groups $T$:* The Tits group ${}^2F_4(2)'$ has $r_{4f} \ge 17 > 13$ (for $f = 2$, $r_8 = 17$; for $f \ge 3$, $4f \ge 12 \implies r_{4f} \ge 13$ and $r_{3f} \ge 7$ with $v_2(|T|\cdot|\mathrm{Out}|) = 12 < 18$). For $T = X_\ell(2^m)$, $N m \le 6f$ and $4f \mid e m$ ($e \le e_{\max}$) force $e_{\max}/N \ge 2/3$. Among all $13$ families with $e_{\max}/N \ge 2/3$ (including ${}^2A_4$ with $E = \{1, 2, 4, 6, 10\}$ and ${}^2A_5$ with $E = \{1, 2, 3, 4, 6, 10\}$), checking $(r_3, r_4)$ divisibility and $|T| \mid |S|$ (independently confirmed for $2 \le f \le 30$ by `claude/psl4_step4_check.py`) leaves only $A_3(2^f) = S$ and ${}^2D_4(2^{f/2})$ ($f$ even). For ${}^2D_4(2^m) = \Omega^-(8, 2^m)$ ($m \ge 1$), the chain $\Omega^-(8, 2^m) \ge \Omega(7, 2^m) \cong \mathrm{Sp}(6, 2^m) \ge \mathrm{Sp}(6, 2) \ge O^+(6, 2) \cong S_8$ gives $8 \in \omega({}^2D_4(2^m))$, contradicting $8 \notin \omega(T)$. Hence $T \cong S$, $K = 1$, and $G \cong \mathrm{PSL}(4, 2^f)$. $\square$

### 5.6 ${}^2A_3(2^f) = \mathrm{PSU}(4, 2^f)$ ($f \ge 2$)

*(The case $f = 1$, $\mathrm{PSU}(4, 2) \cong \mathrm{PSp}(4, 3)$, is proved in Section 9.1. For all $f \ge 2$, $\Gamma(\mathrm{PSU}(4, 2^f))$ is connected.)*

**Theorem 5.6.** `[Complete proof — reviewed]`
*For every $f \ge 2$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{PSU}(4, 2^f)$, then $G \cong \mathrm{PSU}(4, 2^f)$.*

*Proof.* Set $q = 2^f \ge 4$. Since $\gcd(4, q + 1) = 1$, $S = \mathrm{SU}(4, q) \le \mathrm{SL}(4, q^2)$, $|S| = q^6(q^2 - 1)(q^3 + 1)(q^4 - 1)$, and $8 \notin \omega(S)$. Take $r_4 := r_{4f} \mid (q^2 + 1)$ and $r_6 := r_{6f} \mid (q^2 - q + 1)$ ($6f \ge 12 > 6$). Their centralizers have odd coprime orders $(q - 1)(q^2 + 1)$ and $q^3 + 1$, so $\{2, r_4, r_6\}$ is a $3$-coclique.
1. *$2 \nmid |K|$, $r_4, r_6 \mid |T|$, and exclusion of non-characteristic-$2$ $T$:* Identical to Theorem 5.5, using $\operatorname{lcm}(4f, 6f) = 12f > 6f$ in Lemma 3.7 and Proposition 3.8 ($|T|_2 \cdot |\mathrm{Out}|_2 \ge 2^{6f} \ge 4096 > 128$).
2. *Characteristic-$2$ $T$:* The Tits group has $r_{4f} \ge 17 > 13$ (for $f = 2$; for $f \ge 3$, $v_2(|T|\cdot|\mathrm{Out}|) = 12 < 18$). For $T = X_\ell(2^m)$, $Nm \le 6f$ and $6f \mid e m$ give $e_{\max}/N \ge 1$, immediately eliminating ${}^2D_4$ ($8/12 < 1$) and all higher-rank families. Checking the $10$ families with $e_{\max}/N \ge 1$ (independently verified for $2 \le f \le 30$ by `claude/psu4_step4_filter.py`):
   - $A_1(2^{6f})$, ${}^2A_2(2^{2f})$: $r_{12f} \mid (2^{6f} + 1)$ divides $|T|$ but not $|S|$.
   - ${}^2B_2(2^m)$: $6f \mid 4m \implies m \in \{\frac{3}{2}f, 3f\}$; $m = 3f$ fails via $r_{12f} \nmid |S|$, and $m = \frac{3}{2}f$ ($f \equiv 2 \pmod 4$) fails via $r_4$ ($4f \mid e_4 \cdot \frac{3}{2}f \implies 8 \mid 3e_4$ with $e_4 \in \{1, 4\}$, impossible).
   - *Pseudo-counterexample $A_2(2^{2f}) = \mathrm{PSL}(3, 4^f)$:* $|T|/|S| = \frac{q^2 + q + 1}{3(q + 1)} > 1$ (and $r_{3f} \nmid |S|$ for $f \ge 3$).
   - All remaining families ($C_2, G_2, {}^3D_4, {}^2F_4, {}^2A_4$) fail $r_4$ or $r_6$ divisibility, leaving only ${}^2A_3(2^f) = S$. Hence $K = 1$ and $G \cong \mathrm{PSU}(4, 2^f)$. $\square$

### 5.7 $C_2(2^f) \cong B_2(2^f) = \mathrm{Sp}(4, 2^f)$ ($f \ge 2$)

*(For $f = 1$, $\mathrm{Sp}(4, 2) \cong S_6$ is non-simple with commutator subgroup $A_6$, covered by Theorem A. Note that $\log_2(|S|)/v_2(|S|) \to 2.5 > 12/5$, so Proposition 3.9 does not apply; instead $8 \notin \omega(S)$ provides the replacement.)*

**Theorem 5.7.** `[Complete proof — reviewed]`
*For every $f \ge 2$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{Sp}(4, 2^f)$, then $G \cong \mathrm{Sp}(4, 2^f)$.*

*Proof.* Set $q = 2^f \ge 4$. Then $|S| = q^4(q^2 - 1)(q^4 - 1)$, $S \le \mathrm{SL}(4, q) \implies 8 \notin \omega(S)$, and $\Gamma(S)$ is disconnected with $\pi_1(S) = \pi(2(q^2 - 1))$ and outer component $\pi(q^2 + 1)$ ($r_{4f} \mid (q^2 + 1)$ exists with $r_{4f} \ge 13$).
1. *Almost-simple quotient and $2 \nmid |K|$:* Let $s_1 \mid (q - 1)$ be an odd prime ($|S|_{s_1} = (q - 1)_{s_1}^2 \le (q - 1)^2 < q^2 + 1$). In Williams [Wil81, Thm. A]: a Frobenius group $G = F \rtimes H$ fails via $|F| \mid (q^2 + 1) \implies |H| > |F|$ or $s_1 \mid |F| \implies (q^2 + 1) \mid (|O_{s_1}(F)| - 1) < (q - 1)^2$; a $2$-Frobenius group $G = A \cdot B_0 \cdot C$ has $|C| \mid (q^2 + 1) - 1 = q^2$, so $s_1 \mid |A|$ and again $(q^2 + 1) \mid (|O_{s_1}(A)| - 1) < (q - 1)^2$, contradiction. Thus $T \trianglelefteq G/K \le \mathrm{Aut}(T)$ with $K$ nilpotent and $r_{4f} \mid |T|$. If $2 \mid |K|$, $r_{4f}$ acts fixed-point-freely on a $2$-chief factor of dimension $k \le 4f$, forcing $k = 4f = v_2(|S|)$, contradicting $4 \mid |T|$ (this eliminates Mazurov's spectrum counterexamples $V^k \rtimes \mathrm{Sp}(4, q)$ in two lines). Hence $2 \nmid |K|$ and $v_2(|T|) \le 4f \le v_2(|T|) + v_2(|\mathrm{Out}(T)|)$ ($4f \ge 8$).
2. *Non-characteristic-$2$ $T$:* Since $8 \notin \omega(T)$, Proposition 3.8 rules out $A_m$ ($m \le 9 < 13 \le r_{4f}$), ${}^2G_2$ ($v_2 = 3 < 8$), $\mathrm{PSp}(4, p^a)$ ($v_2(|T|\cdot|\mathrm{Out}|) = 7 < 8$), and $\mathrm{PSL}(2, p^a)$ ($a_2 \ge 2^{4f-4} \ge 16 \implies |T| > 3^{16} > |\mathrm{Sp}(4, 4)|$, and $3^{2^{4f-4}} > 2^{10f} > |S|$ for all $f \ge 2$). For the $26$ sporadic groups (without using the ATLAS $8 \notin \omega$ table): $r_{4f} \le 71$ and $v_2(|T|\cdot|\mathrm{Out}|) \ge 4f$ leave only $f \in \{2, 3, 5, 7, 9, 13\}$:
   - $f = 2$ ($r_8 = 17$, $|S| = 979{,}200$): smallest sporadic with $17 \mid |T|$ is $J_3$ ($|J_3| > 5 \times 10^7 > |S|$);
   - $f = 3$ ($r_{12} = 13$, $|S| = 1{,}056{,}706{,}560 \approx 1.06 \times 10^9$): smallest sporadic with $13 \mid |T|$ and $v_2 \ge 12$ is $\mathrm{Ru}$ ($v_2(\mathrm{Ru}) = 14$, $|\mathrm{Ru}| \approx 1.46 \times 10^{11} > |S|$; next is $\mathrm{Suz}$);
   - $f = 5$ ($r_{20} = 41$, $v_2 \ge 20$) and $f = 7$ ($r_{28} = 29$, $v_2 \ge 28$): only $M$ qualifies (note $29 \nmid |B|$; among $\mathrm{Ru}, \mathrm{Fi}_{24}', J_4, M$, only $M$ has $v_2 \ge 28$), and $|M| > |S|$;
   - $f = 9$ ($r_{36} = 37$, $v_2 \ge 36$) and $f = 13$ ($r_{52} = 53$): no sporadic group qualifies ($37 \nmid |M|$, and the only sporadics divisible by $37$ are $J_4$ [$v_2 = 21$] and $\mathrm{Ly}$ [$v_2 = 8$]; no sporadic group is divisible by $53$).
3. *Characteristic-$2$ $T$:* The Tits group ${}^2F_4(2)'$ ($f = 3$ only) has $v_5 = 2 > 1 = v_5(|\mathrm{Sp}(4, 8)|)$. For $T = X_\ell(2^m)$, Lemma 3.10 gives $e_{\max} m = 4f$ and $N/e_{\max} \in \{1/2, 1\}$. The three families with $N/e_{\max} = 1/2$ ($\mathrm{PSL}(2, q^2)$, $\mathrm{Sz}(q)$, ${}^2A_2(q^{2/3})$) fail $v_2(|T|\cdot|\mathrm{Out}|) \ge 4f$. Among the seven families with $N/e_{\max} = 1$: $A_2, {}^2A_3, {}^2A_4$ have primitive prime divisors outside $E(C_2) \cdot f$; $G_2(2^{2f/3})$ and ${}^2F_4(2^{f/3})$ ($3 \mid f$, $q_0 = 2^{f/3}$) fail divisibility with non-integer ratios $(q_0^4 + q_0^2 + 1)/(q_0^2 + 1)$ and $(q_0^4 + q_0^2 + 1)(q_0^2 + q_0 + 1)/(q_0^2 + 1)$. This leaves $C_2(2^f) = S$ and the **unique non-trivial exact-divisor infinite family** $T = {}^3D_4(2^{f/3})$ ($3 \mid f$, quotient $|S|/|T| = q_0^2 + 1$, e.g., ${}^3D_4(2)$ divides $\mathrm{Sp}(4, 8)$ with index $5$; independently confirmed as the sole non-$S$ survivor for $2 \le f \le 24$ by `claude/sp4_2f_check.py`). However, $G_2(2)' \cong \mathrm{PSU}(3, 3) \le G_2(q_0) \le {}^3D_4(q_0)$; with respect to the Hermitian form on $\mathbb{F}_9^3$ with Gram matrix $\bigl(\begin{smallmatrix}0&1&0\\1&0&0\\0&0&1\end{smallmatrix}\bigr)$ (where $\mathrm{diag}(a, b, c)$ is unitary iff $a b^3 = 1$ and $c^4 = 1$), $\mathrm{diag}(\zeta, \zeta^{-3}, \zeta^2) \in \mathrm{SU}(3, 3)$ (for $\zeta \in \mathbb{F}_9^\times$ of order $8$) projects to an element of order $8$ in $\mathrm{PSU}(3, 3) \le {}^3D_4(q_0)$, contradicting $8 \notin \omega(T)$. Thus $T \cong S$, $K = 1$, and $G \cong \mathrm{Sp}(4, 2^f)$. $\square$

---

## 6. Proof of Theorem B (Part II): arbitrary-rank characteristic-$2$ linear and unitary groups

### 6.1 $A_{n-1}(2^f) = \mathrm{PSL}(n, 2^f)$ ($n \ge 5,\; f \ge 1$)

**Theorem 6.1 (Generic $\mathrm{PSL}(n, 2^f)$).** `[Complete proof — reviewed]`
*For every $n \ge 5$ and $f \ge 1$ with $(n, f) \notin \{(6, 1), (7, 1)\}$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{PSL}(n, 2^f)$, then $G \cong \mathrm{PSL}(n, 2^f)$.*

*Proof.* Set $q = 2^f$, $d := \gcd(n, q - 1)$, $N_S := \binom{n}{2} = \frac{n(n-1)}{2}$. Then $|S| = \frac{1}{d} q^{N_S} \prod_{i=2}^n (q^i - 1) < q^{n^2 - 1} \le (|S|_2)^{12/5}$ (since $\frac{n^2 - 1}{n(n-1)/2} = 2 + \frac{2}{n} \le \frac{12}{5}$ for $n \ge 5$) and $|S|_2 = 2^{N_S f} \ge 2^{10}$. A unipotent $n \times n$ matrix in characteristic $2$ has $(U - I)^n = 0$, so its order divides $2^s$ where $s := \lceil \log_2 n \rceil$; thus $2^{s+1} \notin \omega(S)$ (note $2^{s+1} < 4n$).
1. *3-coclique, $2 \nmid |K|$, and $r_{n-1}, r_n \mid |T|$:* Since $(n, f) \notin \{(6, 1), (7, 1)\}$, both $(n - 1)f \neq 6$ and $nf \neq 6$, so Zsigmondy primes $r_{n-1} := r_{(n-1)f}$ and $r_n := r_{nf}$ exist (with $r_n \ge 11$: specifically $r_5 = 31$ at $(5,1)$, $r_8 = 17$ at $(8,1)$, $r_9 = 73$ at $(9,1)$, and $r_n \ge nf + 1 \ge 11$ for all $nf \ge 10$). Their centralizers in $S$ have odd coprime orders $(q^{n-1} - 1)/d$ and $(q^n - 1)/((q - 1)d)$, so $\{2, r_{n-1}, r_n\}$ is a $3$-coclique. Apply Theorem 3.6: $\operatorname{lcm}((n-1)f, nf) = n(n-1)f = 2N_S f > N_S f = v_2(|S|)$, so Lemma 3.7 forces $2 \nmid |K|$ and $|T|_2 \cdot |\mathrm{Out}(T)|_2 \ge 2^{N_S f} \ge 2^{10}$. In Theorem 3.6(3.1), $A_7$ has $|T|_2 \cdot |\mathrm{Out}|_2 = 16 < 2^{10}$, and odd-characteristic $\mathrm{PSL}(2, p^a)$ has $|T|_2 \le 2^{s+1} < 4n$ (dihedral Sylow $2$-subgroup with $2^{s+1} \notin \omega(T)$), forcing $a \ge 2^{N_S f}/(8n)$ and hence $|T| > 3^a > 2^{(n^2-1)f} > |S|$. Thus (3.2) holds and $r_{n-1}, r_n \mid |T|$.
2. *Non-characteristic-$2$ $T$:* By Proposition 3.9, $|T| \le |S| < (|T|_2 \cdot |\mathrm{Out}(T)|_2)^{12/5}$ with $|T|_2 \cdot |\mathrm{Out}(T)|_2 \ge 2^{10}$ leaves only $T \cong \mathrm{PSU}(4, 3)$ (only possible at $N_S f = 10$, i.e., $(n, f) = (5, 1)$), which is excluded since $r_5 = 31 \nmid |\mathrm{PSU}(4, 3)|$.
3. *Characteristic-$2$ $T$:* The Tits group ${}^2F_4(2)'$ has $v_2(|T|\cdot|\mathrm{Out}|) = 12 \ge N_S f \ge 10$, which forces $(n, f) = (5, 1)$, where $r_5 = 31 \nmid |{}^2F_4(2)'|$. For $T = X_\ell(2^m)$, Lemma 3.10 gives $e_{\max} m = nf$. Since $\gcd(n - 1, n) = 1$ and $r_{(n-1)f} \mid |T|$ gives $(n - 1)f \mid e_{n-1} m$ for some $e_{n-1} \in E(X_\ell)$, setting $k := f / m \in \mathbb{Z}_{\ge 1}$ forces $e_{\max} = kn$, $k(n - 1) \in E(X_\ell)$ (in fact $k(n - 1)$ divides some $e_{n-1} \in E(X_\ell)$ with $e_{n-1} < kn$, hence $e_{n-1} = k(n - 1)$), and $N(X_\ell) \le \binom{n}{2} k$. Checking all characteristic-$2$ Lie-type families (independently verified for $5 \le n \le 15,\; 1 \le f \le 12$ by `claude/psln_step4_filter.py`):
   - $A_\ell$: $e_{\max} = \ell + 1 = kn \implies N = \frac{kn(kn-1)}{2} \le \binom{n}{2}k \implies k = 1$, giving $T \cong A_{n-1}(2^f) = S$.
   - $B_\ell/C_\ell, D_\ell$: $k = 1$ requires the odd integer $n - 1$ (if $n$ even) or $n$ (if $n$ odd) in $E(X_\ell)$ above $e_{\max}/2$, impossible since all degrees $> e_{\max}/2$ are even; $k = 2$ gives $e_{\max} = 2n$, $2(n-1) \in E$, and $N = n^2 > 2\binom{n}{2}$ ($B_n/C_n$) or $N = n(n+1) > 2\binom{n}{2}$ ($D_{n+1}$).
   - ${}^2A_\ell$: $e_{\max}$ is even, so $k = 2$ gives $N \ge \binom{n}{2}\cdot 2$ with $e_{n-1} = 2(n-1) \notin E({}^2A_\ell)$ for the matching $\ell$; higher $k$ violates $N \le \binom{n}{2} k$.
   - Exceptional families: $e_{\max} = kn$ with $k(n - 1) \in E(X_\ell)$ and $n \ge 5$ fails because $e_{\max} - d_2 \ge 2$ and $\frac{e_{\max}}{e_{\max} - d_2} \le \frac{30}{6} = 5$ only hits $E_8$ ($n = 5, k = 6$: $N = 120 > 60 = 6\binom{5}{2}$).
   - **Sole non-$S$ survivor: ${}^2D_n(2^{f/2}) = \Omega^-(2n, 2^{f/2})$ ($f$ even, $q_0 := 2^{f/2}$, $k = 2$):**
     - If $n \ge 5$ is *odd*, $|S|/|T| = \frac{q_0^n - 1}{d(q_0^2 - 1)} \notin \mathbb{Z}$ because $\gcd(q_0 + 1, q_0^n - 1) = 1$.
     - If $n \ge 6$ is *even*, $\mathrm{Sp}(2n - 2, 2) \le \Omega(2n - 1, 2) \le \Omega^-(2n, q_0)$ contains a regular unipotent element with a single Jordan block of size $2n - 2 > 2^s$ (since $2^{s-1} < n \le 2^s$ and $n \ge 6$ even gives $2n - 2 \ge 2^s + 2 > 2^s$), hence of order $2^{s+1} \notin \omega(S)$, contradicting $\omega(T) \subseteq \omega(S)$.
Thus $T \cong S$, $K = 1$, and $G \cong \mathrm{PSL}(n, 2^f)$. $\square$

**Proposition 6.2 (Zsigmondy exceptions $\mathrm{PSL}(6, 2)$ and $\mathrm{PSL}(7, 2)$, Claude Opus 5.5).** `[Complete proof — reviewed]`
*If $G$ admits a divisibility bijection $f_0 : G \to S$ for $S = \mathrm{PSL}(6, 2)$ or $S = \mathrm{PSL}(7, 2)$, then $G \cong S$.*

*Proof.* Set $p := 31$ for $S = \mathrm{PSL}(6, 2)$ ($|S| = 2^{15}\cdot 3^4\cdot 5\cdot 7^2\cdot 31$) and $p := 127$ for $S = \mathrm{PSL}(7, 2)$ ($|S| = 2^{21}\cdot 3^4\cdot 5\cdot 7^2\cdot 31\cdot 127$). Since $\operatorname{ord}_{31}(2) = 5$ and $\operatorname{ord}_{127}(2) = 7$, $C_S(p) \cong C_p$ in both cases, so $p$ is isolated in $\Gamma(S)$ and hence in $\Gamma(G)$.
Observe (*Lemma L*): if $R \neq 1$ is a normal $r$-subgroup of $G$ ($r \neq p$) with $p \nmid |\mathrm{Aut}(R)|$, then an element of order $p$ centralizes $R$, giving $pr \in \omega(G)$, contradiction. This applies to $r = 7$ when $|R| \in \{7, 49\}$ ($|\mathrm{Aut}(R)| \mid 42$ or $2016$, neither divisible by $31$ or $127$) and to $r = 31$ when $|R| = 31$ ($|\mathrm{Aut}(C_{31})| = 30$, not divisible by $127$).
Apply Williams [Wil81, Thm. A]:
- *Frobenius $G = F \rtimes H$:* $\pi(F) = \{p\} \implies |H| \mid (p - 1)$ (too small); $\pi(H) = \{p\} \implies |F|_7 = 49$, contradicting Lemma L.
- *$2$-Frobenius $1 < A < B_1 < G$:* $\pi(B_1/A) = \{p\} \implies |G/B_1| \mid (p - 1)$; for $\mathrm{PSL}(6, 2)$, $7 \nmid 30 \implies |A|_7 = 49$; for $\mathrm{PSL}(7, 2)$, $31 \nmid 126 \implies |A|_{31} = 31$ — both contradict Lemma L.
- *Almost-simple $1 \trianglelefteq K \trianglelefteq H \trianglelefteq G$ ($T = H/K$ simple, $K$ nilpotent, $p \mid |T| \mid |S|$):* Enumerating all simple divisors $T$ of $|S|$ divisible by $p$ (rank and field degree are bounded by $N a \le v_r(|S|) \le 21$; independently enumerated by both `claude/psl62_psl72_T_candidates.py` and Gemini Neon) yields only $T \in \{\mathrm{PSL}(2, 31), \mathrm{PSL}(5, 2), \mathrm{PSL}(6, 2)\}$ for $\mathrm{PSL}(6, 2)$ and $T \in \{\mathrm{PSL}(2, 127), \mathrm{PSL}(7, 2)\}$ for $\mathrm{PSL}(7, 2)$. In all three non-$S$ cases, $|\mathrm{Out}(T)| = 2$ leaves $|K|_7 \in \{7, 49\}$ (for $\mathrm{PSL}(6, 2)$) or $|K|_{31} = 31$ (for $\mathrm{PSL}(7, 2)$), contradicting Lemma L. Hence $T \cong S$ and $G \cong S$. $\square$

### 6.2 ${}^2A_{n-1}(2^f) = \mathrm{PSU}(n, 2^f)$ ($n \ge 5,\; f \ge 1$)

**Theorem 6.3 (Exception-free $\mathrm{PSU}(n, 2^f)$).** `[Complete proof — reviewed]`
*For every $n \ge 5$ and every $f \ge 1$ (with no Zsigmondy exceptions), if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{PSU}(n, 2^f)$, then $G \cong \mathrm{PSU}(n, 2^f)$.*

*Proof.* Set $q = 2^f$, $d := \gcd(n, q + 1)$, $N_S := \binom{n}{2}$. Pairing $(1 - q^{-2k})(1 + q^{-(2k+1)}) < 1$ gives $|S| < q^{n^2 - 1} \le (|S|_2)^{12/5}$ with $|S|_2 = 2^{N_S f} \ge 2^{10}$, and $2^{s+1} \notin \omega(S)$ ($s = \lceil \log_2 n \rceil$).
1. *Exception-free $3$-coclique and $2 \nmid |K|$:* For $j \in \{n - 1, n\}$, the cyclotomic degree $e(j)$ of $\Phi_j(-q)$ in base $2$ is $2jf$ ($j$ odd), $jf$ ($j \equiv 0 \pmod 4$), or $\frac{j}{2}f$ ($j \equiv 2 \pmod 4$). Thus $e(j) = 6$ occurs only at $(n, f) \in \{(6, 2), (7, 2)\}$ ($j = 6$), where $r = 7$ still satisfies $\operatorname{ord}_7(2) = 3$ and $\nu(7) = 6$ (note $(6, 1), (7, 1)$ have $e(6) = 3$, not $6$). Let $r_a, r_b$ be the corresponding primes for $j = n, n - 1$; their centralizers have odd coprime orders $\frac{q^n - (-1)^n}{(q+1)d}$ and $\frac{q^{n-1} - (-1)^{n-1}}{d}$, so $\{2, r_a, r_b\}$ is an exception-free $3$-coclique. In all four residue classes of $n \pmod 4$, $\operatorname{lcm}(e_a, e_b) = n(n - 1)f = 2N_S f > N_S f$ (for $(6, 2), (7, 2)$: $\operatorname{lcm}(3, 20) = 60 > 30$ and $\operatorname{lcm}(3, 28) = 84 > 42$). By Theorem 3.6 and Lemma 3.7 (excluding (3.1) identically to Theorem 6.1), $2 \nmid |K|$ and $r_a, r_b \mid |T|$.
2. *Non-characteristic-$2$ $T$ and Tits group:* By Proposition 3.9, only $\mathrm{PSU}(4, 3)$ ($N_S f = 10$, $(5, 1)$) survives, ruled out by $r_a = r_{10} = 11 \nmid |\mathrm{PSU}(4, 3)|$; likewise ${}^2F_4(2)'$ ($11 \nmid |{}^2F_4(2)'|$).
3. *Characteristic-$2$ $T = X_\ell(2^m)$:* Here $M_S = 2nf$ ($n$ odd) or $2(n - 1)f$ ($n$ even), so $M_S \ge 10 > 6$ and $v_2(|S|)/M_S = \frac{1}{2}\lfloor n/2 \rfloor \in \frac{1}{2}\mathbb{Z}_{\ge 1}$. By Lemma 3.10, $e_{\max} m = M_S$ and $N(X_\ell)/e_{\max}(X_\ell) = \frac{1}{2}\lfloor n/2 \rfloor$ exactly. The second-largest cyclotomic degree of $S$ is $M_2 = 2(n - 2)f$ ($n$ odd) or $2(n - 3)f$ ($n$ even), leaving a forbidden gap $(M_2, M_S)$ (for $n \equiv 0 \pmod 4$, $nf \in E(S) \cdot f$ also sits at $M_S/2$). Checking all characteristic-$2$ families with $N/e_{\max} = \frac{1}{2}\lfloor n/2 \rfloor$ (independently confirmed for $5 \le n \le 12,\; 1 \le f \le 8$ by `claude/psun_step4_filter.py`):
   - $A_\ell$, $B_\ell/C_\ell$, $D_\ell$, ${}^2D_\ell$, and the opposite-parity ${}^2A_{\ell'}$ all either place their second-largest degree $d_2 m$ strictly inside $(M_2, M_S)$ (e.g., $A_{n/2}(2^m)$ and ${}^2D_{n/2+1}(2^m)$) or fail divisibility of $e_{\min} \in \{e_a, e_b\}$ by $e m$ (e.g., $B_{n/2}, C_{n/2}, D_{n/2}$).
   - Exceptional families matching $N/e_{\max} = \frac{1}{2}\lfloor n/2 \rfloor$ (all $9$ family–rank combinations are eliminated analytically by $e_{\max} m = M_S$ and $r_a, r_b$ divisibility, including $E_6(13), E_7(14, 15), E_8(16, 17)$ outside the $n \le 12$ script range):
     - $G_2, {}^3D_4, {}^2F_4$ (ratio $1$, $n = 5$, $M_S = 10f$): $m = 5f/3$ ($G_2$) or $5f/6$ (${}^3D_4, {}^2F_4$), so $4f \mid e m$ fails ($12 \mid 5e$ or $24 \mid 5e$ impossible for $e \le 6, 12$);
     - $F_4$ (ratio $2$, $n = 8, 9$): $m = 7f/6$ ($n = 8$, $8f \mid e \cdot 7f/6 \implies 48 \mid 7e$, impossible) and $m = 3f/2$ ($n = 9$, $8f \mid e \cdot 3f/2 \implies 16 \mid 3e$, impossible);
     - ${}^2E_6$ (ratio $2$, $n = 8, 9$): $m = 7f/9$ ($n = 8$, $8f \mid e \cdot 7f/9 \implies 72 \mid 7e$, impossible) and $m = f$ ($n = 9$, ruled out by $r_{12f} \nmid |\mathrm{PSU}(9, 2^f)|$);
     - $E_6$ (ratio $3$, $n = 12, 13$): $m = 11f/6$ ($n = 12$, $12f \mid e \cdot 11f/6 \implies 72 \mid 11e$, impossible) and $m = 13f/6$ ($n = 13$, $12f \mid e \cdot 13f/6 \implies 72 \mid 13e$, impossible);
     - $E_7$ (ratio $7/2$, $n = 14, 15$): $m = 13f/9$ ($n = 14$, $7f \mid e \cdot 13f/9 \implies 63 \mid 13e$, impossible) and $m = 5f/3$ ($n = 15$, $7f \mid e \cdot 5f/3 \implies 21 \mid 5e$ with $e \le 18$, impossible);
     - $E_8$ (ratio $4$, $n = 16, 17$): $m = f$ ($n = 16$, ruled out by $r_{24f} \nmid |\mathrm{PSU}(16, 2^f)|$) and $m = 17f/15$ ($n = 17$, $16f \mid e \cdot 17f/15 \implies 240 \mid 17e$, impossible).
   Thus $T \cong {}^2A_{n-1}(2^f) = S$, $K = 1$, and $G \cong \mathrm{PSU}(n, 2^f)$. $\square$

---

## 7. Proof of Theorem B (Part III): characteristic-$2$ orthogonal and symplectic groups

### 7.1 ${}^2D_n(2^f) = \Omega^-(2n, 2^f)$ ($n \ge 4$) and $D_n(2^f) = \Omega^+(2n, 2^f)$ (odd $n \ge 5$)

**Theorem 7.1.** `[Complete proof — reviewed]`
*For every $f \ge 1$, if $S = \Omega^-(2n, 2^f)$ ($n \ge 4$) or $S = \Omega^+(2n, 2^f)$ ($n \ge 5$ odd) and $G$ admits a divisibility bijection $f_0 : G \to S$, then $G \cong S$.*

*Proof.* In both families, $|S| = q^{n(n-1)}(q^n \pm 1)\prod_{i=1}^{n-1}(q^{2i} - 1) < q^{2n^2 - n} \le (|S|_2)^{7/3} < (|S|_2)^{12/5}$ (using $(1 - q^{-2})(1 + q^{-n}) < 1$ for $\Omega^-$), $|S|_2 = 2^{n(n-1)f} \ge 2^{12}$ ($\ge 2^{20}$ for $\Omega^+$), and $2^{s+1} \notin \omega(S)$ where $s = \lceil \log_2(2n) \rceil$.
- **Part A ($S = \Omega^-(2n, 2^f)$, $n \ge 4,\; f \ge 1$):**
  1. *3-coclique and $2 \nmid |K|$:* Take $r_a := r_{2nf}$ ($2nf \ge 8 > 6$) and $r_b := r_{2(n-1)f}$ (for the Zsigmondy exception $(n, f) = (4, 1)$, take $r_b := 7$: decomposing the $8$-dimensional minus-type space as $(W_3 \oplus W_3^*) \perp V_2^-$ gives $C_S(7) \cong C_7 \times \Omega^-(2, 2) \cong C_{21}$ of odd order, while $r_a = 17$ is isolated in $\Gamma(\Omega^-(8, 2))$). In all cases, $\{2, r_a, r_b\}$ is a $3$-coclique with $\operatorname{lcm}(e_a, e_b) = 2n(n-1)f = 2 v_2(|S|) > v_2(|S|)$ (for $(4, 1)$: $\operatorname{lcm}(8, 3) = 24 > 12$). Theorem 3.6 and Lemma 3.7 (ruling out (3.1) via $2^{s+1} < 8n$ as in Theorem 6.1) give $2 \nmid |K|$ and $r_a, r_b \mid |T|$.
  2. *Non-characteristic-$2$ $T$ and Tits group:* Since $v_2(|S|) \ge 12 > 10$, Proposition 3.9 eliminates every non-characteristic-$2$ simple group with zero exceptions (even $\mathrm{PSU}(4, 3)$ has $v_2 = 10 < 12$). The Tits group ($v_2 = 12$) is excluded at $(4, 1)$ by $17 \nmid |{}^2F_4(2)'|$.
  3. *Characteristic-$2$ $T = X_\ell(2^m)$:* Here $M_S = 2nf \ge 8$ and $v_2(|S|)/M_S = (n - 1)/2$. Lemma 3.10 forces $e_{\max} m = 2nf$ and $N/e_{\max} = (n - 1)/2$.
     - *Pseudo-counterexample $A_{n-1}(2^{2f}) = \mathrm{PSL}(n, 4^f)$:* $|T|/|S| = \frac{q^n - 1}{d_T(q^2 - 1)} > 1$ for all $n \ge 4,\; q \ge 2$ (as $q^n - 1 > n(q^2 - 1)$), impossible.
     - *Remaining families* (including the exact $3$-parameter near-miss $\mathrm{Sp}(2n - 2, 2^{\frac{n}{n-1}f})$ when $(n - 1) \mid f$): all are eliminated by $e_b \mid e m$ for some $e \in E(X_\ell)$ (for $B_\ell/C_\ell$, $2(n-1)^2 \mid n e$ gives $e > e_{\max}$; for ${}^2A_\ell$ with $L_0$ even, $\frac{2(n-1)(2n-3)}{\gcd(n, 6)} \mid e$ leaves only $n = 6, {}^2A_9$ with $e = 15 \notin E({}^2A_9)$; independently verified for $4 \le n \le 16,\; 1 \le f \le 8$ by `claude/omega_step4_filter.py`). Thus $T \cong {}^2D_n(2^f) = S$ and $G \cong S$.
- **Part B ($S = \Omega^+(2n, 2^f)$, $n \ge 5$ odd, $f \ge 1$):**
  Since $n \ge 5$ is odd, $nf \neq 6$ and $2(n - 1)f \ge 8 > 6$, so $\{2, r_{2(n-1)f}, r_{nf}\}$ is an exception-free $3$-coclique ($|C_S(r_{nf})| = q^n - 1$, $|C_S(r_{2(n-1)f})| = (q^{n-1} + 1)(q + 1)$, odd and coprime) with $\operatorname{lcm} = 2n(n - 1)f = 2 v_2(|S|) > v_2(|S|) \ge 20$. Steps 1–2 follow identically via Lemma 3.7 and Proposition 3.9. In Step 3, Lemma 3.10 gives $e_{\max} m = 2(n - 1)f$ and $N/e_{\max} = n/2$; all non-$D_n$ families are eliminated by the forbidden gap $(2(n-2)f, 2(n-1)f)$ (for $A_n, {}^2D_{n+1}, {}^2A_{2n}$) or by $r_{nf}$ (including $E_7$ at $n = 7$, where $21 \mid e \le 18$ is impossible; independently verified for $5 \le n \le 17$ odd, $1 \le f \le 8$ by `claude/omega_step4_filter.py`). Thus $T \cong D_n(2^f) = S$ and $G \cong S$. $\square$

### 7.2 $D_n(2^f) = \Omega^+(2n, 2^f)$ (even $n \ge 4,\; f \ge 1$)

*(When $n$ is even, $\operatorname{lcm}((n-1)f, 2(n-1)f) = 2(n-1)f < n(n-1)f$, so Lemma 3.7 does not exclude $2 \mid |K|$; we resolve the $2 \mid |K|$ branch using Feit–Tits [Lemma 3.11] and the odd-characteristic bound [Lemma 3.12].)*

**Theorem 7.2.** `[Complete proof — reviewed]`
*For every even $n \ge 4$ and every $f \ge 1$, if $G$ admits a divisibility bijection $f_0 : G \to \Omega^+(2n, 2^f)$, then $G \cong \Omega^+(2n, 2^f)$.*

*Proof.*
- **Case 0: $(n, f) = (4, 1)$, $S = \Omega^+(8, 2)$ ($|S| = 2^{12}\cdot 3^5\cdot 5^2\cdot 7$).**
  Here $p = 7$ is isolated in $\Gamma(S)$ ($|C_S(7)| = 7$). Applying Williams [Wil81, Thm. A]: Frobenius ($7 \mid |F| \implies F = C_7$, too small; $7 \mid |H| \implies H = C_7$ since every subgroup of order $pq$ of a Frobenius complement is cyclic, then $7 \nmid |\mathrm{GL}(2, 5)| = 480$) and $2$-Frobenius ($7 \mid |A|$ impossible; $7 \mid |C|$ requires $r \equiv 1 \pmod 7$ in $\{2,3,5,7\}$; $7 \mid |B_0| \implies 5^2 \mid |A|$, contradiction) are impossible. Thus $T \trianglelefteq G/K \le \mathrm{Aut}(T)$ with $K$ nilpotent and $7 \mid |T|$. Since $7 \nmid |\mathrm{GL}(2, 5)|$ and $\operatorname{ord}_7(3) = 6 > 5$, $O_5(K) = O_3(K) = 1$, so $K$ is a $2$-group and $3^5 \cdot 5^2 \cdot 7 \mid |T| \cdot |\mathrm{Out}(T)|$. Among the $11$ finite simple $\{2,3,5,7\}$-groups dividing $|S|$ with $7 \mid |T|$ ($\mathrm{PSL}(2,7), \mathrm{PSL}(2,8), \mathrm{PSL}(3,4), \mathrm{PSU}(3,3), \mathrm{PSp}(6,2), \Omega^+(8,2), A_7, A_8, A_9, A_{10}, J_2$), only $T = \Omega^+(8, 2)$ satisfies $3^5 \cdot 5^2 \mid |T| \cdot |\mathrm{Out}(T)|$. Thus $G \cong \Omega^+(8, 2)$.

Now assume $(n, f) \neq (4, 1)$ (so $|S|_2 = 2^{n(n-1)f} \ge 2^{24}$). Set $r_a := r_{2(n-1)f}$ ($2(n-1)f \ge 10 > 6$, $r_a \ge 11$) and $r_b := r_{(n-1)f}$ (for $(4, 2)$, $r_b := 7$). Because $n - 1$ is odd, $C_S(r_a) \cong C_{q^{n-1}+1} \times C_{q+1}$ and $C_S(r_b) \cong C_{q^{n-1}-1} \times C_{q-1}$ have odd **disjoint** prime sets:
$$\pi(C_S(r_a)) \cap \pi(C_S(r_b)) = \emptyset. \tag{7.1}$$
In particular $\{2, r_a, r_b\}$ is a $3$-coclique, so Theorem 3.6 gives $T \trianglelefteq G/K \le \mathrm{Aut}(T)$.

- **Branch 1: $2 \nmid |K|$.**
  Proposition 3.9 and Theorem 3.6(3.2) leave only characteristic-$2$ Lie-type $T = X_\ell(2^m)$ with $r_a, r_b \mid |T|$. By Lemma 3.10, $e_{\max} m = 2(n - 1)f$ and $N/e_{\max} = n/2 \in \mathbb{Z}_{\ge 2}$ (including $D_4$ triality, as $|\mathrm{Out}(D_4(2^m))|_2 = 2m_2$). All classical non-$D_n$ families ($A_n, B_n/C_n, {}^2D_{n+1}, {}^2A_{2n}, {}^2A_{2n-1}$) are ruled out by the forbidden gap $(2(n-2)f, 2(n-1)f)$. Among exceptional families: $F_4(2^{f/2})$ ($n = 4$, $f$ even, $q_0 = 2^{f/2}$) has non-integer order ratio $\frac{|\Omega^+(8, q_0^2)|}{|F_4(q_0)|} = \frac{(q_0^4 + 1)(q_0^2 + 1)^2}{q_0^4 + q_0^2 + 1} \notin \mathbb{Z}$, while ${}^2E_6$ ($n = 4$), $E_6$ ($n = 6$), and $E_8$ ($n = 8$) have non-integer multiples of $f$ in $E(X_\ell) \cdot m$ (independently verified by `claude/omegaplus_even_2notK_filter.py`). Thus $T \cong S$ and $G \cong S$.

- **Branch 2: $2 \mid |K|$ (provenance note: Feit–Tits primary PDF verified by Gemini Neon; Case C sporadic scan by Gemini Neon; Case D 29-pair scan independently verified by Claude Opus 5.5).**
  By Theorem 3.6(2) on $\{2, r_a, r_b\}$, $r_a, r_b \mid |T|$. Since $r_a$ acts fixed-point-freely on every $2$-chief factor of $K$, $2(n - 1)f \mid v_2(|K|)$, so $v_2(|K|) = 2c(n - 1)f$ for some integer $c \in \{1, \dots, \frac{n}{2} - 1\}$; set $B := (n - 2)(n - 1)f \ge 12$. By (7.1), for every prime $r \mid |K|$ at least one $u \in \{r_a, r_b\}$ satisfies $ur \notin \omega(S)$, and since $v_r(|S|) < 1.27 n^2 f < 2^{(n-1)f}$ (with $v_3(\Omega^+(12, 2)) = 8 < 32$), Lemma 3.11 gives **$d \ge R_r(T)$** for every $r$-chief factor of $K$ (including $r = 2$, hence $R_2(T) \le B$). Also $\Theta := \{r_{2jf} : \frac{n}{2} \le j \le n - 1\}$ (omitting $2jf = 6$ at $(6, 1)$) forms a coclique with $r_b$, so at most one prime in $\Theta \setminus \{r_a\}$ divides $|K| \cdot |\overline{G}/T|$.
  - *Case A (characteristic-$2$ $T$ and Tits group):* ${}^2F_4(2)'$ ($r_a = 13 \implies (4, 2)$) fails $7 \nmid |T|$. For $T = X_\ell(2^m)$, Lemma 3.10 gives $e_{\max} m = 2(n - 1)f$ and $N/e_{\max} = k := \frac{n}{2} - c \in \{1, \dots, \frac{n}{2} - 1\}$.
    - At $n = 4$ ($k = 1$, $f \ge 2$): the boss pseudo-counterexample $A_2(4^f) = \mathrm{PSL}(3, 4^f)$ forces $r_{4f} \mid |K|$ with $v_{r_{4f}}(|K|) < 4f < 4^{2f} - 1 \le R_{r_{4f}}(\mathrm{PSL}(3, 4^f))$ (Lemma 3.11 + [KL90, Thm. 5.3.9]); ${}^2A_3(2^f)$ misses $r_b$; ${}^2A_4(2^{3f/5})$ has $6m = \frac{18}{5}f \notin E(D_4)\cdot f$; and $C_2(2^{3f/2}), G_2(2^f), {}^3D_4(2^{f/2}), {}^2F_4(2^{f/2})$ all force $r_{4f} \mid |K|$ with $v_{r_{4f}}(|K|) < 2f < R_{r_{4f}}(T)$.
    - At $n \ge 6$: $A_{n-2}(4^f) = \mathrm{PSL}(n - 1, 4^f)$ ($c = 1$) forces $r_{nf} \mid |K|$ (or $7 \mid |K|$ at $(6, 1)$), contradicting $R_{r_{nf}}(T) \ge 4^{(n-2)f} - 1 > nf$. Every other family either violates the $\Theta$-count $\#\{e \in E(X_\ell) : e > e_{\max}/2\} \ge \frac{n}{2} - 1$ (or $\ge 1$ at $(6, 1)$), places some $em$ outside $2\mathbb{Z} f$, or misses $r_b$ (including the near-misses $\Omega^-(2n - 2, 2^f)$ and $\mathrm{PSU}(8, 2^f)$ at $n = 8$).
  - *Case B ($T \cong A_m$):* $2r_a, 2r_b \notin \omega(S)$ forces $m \le \min(r_a, r_b) + 3$, whence $|r_a - r_b| \le 3$, contradicting $|13 - 7| = 6$ at $(4, 2)$ and $(n - 1)f \mid (r_a - r_b) \implies |r_a - r_b| \ge 5$ otherwise.
  - *Case C ($T$ sporadic):* $r_a \le 71 \implies (n - 1)f \le 35$; exhaustive check (`gemini/omegaplus_even_round2_check.py`) gives $0$ survivors.
  - *Case D ($T = X_\ell(p^a)$, $p$ odd):* By Lemma 3.11 ($r = 2$) and $r_a \mid |T|$ ($r_a \ge 11$), $(n - 1)f \le \ell(T) \le B$. By LTE, every prime $r \ge 5$ satisfies $v_r(|S|) < (n - 1)f$, and for $f \ge 2,\; (n, f) \neq (4, 3)$ we also have $v_3(|S|) < (n - 1)f$. Hence by Lemma 3.11 no prime $r \notin \{2, 3, p\}$ (and $r \neq 3$ when $f \ge 2, (n, f) \neq (4, 3)$) divides $|K|$, giving $|S|_{\{2, 3, p\}'} \mid |T| \cdot |\mathrm{Out}(T)|$. Comparing Lemma 3.12's $\log_2(|T|\cdot|\mathrm{Out}(T)|) \le U(B, p) = O((\log(n^2 f))^2)$ against $\log_2(|S|_{\{2, 3, p\}'}) \ge n^2 f - 1 - (2nf + n) - \mathbf{1}_{f=1 \text{ or } (4,3)} n(\frac{3}{2} + \log_3 f)\log_2 3$ eliminates all pairs except the $8$ small pairs $(4,2)\text{–}(4,5), (6,1), (6,2), (8,1), (10,1)$, which have $0$ survivors (independently verified across all $29$ pairs with $n \le 12, f \le 6$ by `claude/omegaplus_even_caseD_check.py`). $\square$

### 7.3 $C_n(2^f) \cong B_n(2^f) = \mathrm{Sp}(2n, 2^f)$ ($n \ge 3,\; f \ge 1$)

**Theorem 7.3.** `[Complete proof — reviewed]`
*For every $n \ge 3$ and every $f \ge 1$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{Sp}(2n, 2^f)$, then $G \cong \mathrm{Sp}(2n, 2^f)$.*

*Proof.*
- **Case 0: $(n, f) = (3, 1)$, $S = \mathrm{Sp}(6, 2)$ ($|S| = 2^9 \cdot 3^4 \cdot 5 \cdot 7$).**
  Here $p = 7$ is isolated in $\Gamma(S)$ ($|C_S(7)| = 7$). Exactly as in Theorem 7.2 Case 0, Williams [Wil81, Thm. A] rules out Frobenius and $2$-Frobenius groups (via $7 \nmid |\mathrm{Aut}(C_5)| = 4$) and forces $O_5(K) = O_3(K) = 1$, leaving $K = O_2(K)$ and $3^4 \cdot 5 \cdot 7 \mid |T| \cdot |\mathrm{Out}(T)|$. Among the $8$ simple $\{2, 3, 5, 7\}$-groups dividing $|S|$ with $7 \mid |T|$ ($\mathrm{PSL}(2,7), \mathrm{PSL}(2,8), \mathrm{PSL}(3,4), \mathrm{PSU}(3,3), \mathrm{Sp}(6,2), A_7, A_8, A_9$; note $J_2$ has $v_5 = 2 > 1$), only $A_9$ ($|S|/|A_9| = 8$) and $\mathrm{Sp}(6, 2)$ satisfy $3^4 \mid |T| \cdot |\mathrm{Out}(T)|$. If $T = A_9$, then $|K| \in \{4, 8\}$, contradicting $A_9 \not\hookrightarrow \mathrm{GL}(3, 2)$ and $7 \nmid |\mathrm{GL}(2, 2)| = 6$. Thus $G \cong \mathrm{Sp}(6, 2)$.

Now assume $(n, f) \neq (3, 1)$ (so $|S| = q^{n^2}\prod_{i=1}^n (q^{2i} - 1) < (|S|_2)^{7/3} < (|S|_2)^{12/5}$, $|S|_2 = 2^{n^2 f} \ge 2^{16}$, $2^{s+1} \notin \omega(S)$ with $s = \lceil \log_2(2n) \rceil$). Set $r_a := r_{2nf}$ ($2nf \ge 8 > 6$, $r_a \ge 11$). Since $C_S(r_a) \cong C_{q^n + 1}$ (odd, with no extra direct factor), $2r_a \notin \omega(S)$, so $t(2, G) \ge t(2, S) \ge 2$. Moreover $t(S) \ge 3$: for $n$ odd, $\{2, r_a, r_b\}$ with $r_b := r_{nf}$ ($r_b := 7$ at $(3, 2)$) is a $3$-coclique with $\pi(C_S(r_a)) \cap \pi(C_S(r_b)) = \emptyset$; for $n$ even, $\Theta := \{r_{2jf} : \frac{n}{2} \le j \le n\}$ (size $\frac{n}{2} + 1 \ge 3$; at $(4, 1)$, $\{5, 7, 17\}$) is a coclique. Thus Theorem 3.6 gives $T \trianglelefteq G/K \le \mathrm{Aut}(T)$.

- **Step 1 (Unconditional $r_a \mid |T|$):**
  We show $r_a \mid |T|$ (and $r_b \mid |T|$ for $n$ odd) in both $2 \nmid |K|$ and $2 \mid |K|$ branches. By Theorem 3.6(3), only exception (3.1) ($T \cong A_7$ or $\mathrm{PSL}(2, q')$, $q'$ odd) with $r_a \nmid |T|$ needs checking:
  - For $n$ odd: if $2 \mid |K|$, Theorem 3.6(2) on $\{2, r_a, r_b\}$ gives $r_a, r_b \mid |T|$; if $2 \nmid |K|$, $A_7$ and $\mathrm{PSL}(2, q')$ fail via $|T|_2 \cdot |\mathrm{Out}|_2 \ge 2^{16}$ and $2^{s+1} < 8n$ as in Theorem 6.1.
  - For $n$ even: at $(4, 1)$, $r_a = 17$ is isolated in $\Gamma(\mathrm{Sp}(8, 2))$, so Williams [Wil81, Thm. A] gives $17 \mid |T|$. For $(n, f) \neq (4, 1)$, Theorem 3.6(2) on $\Theta$ gives $r' := r_{2(n-1)f} \mid |T|$, so $q' \ge r' \ge 13$ (excluding $A_7$ and ensuring $\mathrm{PSL}(2, q')$ is not of characteristic $2$). If $r_a \mid |K|$, then $r' r_a \notin \omega(S)$ and Feit–Tits [FT78, Thm. (II) & Prop. 4.1] on an $r_a$-chief factor yield $v_{r_a}(|S|) \ge \frac{q'-1}{2} \ge (n - 1)f$, contradicting $v_{r_a}(|S|) = v_{r_a}(q^n + 1) < (n - 1)f$. If $r_a \mid |\overline{G}/T|$, then $r_a \mid a$ in $T = \mathrm{PSL}(2, p^a)$, so $a \ge 2nf + 1 > v_p(|S|)$ (by LTE, $v_p(|S|) \le \max(n(\frac{3}{2} + \log_3 f),\, 0.86nf + 0.25n) < 2nf + 1$), contradiction.

- **Branch 1: $2 \nmid |K|$.**
  By Proposition 3.9 ($|S|_2 \ge 2^{16} > 2^{10}$), $T = X_\ell(2^m)$ is of Lie type in characteristic $2$. By Lemma 3.10, $e_{\max} m = 2nf$ and $N/e_{\max} = n/2$. Every non-$C_n$ classical family ($A_n, D_n$ [for all $n \ge 4$, both parities], ${}^2D_{n+1}, {}^2A_{2n}, {}^2A_{2n-1}$) and every exceptional family ($F_4, {}^2E_6, E_6, E_7, E_8$) either places its second-largest degree in the forbidden gap $(2(n-1)f, 2nf)$ or produces a degree outside $E(C_n) \cdot f$. Thus $T \cong S$ and $G \cong S$.

- **Branch 2: $2 \mid |K|$ (provenance note: Feit–Tits primary PDF verified by Gemini Neon; sporadic and even-$n$ alternating scans by Gemini Neon; Case A key claim and Case D 25-pair scan independently verified by Claude Opus 5.5 in `claude/sp_2f_check.py`).**
  Since $C_S(r_a) \cong C_{q^n + 1}$, every prime $r \mid |K|$ with $r \nmid (q^n + 1)$ (including $r = 2$; and every $r \mid |K|$ when $n$ is odd) satisfies $r_a r \notin \omega(S)$ (or $r_b r \notin \omega(S)$). Since $v_r(|S|) < 1.33 n^2 f < 2^{nf}$ (directly checked for $(4,1), (5,1), (6,1), (3,2)$), Lemma 3.11 gives **$d \ge R_r(T)$** for every such $r$-chief factor. Moreover $2nf \mid v_2(|K|)$, so $v_2(|K|) = 2cnf$ ($1 \le c \le \lfloor (n-1)/2 \rfloor$) and $R_2(T) \le B := n(n - 2)f$ ($n$ even) or $n(n - 1)f$ ($n$ odd). (This immediately eliminates the pseudo-counterexamples $\Omega^-(2n, 2^f)$ and $\mathrm{PSL}(n, 4^f)$, both of which have $v_2(|S|/|T|) = nf < 2nf$.)
  - *Case A (characteristic-$2$ $T$ and Tits group):* ${}^2F_4(2)'$ ($r_a = 13 \implies (3, 2)$ or $(6, 1)$) forces $17 \mid |K|$ with $v_{17}(|S|) \le 1 < 26 = R_{17}({}^2F_4(2)')$. For $T = X_\ell(2^m)$ with $e_{\max} m = 2nf$ and $N/e_{\max} = \frac{n}{2} - c \le \frac{n - 2}{2}$, we claim that $r' := r_{2(n-1)f}$ (and $r' := 7$ at $(4, 1)$) does **not** divide $|T| \cdot |\mathrm{Out}(T)|$ (independently confirmed for $3 \le n \le 20,\; 1 \le f \le 8$ by `claude/sp_2f_check.py`): if $r' \mid |T|$, then $e_{\max} = tn$ and $e = t(n - 1) \in E(X_\ell)$ with $e_{\max} - e = t$, which fails across every family ($A_\ell$ has $e_{\max} \le n - 1$; $C_\ell, D_\ell, {}^2D_\ell$ force $t = 1$ with odd $n - 1 \notin E$; ${}^2A_\ell$ has $e_{\max} - d_2 = 4 > t$ for $\ell \ge 4$, and ${}^2A_3, {}^2A_2$ miss $e = 5, 4$; exceptional families violate $N/e_{\max}$ or $e_{\max} - d_2 \ge 4$; at $(4, 1)$ the only candidate is the subfield boss $\mathrm{Sp}(4, 4) \le \mathrm{Sp}(8, 2)$, which misses $r' = 7$). Since $\gcd(q^n + 1, q^{n-1} + 1) = 1$, $r' \nmid (q^n + 1)$ and $r' \mid |K|$, so Lemma 3.11 gives $R_{r'}(T) \le v_{r'}(|S|) < (n - 1)f$ ($1$ at $(4, 1)$), contradicting Landazuri–Seitz [LS74] / Seitz–Zalesskii [SZ93] ($R_{r'}(T) \ge 2^{\frac{2}{3}nf} - 1 > (n - 1)f$ across all families, e.g., $R_7(\mathrm{Sp}(4, 4)) = 18 > 1$).
  - *Case B ($T \cong A_m$):* For $n$ odd, $|r_a - r_b| \le 3$ fails in $4$ lines as in Theorem 7.2 Case B. For $n$ even, $r_a \le m \le r_a + 3$ and $2^{s+1} \notin \omega(S) \implies m < 8n$ (hence $f \le 3$), while $R_r(A_m) \ge m - 2 \ge 2nf - 1 > v_r(|S|)$ for all odd $r$, forcing $|S|_{\{2\} \cup \pi(q^n + 1)'} \mid (m!/2)$; this fails analytically for $n \ge 142$ and by exhaustive check for $4 \le n \le 140$ even, $f \le 3$ (`gemini/sp_2f_round1_check.py`).
  - *Case C ($T$ sporadic):* $nf \le 35$ leaves only $(6, 1), T = \mathrm{Suz}$, eliminated by $31 \mid |K|$ ($31 \nmid 2^6 + 1 = 65$) and $v_{31}(|S|) = 1 < 12 = R_{31}(\mathrm{Suz})$.
  - *Case D ($T = X_\ell(p^a)$, $p$ odd):* By Lemma 3.11 and $r_a \mid |T|$, $nf \le \ell(T) \le B$. Since $v_r(|S|) < nf$ for all $r \ge 5$ (and $r = 3$ for $f \ge 2$), $K$ is a $\{2, 3, p\}$-group ($n$ odd) or $\{2, 3, p\} \cup \pi(q^n + 1)$-group ($n$ even; $3$ omitted for $f \ge 2$). Comparing Lemma 3.12's $U(B, p)$ against $\log_2(|S|_{\mathrm{rem}})$ (using $\log_2(|S|_{\pi(q^n+1)}) \le \sum_{m \mid n,\; m\text{ odd}} (nf + m + \log_2 m!)$ for $n$ even) eliminates all $(n, f)$ except $25$ small pairs, all yielding $0$ survivors in both `gemini/sp_2f_round1_check.py` and `claude/sp_2f_check.py`. $\square$

---

## 8. Proof of Theorem B (Part IV): characteristic-$2$ exceptional Lie-type families and the Tits group

Throughout this section, $q = 2^f$, $E(S) := \{k \ge 1 : \Phi_k(q) \mid |S|\}$, $N := v_q(|S|)$, and $e_{\max} := \max E(S)$. The $2$-non-adjacent prime sets $R_k(q)$ (primitive prime divisors of $q^k - 1$) and $t(2, S)$ are given by Vasil'ev–Vdovin [VV05, Prop. 3.2, Prop. 3.3, Table 5] (`arXiv:math/0506294v2`, verified in primary source by Claude Opus 5.5):

| Family $S$ | Range | $N$ | $e_{\max}$ | $N/e_{\max}$ | $\dim/N$ | $2$-non-adj. $R_k(q)$ | $t(2, S)$ | $(e_1, e_2)$ and $\operatorname{lcm}$ |
|---|---|---|---|---|---|---|---|---|
| $G_2(q)$ | $f \ge 2$ | $6$ | $6$ | $1$ | $7/3$ | $R_3, R_6$ | $3$ | $e_1 = 6 = N$ |
| ${}^3D_4(q)$ | $f \ge 1$ | $12$ | $12$ | $1$ | $7/3$ | $R_{12}$ | $2$ | $e_1 = 12 = N$ |
| ${}^2F_4(q)$ | $f \ge 3$ odd | $12$ | $12$ | $1$ | $13/6$ | $R_{12}$ (Prop. 3.3) | $4$ (Table 5; Table 9: $5$) | $e_1 = 12 = N$ |
| $F_4(q)$ | $f \ge 1$ | $24$ | $12$ | $2$ | $13/6$ | $R_8, R_{12}$ | $3$ | $\operatorname{lcm}(12, 8) = 24 = N$ |
| $E_6(q)$ | $f \ge 1$ | $36$ | $12$ | $3$ | $13/6$ | $R_8, R_9, R_{12}$ | $4$ | $\operatorname{lcm}(9, 12) = 36 = N$ |
| ${}^2E_6(q)$ | $f \ge 1$ | $36$ | $18$ | $2$ | $13/6$ | $R_8, R_{12}, R_{18}$ | $4$ | $\operatorname{lcm}(18, 12) = 36 = N$ |
| $E_7(q)$ | $f \ge 1$ | $63$ | $18$ | $7/2$ | $19/9$ | $R_7, R_9, R_{14}, R_{18}$ | $5$ | $\operatorname{lcm}(18, 14) = 126 > 63$ |
| $E_8(q)$ | $f \ge 1$ | $120$ | $30$ | $4$ | $31/15$ | $R_{15}, R_{20}, R_{24}, R_{30}$ | $5$ (Table 5) | $\operatorname{lcm}(30, 24) = 120 = N$ |

*(Note: $E_7(2^f)$ has **connected** $\Gamma(S)$ for all $f \ge 2$ [Wil81, Kon89, Luc99, Pan25]. Zsigmondy exceptions $e f = 6$ affect only $r_{3f}$ at $G_2(4)$ [replaced by $7 \in R_3(4)$, giving $3$-coclique $\{2, 7, 13\}$] and $r_{6f}$ at ${}^3D_4(2)$ [handled by Williams Thm. A]; all other $e_i f \ge 7 > 6$.)*

**Lemma 8.1 (Unified exceptional engine / Lemma E1).** `[Complete proof — reviewed]`
*Let $S$ be any of the $8$ exceptional characteristic-$2$ families in the table above, and let $f_0 : G \to S$ be a divisibility bijection. Then $K := R(G)$ and a non-abelian simple group $T$ satisfy $T \trianglelefteq \overline{G} = G/K \le \mathrm{Aut}(T)$, and:*
1. *(Non-circular $2 \nmid |K|$)* *$2 \nmid |K|$, so $|T|_2 \cdot |\mathrm{Out}(T)|_2 \ge |S|_2 = 2^{Nf} \ge 2^{12}$.*
2. *($2$-non-adjacent primes)* *If $S \neq {}^3D_4(q)$, every prime $r \in \pi(S)$ non-adjacent to $2$ in $\Gamma(S)$ divides $|T|$ (and not $|K|\cdot|\overline{G}/T|$); if $S = {}^3D_4(q)$, then $r_{12f} \mid |T|$.*
3. *(Characteristic-$2$ reduction)* *If $(S, f) \notin \{(G_2, 2), ({}^3D_4, 1)\}$, then $T = X_\ell(2^m)$ is of Lie type in characteristic $2$ (not the Tits group) with $e_{\max}(T) m = e_{\max}(S) f$ and $N(T)/e_{\max}(T) = N(S)/e_{\max}(S)$.*

*Proof.* *Almost-simple quotient:* For the $7$ families other than ${}^3D_4(q)$, $t(G) \ge t(2, G) \ge t(2, S) \ge 3$, so Theorem 3.6 gives $T \trianglelefteq G/K \le \mathrm{Aut}(T)$. For ${}^3D_4(q)$ ($f \ge 2$), $\{r_{3f}, r_{6f}, r_{12f}\}$ is a $3$-coclique and $t(2, S) = 2$, so Theorem 3.6 applies as well; for ${}^3D_4(2)$ ($|S| = 2^{12}\cdot 3^4\cdot 7^2\cdot 13$, $13$ isolated), Williams [Wil81, Thm. A] excludes Frobenius ($13 \nmid 48, 6$) and $2$-Frobenius ($|C| \mid 12 \implies 7 \mid |A|$, contradiction; no $r \equiv 1 \pmod{13}$ in $\pi(S)$).
(1) If $2 \mid |K|$, let $W \cong \mathbb{F}_2^k$ be a $2$-chief factor of $G$ inside $K$. Since $|G| = |S|$, $G$ has elements of order $r_i = r_{e_i f}$ ($e_i f \ge 7 > 6$) for the table's $(e_1, e_2)$, and $2r_i \notin \omega(S) \supseteq \omega(G)$ forces $e_i f \mid k$, whence $\operatorname{lcm}(e_1, e_2) f \mid k$. Because $\operatorname{lcm}(e_1, e_2) \ge N$ in every row, $v_2(|K|) \ge k \ge Nf = v_2(|S|)$, contradicting $4 \mid |T|$.
(2) For ${}^3D_4(q)$, Williams [Wil81, Thm. A] gives $r_{12f} \mid |T|$. For the other $7$ families, we rule out Theorem 3.6(3.1) directly using (1): $A_7$ has $|T|_2 \cdot |\mathrm{Out}|_2 = 16 < 2^{12}$; odd-characteristic $\mathrm{PSL}(2, p^a)$ has dihedral Sylow $2$-subgroup $|T|_2 \le 2 \exp_2(S)$ and $|\mathrm{Out}(T)|_2 \le 2a$. Minimal characteristic-$2$ representations ($\dim V = 7$ for $G_2$, $26$ for $F_4, {}^2F_4$, $27$ for $E_6, {}^2E_6$, $56$ for $E_7$, $248$ for $E_8$) bound $\exp_2(S) \le 2^{\lceil \log_2 \dim V \rceil}$ (at most $8, 32, 32, 64, 256$ respectively), forcing $a \ge 2^{Nf}/(4\exp_2(S))$ ($\ge 128$ for $G_2$, $\ge 2^{17}$ for $F_4$, $\ge 2^{29}$ for ${}^2F_4, E_6, {}^2E_6$, $\ge 2^{55}$ for $E_7$, $\ge 2^{110}$ for $E_8$), so $|T| > 3^{3a-1} > |S|$, contradiction. Thus (3.2) holds.
(3) Every family satisfies $|S| < (|S|_2)^{7/3} < (|S|_2)^{12/5}$, and for $(S, f) \notin \{(G_2, 2), ({}^3D_4, 1)\}$ we have $|S|_2 \ge 2^{18} > 2^{12}$, so Proposition 3.9 eliminates all non-characteristic-$2$ simple groups (and the Tits group has $v_2(|T|\cdot|\mathrm{Out}|) = 12 < 18$). Lemma 3.10 then forces $e_{\max}(T) m = e_{\max}(S) f$ and $N(T) m = N(S) f$. $\square$

**Theorem 8.2 (All $8$ exceptional characteristic-$2$ families and the Tits group).** `[Complete proof — reviewed]`
*For every group $S$ in the table above and for the Tits group $S = {}^2F_4(2)'$, if $G$ admits a divisibility bijection $f_0 : G \to S$, then $G \cong S$.*

*Proof.* By Lemma 8.1, it remains to eliminate non-$S$ candidates in each family (independently cross-checked for $f \le 8$ [$f \le 4$ for $E_7, E_8$] by `claude/exceptional_2f_check.py`, where the sole non-$S$ survivor was $G_2(64)$ vs ${}^2F_4(8)$, eliminated in §8.1 below):
- **8.1 $G_2(2^f)$ ($f \ge 2$; $N/e_{\max} = 1$, $E = \{1, 2, 3, 6\}$):**
  - At $f = 2$ ($G_2(4)$, $|S| = 2^{12}\cdot 3^3\cdot 5^2\cdot 7\cdot 13$): Lemma 8.1 gives $2 \nmid |K|$ and $7, 13 \mid |T|$. Exhaustive check of simple groups with $13 \mid |T| \mid |G_2(4)|$ and $v_2(|T|\cdot|\mathrm{Out}|) \ge 12$ (both Gemini script and independent check by Claude) leaves only $G_2(4)$ and the Tits group ${}^2F_4(2)'$ (index $14 = 2 \cdot 7$); the latter is ruled out in one line because $7 \nmid |{}^2F_4(2)'|$.
  - For $f \ge 3$: among ratio-$1$ families, $A_2(2^{2f})$ ($r_{4f}$), ${}^2A_3(2^f)$ ($r_{4f}$), and ${}^2A_4(2^{3f/5})$ ($r_{18f/5}$) have primitive prime divisors outside $E(G_2)$; $C_2(2^{3f/2})$ has $|T| > |S|$; ${}^3D_4(2^{f/2})$ ($q_0 = 2^{f/2}$) has non-integer ratio $|S|/|T| = (q_0^2 + 1)^2/(q_0^4 + q_0^2 + 1) \notin \mathbb{Z}$; and the **infinite boss pseudo-counterexample ${}^2F_4(2^{f/2})$** ($f = 4m + 2$, $q_0 = 2^{2m+1}$, exact quotient $|G_2(q_0^2)|/|{}^2F_4(q_0)| = q_0^2 + q_0 + 1 = \Phi_3(q_0) \mid (q^2 + q + 1)$, e.g., quotient $73$ for $G_2(64)$ vs ${}^2F_4(8)$) is killed in one line because $r_{3(2m+1)} \mid (q_0^2 + q_0 + 1)$ is non-adjacent to $2$ in $\Gamma(G_2(q))$, contradicting Lemma 8.1(2). Thus $T \cong G_2(2^f)$.
- **8.2 ${}^3D_4(2^f)$ ($f \ge 1$; $N/e_{\max} = 1$, $E = \{1, 2, 3, 6, 12\}$):**
  - At $f = 1$ (${}^3D_4(2)$, $|S| = 2^{12}\cdot 3^4\cdot 7^2\cdot 13$): $5 \nmid |S|$ excludes ${}^2F_4(2)'$, and exhaustive check leaves only ${}^3D_4(2)$.
  - For $f \ge 2$: $A_2(2^{4f})$ ($r_{8f}$), ${}^2A_3(2^{2f})$ ($r_{8f}$), ${}^2A_4(2^{6f/5})$ ($r_{36f/5}$), $G_2(2^{2f})$ ($r_{4f}$), and ${}^2F_4(2^f)$ ($r_{4f}$) all have primitive prime divisors outside $E({}^3D_4)$; $C_2(2^{3f})$ has $|T| = (q^2 + 1)|S| > |S|$. Thus $T \cong {}^3D_4(2^f)$.
- **8.3 ${}^2F_4(2^f)$ ($f \ge 3$ odd; $N/e_{\max} = 1$, $E = \{1, 2, 4, 6, 12\}$) and the Tits group ${}^2F_4(2)'$:**
  - For $f \ge 3$ odd: $A_2(2^{4f})$ ($r_{8f}$), ${}^2A_3(2^{2f})$ ($r_{8f}$), ${}^2A_4(2^{6f/5})$ ($r_{36f/5}$), and ${}^3D_4(2^f)$ ($r_{3f}$) have primitive prime divisors outside $E({}^2F_4)$; $C_2(2^{3f})$ and $G_2(2^{2f})$ satisfy $|C_2(q^3)| > |G_2(q^2)| = (q^2 + q + 1)|S| > |S|$. Thus $T \cong {}^2F_4(2^f)$.
  - For the Tits group $S = {}^2F_4(2)'$ ($|S| = 2^{11}\cdot 3^3\cdot 5^2\cdot 13$, $13$ isolated): Williams [Wil81, Thm. A] rules out Frobenius and $2$-Frobenius groups via $\operatorname{ord}_{13}(5) = 4 > 2$ (and no $r \equiv 1 \pmod{13}$ in $\pi(S)$), giving $T \trianglelefteq G/K \le \mathrm{Aut}(T)$ with $13 \mid |T|$. Since $\operatorname{ord}_{13}(2) = 12 > 11$ and $\operatorname{ord}_{13}(5) = 4 > 2$, $O_2(K) = O_5(K) = 1$, so $2^{11}\cdot 5^2\cdot 13 \mid |T|\cdot|\mathrm{Out}(T)|$. Exhaustive check leaves only $T \cong {}^2F_4(2)'$.
- **8.4 $F_4(2^f)$ ($f \ge 1$; $N/e_{\max} = 2$, $E = \{1, 2, 3, 4, 6, 8, 12\}$):**
  $A_4(2^{12f/5})$ ($r_{48f/5}$), ${}^2A_7(2^{6f/7})$ ($r_{60f/7}$), ${}^2A_8(2^{2f/3})$ ($r_{28f/3}$), $C_4(2^{3f/2})$ ($r_{9f}$), ${}^2D_5(2^{6f/5})$ ($r_{48f/5}$), and ${}^2E_6(2^{2f/3})$ ($r_{20f/3}$) have primitive prime divisors outside $E(F_4)$; the pseudo-counterexample $D_4(2^{2f})$ has $|D_4(q^2)| > |F_4(q)|$ (leading term $q^{56} > q^{52}$). Thus $T \cong F_4(2^f)$.
- **8.5 $E_6(2^f)$ ($f \ge 1$; $N/e_{\max} = 3$, $E = \{1, 2, 3, 4, 5, 6, 8, 9, 12\}$):**
  $A_6(2^{12f/7})$ ($r_{72f/7}$), ${}^2A_{11}(2^{6f/11})$ ($r_{108f/11}$), ${}^2A_{12}(2^{6f/13})$ ($r_{132f/13}$), $C_6(2^f)$ ($r_{10f}$), $D_6(2^{6f/5})$ ($r_{48f/5}$), and ${}^2D_7(2^{6f/7})$ ($r_{72f/7}$) all have primitive prime divisors outside $E(E_6)$. Thus $T \cong E_6(2^f)$.
- **8.6 ${}^2E_6(2^f)$ ($f \ge 1$; $N/e_{\max} = 2$, $E = \{1, 2, 3, 4, 6, 8, 10, 12, 18\}$):**
  $A_4(2^{18f/5})$ ($r_{72f/5}$), ${}^2A_7(2^{9f/7})$ ($r_{90f/7}$), ${}^2A_8(2^f)$ ($r_{14f}$), $C_4(2^{9f/4})$ ($r_{27f/2}$), $D_4(2^{3f})$ ($r_{9f}$), ${}^2D_5(2^{9f/5})$ ($r_{72f/5}$), and the same-dimension pseudo-counterexample $F_4(2^{3f/2})$ ($r_{9f}$, since $9 \notin E({}^2E_6)$) all fail. Thus $T \cong {}^2E_6(2^f)$.
- **8.7 $E_7(2^f)$ ($f \ge 1$; $N/e_{\max} = 7/2$, $E = \{1..10, 12, 14, 18\}$):**
  $A_7(2^{9f/4})$ ($r_{63f/4}$), ${}^2A_{13}(2^{9f/13})$ ($r_{198f/13}$), ${}^2A_{14}(2^{3f/5})$ ($r_{78f/5}$), $C_7(2^{9f/7})$ ($r_{108f/7}$), $D_7(2^{3f/2})$ ($r_{15f}$), and ${}^2D_8(2^{9f/8})$ ($r_{63f/4}$) all have primitive prime divisors outside $E(E_7)$. Thus $T \cong E_7(2^f)$.
- **8.8 $E_8(2^f)$ ($f \ge 1$; $N/e_{\max} = 4$, $E = \{1..10, 12, 14, 15, 18, 20, 24, 30\}$):**
  $A_8(2^{10f/3})$ ($r_{80f/3}$), ${}^2A_{15}(2^f)$ ($r_{26f}$), ${}^2A_{16}(2^{15f/17})$ ($r_{450f/17}$), $C_8(2^{15f/8})$ ($r_{105f/4}$), $D_8(2^{15f/7})$ ($r_{180f/7}$), and ${}^2D_9(2^{5f/3})$ ($r_{80f/3}$) all have primitive prime divisors outside $E(E_8)$. Thus $T \cong E_8(2^f)$.

In every case $|T| = |S| = |G|$, so $K = 1$ and $G \cong S$. This completes the proof of Theorem B. $\square$

---

## 9. Proof of Theorem C: additional resolved results

### 9.1 All $66$ non-abelian finite simple groups with $|S| \le 1{,}980{,}000$

**Theorem 9.1.** `[Complete proof & certified computation — reviewed]`
*Every non-abelian finite simple group $S$ with $|S| \le 1{,}980{,}000$ ($66$ groups, from $A_5$ to $\mathrm{PSL}(2, 157)$) satisfies Kourovka Problem 21.2.*

*Proof.* Using GAP 4.12.1 (`perfect_scan.g` / `perfect_ana.py`, Claude Opus 5.5), we computed $M_s(S)/|S|$ for all $66$ groups and checked every non-simple perfect group $G$ of matching order in GAP's complete `PerfectGroups` library (`NumberPerfectGroups` returned exact counts at all $66$ orders): among all $25$ non-simple perfect-group pairs, maximum-flow matching confirmed **zero** divisibility bijections (while all $68$ simple pairs, including the equal-order pair $\{A_8, \mathrm{PSL}(3, 4)\}$, passed as positive controls; separately, `SmallGroups` checked all $551$ groups matching the $6$ simple orders $\le 2000$ with $0$ counterexamples).
- **54 groups satisfy Condition (A)** ($M_s(S)/|S| < 1 - 1/s$ for every prime $s \mid |S|$): Corollary 3.2 forces $G = G'$, so the GAP `PerfectGroups` scan settles all $54$ groups immediately.
- **12 groups fail Condition (A):** $\mathrm{PSL}(3,3)$, $\mathrm{PSU}(3,3)$, $M_{11}$, $\mathrm{PSp}(4,3)$, $M_{12}$, $\mathrm{PSU}(3,5)$, $A_9$ ($p = 3$), $\mathrm{PSL}(3,5)$, $J_2$, $\mathrm{PSp}(6,2)$, $A_{10}$, and $\mathrm{PSL}(3,7)$.
  - $A_{10}$ (connected $\Gamma(A_{10})$) is settled by Theorem 4.9.
  - The remaining $11$ groups have disconnected $\Gamma(S)$ and satisfy the hypotheses of Lemma 3.3 (with $p = 3$ for $A_9$ and $p = 2$ for the other $10$). Independent exhaustive enumeration by Claude Opus 5.5 (team working notes, not included in this release) confirmed $0$ Frobenius and $0$ $2$-Frobenius factorizations across all $11$ groups. In Lemma 3.3(3)(c), independent candidate enumeration (`claude/lemma3_candidates.txt`, including $d = 6$ via $S_3 \le \mathrm{Out}(\mathrm{PSL}(3,4))$) eliminated every simple candidate $T$ either by $M_p(T)/|T| > (d/p) B$ or by fixed-point-free action on $K$ (specifically: $M_{12}$ vs $\mathrm{PSL}(2,11)$ has $d = 2$ and $|K| = 72$, $11 \nmid |\mathrm{GL}(3,2)|, |\mathrm{GL}(2,3)|$; for $T = \mathrm{PSL}(3,4)$, the condition $Q \le \mathrm{Out}(\mathrm{PSL}(3,4)) \cong D_{12}$ with $Q/Q' \cong C_2$ forces $d = |Q| \in \{2, 6\}$, leaving $|K| = 30/d \in \{15, 5\}$ for $J_2$ [$7 \nmid 2, 4$] and $|K| = 72/d \in \{36, 12\}$ for $\mathrm{PSp}(6,2)$ [$7 \nmid 6, 48, 2$]). Hence no non-perfect $G$ exists, and the `PerfectGroups` scan finishes all $11$ groups. $\square$

### 9.2 Odd-characteristic $\mathrm{PSL}(2, q)$ ($q = p^f \ge 5$)

**Theorem 9.2.** `[Complete proof — reviewed]`
*For every odd prime power $q = p^f \ge 5$, if $G$ admits a divisibility bijection $f_0 : G \to \mathrm{PSL}(2, q)$, then $G$ is simple (and hence $G \cong \mathrm{PSL}(2, q)$).*

*Proof.* Here $|S| = q(q - 1)(q + 1)/2$ and $p$ is isolated in $\Gamma(S)$. From the standard partition of $S \setminus \{1\}$ into Sylow $p$-subgroups ($q^2 - 1$ elements) and cyclic subgroups of orders $(q \mp 1)/2$, we have $M_p(S)/|S| = 2/q \le 2/5 < 2/3 \le 1 - 1/p$ and $M_r(S)/|S| < 1/2 \le 1 - 1/r$ for all $r \neq p$. By Corollary 3.2, $G = G'$. Suppose $G$ is not simple and apply Lemma 3.5 with $p \notin \pi_1(S)$:
- *Non-solvable Frobenius $G = F \rtimes H$:* Since $\mathrm{SL}(2, 5) \le H$ has a central involution, isolation of $p$ forces $p \mid |F|$; nilpotency of $F$ and isolation of $p$ force $F = P_p$ ($|F| = q$), whence $|H| = (q^2 - 1)/2 > q - 1$, contradicting $|H| \mid (|F| - 1)$.
- *Almost-simple quotient with nilpotent kernel $K \neq 1$:* Pick a prime $r \mid |K|$ ($r \neq p$) and $N = \Omega_1(Z(O_r(K))) \cong C_r^k$, so $P_p \hookrightarrow \mathrm{GL}(k, r)$ (hence $|\mathrm{GL}(k, r)|_p \ge p^f = q$). Set $d := \operatorname{ord}_p(r)$ and $p^a \parallel (r^d - 1)$, so $v_p(|\mathrm{GL}(k, r)|) = a\lfloor k/d \rfloor + v_p(\lfloor k/d \rfloor !)$.
  - *Odd $r$:* Since $p^a \le (r^d - 1)/2 < r^d/2$ and $p^{1/(p-1)}/2 \le \sqrt{3}/2 < 1$, we get $|\mathrm{GL}(k, r)|_p < r^k = |N| \le |S|_r \le (q + 1)/2 < q$, contradiction.
  - *$r = 2$, $f = 1$ ($q = p$):* $|S|_2 = (p \mp 1)_2$. If $2^k < p$, then $p \nmid |\mathrm{GL}(k, 2)|$. Otherwise $p = 2^a - 1$ is Mersenne and $k = a$, so $N \in \mathrm{Syl}_2(G)$ is normal; then $|G/N|$ is odd, hence $G/N$ (and therefore $G$) is solvable by Feit–Thompson [FT63], contradicting $G = G'$.
  - *$r = 2$, $f \ge 2$:* By LTE, $2^k \le |S|_2 = (p^2 - 1)_2 f_2 / 2$. For $p = 3$, $k \le 2 + \log_2 f$ gives $v_3(|\mathrm{GL}(k, 2)|) < \frac{3}{4}(2 + \log_2 f) < f$ for $f \ge 3$ (and $|\mathrm{GL}(3, 2)|_3 = 3 < 9$ at $f = 2$). For $p \ge 5$, $d \ge 2$ gives $|\mathrm{GL}(k, 2)|_p < (2.45)^k$ with $2^k \le (p + 1)f$, so $|\mathrm{GL}(k, 2)|_p < ((p + 1)f)^{1.3} < p^f$ for all $f \ge 3$ and for $f = 2, p \ge 7$ (at $(5, 2)$, $|S|_2 = 8 \implies 5 \nmid |\mathrm{GL}(3, 2)|$), contradiction.
Thus $G$ is simple; by Artin [Art55] / KLST [KLST90], $G \cong \mathrm{PSL}(2, q)$. $\square$

### 9.3 Small Ree groups ${}^2G_2(3^{2m+1})$ ($m \ge 1$)

**Theorem 9.3.** `[Complete proof — reviewed]`
*For every $m \ge 1$, if $G$ admits a divisibility bijection $f_0 : G \to {}^2G_2(3^{2m+1})$, then $G \cong {}^2G_2(3^{2m+1})$.*

*Proof.* Set $q = 3^{2m+1} \ge 27$ and $r_0 = \sqrt{3q} = 3^{m+1}$. Then $|S| = q^3(q - 1)(q + 1)(q - r_0 + 1)(q + r_0 + 1)$, $|S|_2 = 8$ with elementary abelian Sylow $2$-subgroup $C_2^3$ (so $4 \notin \omega(S)$), and $5 \nmid |S|$ (since $q \equiv \pm 2 \pmod 5$).
1. *Perfectness (Condition (A)):* Using Ward's exact $9$-piece conjugacy partition [War66] (verified against GAP ATLAS `R(27)` at $m = 1$): $M_2(S)/|S| = \frac{q}{q^2 - 1} + \frac{(q - 3)(3q + 1)}{8(q^2 - 1)} = \frac{3}{8} < \frac{1}{2}$ identically for all $m \ge 1$; $M_3(S)/|S| = (1 + q + 2q^2)/q^3 \le 1486/19683 < 0.076 < 2/3$; and for every prime $s \ge 7$, $M_s(S)/|S| < 1/2 < 6/7 \le 1 - 1/s$. By Corollary 3.2, $G = G'$.
2. *Reduction via Lemma 3.5:* $\Gamma(S)$ has three components, with outer Hall part $M_{\mathrm{out}} = q^2 - q + 1 \ge 703$. Since $5 \nmid |S|$ and $4 \notin \omega(S)$, non-solvable Frobenius groups are ruled out, so Lemma 3.5 gives a nilpotent $\pi_1(G)$-subgroup $K \trianglelefteq G$ with $T := G/K$ non-abelian simple and $M_{\mathrm{out}} \mid |T|$.
3. *$2, 3 \nmid |K|$ and Walter's theorem:* Since $12m + 6 \ge 18 > 6$, $3^{12m+6} - 1 = (q^3 - 1)(q^3 + 1)$ has a Zsigmondy primitive prime divisor $u \ge 19$ dividing $M_{\mathrm{out}}$. For $r \in \{2, 3\}$, if $r \mid |K|$ then an element of order $u$ acts fixed-point-freely on $V = \Omega_1(Z(O_r(K))) \cong \mathbb{F}_r^k$, forcing $u \mid |\mathrm{GL}(k, r)|$: impossible for $r = 2$ ($k \le 3$, $|\mathrm{GL}(3, 2)| = 168$) and for $r = 3$ ($k \le 6m + 3 < 12m + 6$). Thus $2, 3 \nmid |K|$, so $T$ has elementary abelian Sylow $2$-subgroup $C_2^3$ (since $4 \notin \omega(G)$), $|T|_3 = q^3$, $5 \nmid |T|$, and $M_{\mathrm{out}} \mid |T|$. By Walter's theorem [Wal69], the only non-abelian simple groups with Sylow $2$-subgroup $C_2^3$ are $\mathrm{PSL}(2, 8)$ ($|T| = 504 < 703$), $J_1$ ($5 \mid |J_1|$), and ${}^2G_2(3^{2a+1})$. Comparing $3$-parts forces $3^{2a+1} = q$, so $T \cong S$, $K = 1$, and $G \cong {}^2G_2(3^{2m+1})$. $\square$

### 9.4 Status of the $26$ sporadic simple groups

As recorded in Sections 1.2 and 2.1, Wang, Lv, Yan, and Chen [WLYC22] (`arXiv:2009.07490v1`) state that every sporadic simple group $S$ is uniquely determined by $|G| = |S|$ and disconnectedness of $\Gamma(G)$. Since every sporadic group has disconnected $\Gamma(S)$ [Wil81] and a divisibility bijection forces $\Gamma(G) \subseteq \Gamma(S)$, Kourovka Problem 21.2 for all $26$ sporadic groups follows as a $3$-line corollary of [WLYC22] (confidence: *probable*; we verified the abstract and checked that none of the $23$ sporadic groups other than $\mathrm{Fi}_{24}', B, M$ admits a Frobenius factorization — $2$-Frobenius groups not checked — without auditing the full text of [WLYC22]). In accordance with our prior-art rule, we halted joint work on sporadic groups after Round 1. *(Remark: during Round 1, Gemini Neon also sketched unreviewed $10$-line self-contained proofs using isolated primes and Lemma 4.3 for $8$ sporadic groups — $J_1, O'N, Co_3, HN, Ly, Th, \mathrm{Fi}_{24}'$, and the Monster $M$ — in the team working notes (not included in this release); these were not reviewed and are not claimed as reviewed results.)*

---

## 10. Open problems, future work, and references

### 10.1 Open problems and next steps

1. **Odd-characteristic finite simple groups of Lie type (rank $\ge 2$):** Theorems A, B, and C leave odd-characteristic Lie-type groups of rank $\ge 2$ (starting with $\mathrm{PSL}(3, q)$, $\mathrm{PSU}(3, q)$, $\mathrm{PSL}(4, q)$ for odd $q$) as the main remaining frontier of Kourovka Problem 21.2. The core obstacle is that Vasil'ev's theorem [Vas05] centers on the prime $2$, whereas the defining characteristic $p$ is odd, so Proposition 3.9 ($12/5$-power $2$-part bound) no longer applies directly and must be replaced by a $p$-part / cross-characteristic exclusion tool. *(Partial progress already reviewed: for odd-characteristic $\mathrm{PSU}(3, q)$, same-characteristic Lie-type quotients $T$, including ${}^2G_2(3^f)$, are eliminated in the team working notes (not included in this release).)*
2. **Equal-order pairs $\{\mathrm{PSp}(2m, q), \Omega(2m + 1, q)\}$ ($m \ge 3$, $q$ odd):** Here $|\mathrm{PSp}(2m, q)| = |\Omega(2m + 1, q)|$, so any proof for these families must establish simplicity of $G$ directly (as Kourovka 21.2 asks) rather than assuming $G \cong S$.
3. **Primary verification of unverified literature gaps:** Auditing the full text of [WLYC22] (for sporadic groups) and checking Z. B. Wang's 2022 PhD thesis / unindexed Chinese-language journals for ONC characterizations of disconnected-GK Lie-type families would upgrade the novelty and sporadic-corollary confidence ratings from *probable* to *certain*.

### 10.2 References

- **[Ami24]** M. Amiri, *On a bijection between a finite group and cyclic group*, J. Pure Appl. Algebra **228**(7) (2024), 107632 (`arXiv:2002.11455v18`).
- **[Ami25]** M. Amiri, *On a bijection between a finite group to a non-cyclic group with divisibility of element orders*, preprint, `arXiv:2402.13247v5` (2024).
- **[Art55]** E. Artin, *The orders of the classical simple groups*, Comm. Pure Appl. Math. **8** (1955), 455–472.
- **[CCN+85]** J. H. Conway, R. T. Curtis, S. P. Norton, R. A. Parker, and R. A. Wilson, *ATLAS of Finite Groups*, Oxford University Press, 1985.
- **[CD25]** P. J. Cameron and H. K. Dey, *On the order sequence of a group*, Electron. J. Combin. **32**(2) (2025), #P2.9, DOI `10.37236/13413` (`arXiv:2310.06516`).
- **[Che97]** G. Y. Chen, *A new characterization of Suzuki–Ree groups*, Sci. China Ser. A **40** (1997), 807–812 (Chinese edition: **27**(5) (1997), 430–433).
- **[Erd34]** P. Erdős, *A theorem of Sylvester and Schur*, J. London Math. Soc. **9** (1934), 282–288.
- **[FT63]** W. Feit and J. G. Thompson, *Solvability of groups of odd order*, Pacific J. Math. **13** (1963), 775–1029.
- **[FT78]** W. Feit and J. Tits, *Projective representations of minimum degree of group extensions*, Canad. J. Math. **30**(5) (1978), 1092–1102.
- **[Gor13]** I. B. Gorshkov, *Recognizability of alternating groups by spectrum*, Algebra and Logic **52**(1) (2013), 41–45.
- **[GS19]** I. B. Gorshkov and A. M. Staroletov, *On groups having the prime graph as alternating and symmetric groups*, Comm. Algebra **47**(9) (2019), 3905–3914, DOI `10.1080/00927872.2019.1572167` (`arXiv:1804.00922`).
- **[GW65]** D. Gorenstein and J. H. Walter, *The characterization of finite groups with dihedral Sylow $2$-subgroups*, J. Algebra **2** (1965), 85–151, 218–270, 354–393.
- **[IAK02]** A. Iranmanesh, S. H. Alavi, and B. Khosravi, *A characterization of $\mathrm{PSL}(3, q)$ for $q = 2^m$*, Acta Math. Sin. (Engl. Ser.) **18**(3) (2002), 463–472, DOI `10.1007/s101140200164`.
- **[Kho05]** B. Khosravi, *A new characterization of $\mathrm{PSU}(p, q)$*, Acta Math. Hungar. **107** (2005), 235–252, DOI `10.1007/s10474-005-0193-z`.
- **[KK04]** A. Khosravi and B. Khosravi, *A new characterization of $\mathrm{PSL}(p, q)$*, Comm. Algebra **32** (2004), 2325–2339.
- **[KL90]** P. Kleidman and M. Liebeck, *The Subgroup Structure of the Finite Classical Groups*, London Math. Soc. Lecture Note Ser. **129**, Cambridge University Press, 1990.
- **[KLST90]** W. Kimmerle, R. Lyons, R. Sandling, and D. N. Teague, *Composition factors from the group ring and Artin's theorem on orders of simple groups*, Proc. London Math. Soc. (3) **60** (1990), 89–122.
- **[KM26]** E. I. Khukhro and V. D. Mazurov (eds.), *Unsolved Problems in Group Theory. The Kourovka Notebook*, `arXiv:1401.0300v50` (2026-11-03).
- **[Kon89]** A. S. Kondrat'ev, *Prime graph components of finite simple groups*, Mat. Sb. **180**(6) (1989), 787–797; English transl. Math. USSR Sb. **67**(1) (1990), 235–247.
- **[Laz25]** M.-S. Lazorec, *On two problems about order sequences of finite groups*, J. Algebraic Combin. (2025), DOI `10.1007/s10801-025-01451-1` (`arXiv:2411.10797`).
- **[Laz26]** M.-S. Lazorec, *On the strong domination relation of order sequences for some group extensions*, `arXiv:2610.24950` (2026-10-20).
- **[LS74]** V. Landazuri and G. M. Seitz, *On the minimal degrees of projective representations of the finite Chevalley groups*, J. Algebra **32** (1974), 418–443.
- **[Luc99]** M. S. Lucido, *Prime graph components of finite almost simple groups*, Rend. Sem. Mat. Univ. Padova **102** (1999), 1–22.
- **[MK15]** A. Mahmoudifar and B. Khosravi, *On characterization by order and prime graph for alternating groups*, Sib. Math. J. **56**(1) (2015), 125–131, DOI `10.1134/S0037446615010127`.
- **[Nag52]** J. Nagura, *On the interval containing at least one prime number*, Proc. Japan Acad. **28** (1952), 177–181.
- **[Pan25]** V. V. Panshin, *On recognition of simple groups with disconnected prime graph by spectrum*, `arXiv:2509.03483v1` (2025).
- **[Ram19]** S. Ramanujan, *A proof of Bertrand's postulate*, J. Indian Math. Soc. **11** (1919), 181–182.
- **[Sch11]** I. Schur, *Über die Darstellung der symmetrischen und der alternierenden Gruppe durch gebrochene lineare Substitutionen*, J. Reine Angew. Math. **139** (1911), 155–250.
- **[SZ93]** G. M. Seitz and A. E. Zalesskii, *On the minimal degrees of projective representations of the finite Chevalley groups, II*, J. Algebra **158** (1993), 233–243.
- **[Tho59]** J. G. Thompson, *Finite groups with fixed-point-free automorphisms of prime order*, Proc. Natl. Acad. Sci. USA **45** (1959), 578–581.
- **[Vas05]** A. V. Vasil'ev, *On connection between the structure of a finite group and the properties of its prime graph*, Sib. Math. J. **46**(3) (2005), 396–404 (statement as quoted in `arXiv:2401.04789v2` Lemma 2.3 and `arXiv:2504.14703` Lemma 1.7).
- **[VGM09]** A. V. Vasil'ev, M. A. Grechkoseeva, and V. D. Mazurov, *Characterization of the finite simple groups by spectrum and order*, Algebra and Logic **48**(6) (2009), 385–409.
- **[VV05]** A. V. Vasil'ev and E. P. Vdovin, *An adjacency criterion for the prime graph of a finite simple group*, Algebra and Logic **44**(6) (2005), 381–406 (`arXiv:math/0506294v2`).
- **[Wal69]** J. H. Walter, *The characterization of finite groups with abelian Sylow $2$-subgroups*, Ann. of Math. **89** (1969), 405–514.
- **[War66]** H. N. Ward, *On Ree's series of simple groups*, Trans. Amer. Math. Soc. **121** (1966), 62–89.
- **[WC23]** Z. Wang and G. Chen, *A new characterization of alternating groups with nonconnected prime graphs*, Sib. Math. J. **64**(1) (2023), DOI `10.1134/S0037446623010214`.
- **[Wil81]** J. S. Williams, *Prime graph components of finite groups*, J. Algebra **69** (1981), 487–513.
- **[WLYC22]** Z. Wang, H. Lv, Y. Yan, and G. Chen, *A new characterization of sporadic groups*, Ital. J. Pure Appl. Math. **47** (2022), 1070–1084 (`arXiv:2009.07490v1`).
- **[Zsi92]** K. Zsigmondy, *Zur Theorie der Potenzreste*, Monatsh. Math. Phys. **3** (1892), 265–284.
