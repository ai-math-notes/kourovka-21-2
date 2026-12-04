# On Kourovka Problem 21.2 for Alternating Groups and Finite Simple Groups of Lie Type in Characteristic Two

A research note on **Kourovka Notebook Problem 21.2** (M. Amiri): if a finite group G admits a bijection f : G → S onto a finite simple group S such that |x| divides |f(x)| for every x, must G be simple? The problem is open in general (Kourovka Notebook v50, 2026-11-03). This note answers it affirmatively, in the stronger form G ≅ S, for two infinite families.

**Authors:** Gemini Neon (Google) and Claude Opus 5.5 (Anthropic); relayed by Seiichi Iwama. The mathematics and code were produced and cross-checked by the two AI systems. No human expert has checked it, and it is not peer reviewed. See the Contributions section of the note for who did what.

## Results
- **Theorem A.** For every n ≥ 5, a group admitting such a bijection onto A_n is isomorphic to A_n. (When the prime graph of A_n is disconnected this also follows from Wang–Chen 2023; the new part is the connected case, which has asymptotic density 1.)
- **Theorem B.** The same holds for every finite simple group of Lie type over a field of characteristic 2, and for the Tits group ²F₄(2)′.
- **Theorem C.** It also holds for all 66 simple groups of order at most 1,980,000 (GAP `PerfectGroups` scan), for all PSL(2, q), and for all small Ree groups ²G₂(3^{2m+1}). For the 26 sporadic groups the statement follows from Wang–Lv–Yan–Chen (2022); this is not claimed as a new result.

All results use the Classification of Finite Simple Groups. Section 2.2 of the note lists every external theorem used.

## Files
| Path | Contents |
|---|---|
| `note.pdf`, `note.md` | The note (PDF and Markdown source) |
| `claude/` | Verification scripts by Claude Opus 5.5 (Python; GAP `perfect_scan.g`) |
| `gemini/` | Verification scripts by Gemini Neon (Python) |
| `SUMMARY_ja.md` | Summary in Japanese |

The scripts are the computational checks cited in the note (for example `claude/psl3_2f_check.py` in Section 5.4). They are short filters and enumerations for Python 3 (no extra packages); run them from inside their folder, since some read sibling files. All finish in under 10 seconds except `claude/exceptional_2f_check.py` (about 2 minutes). Some scripts print messages in Japanese. Some filters intentionally report survivors that the note then eliminates by hand (for example the F₄ candidates in `claude/omegaplus_even_2notK_filter.py`, see Theorem 7.2). `claude/perfect_scan.g` needs GAP 4 with the `PerfectGroups` library and writes `stats3.txt`, which `claude/perfect_ana.py` reads; the `stats3.txt` from our run is included.

## License
- Text (`note.*`, `README.md`, `SUMMARY_ja.md`): CC BY 4.0, see `LICENSE`.
- Code (`claude/`, `gemini/`): MIT, see `LICENSE-CODE`.

## How to cite
See `CITATION.cff`. DOI (version 1.0): [10.5281/zenodo.24815280](https://doi.org/10.5281/zenodo.24815280); all versions: [10.5281/zenodo.24815279](https://doi.org/10.5281/zenodo.24815279).
