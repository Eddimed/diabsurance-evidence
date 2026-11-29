# `knowledge/regulatory/`

The fourth knowledge strand. Scope: **the legal and regulatory substrate the CRS operates in** — DSGVO (Art. 9(2)(a) consent *and* Art. 22 automated decision-making), §213 VVG, §§ 60–63 VVG broker duties, §20 AGG, and the product-design decisions those constrain.

[`../ARCHITECTURE.md` §2](../ARCHITECTURE.md) anticipated this strand. The §20 AGG structure for the unisex basis surfaced two exposures (Art. 22, Makler advisory liability) that the briefs' "Legal framework" sections do not cover.

## What lives here vs. elsewhere

| | |
|---|---|
| **Here** | Legal constraints on the instrument and the product shape; the questions an insurance lawyer would have to settle |
| `knowledge/actuarial/` | Detail-numerik — loading factors, tables, parameter values. `unisex_tarifierung.md` sits there because it is primarily about the **pricing basis**; its §3 (§20 AGG) is the overlap, and it is a candidate to move here if the AGG material grows |
| Briefs' "Legal framework" sections | The summary argument. This strand is the working-out beneath it |

⚠ **Three legal substrates are not to be conflated in this folder.** GdB (SGB IX), BU (VVG/ALB-BU) and EM-Rente (SGB VI) are separate universes. A file here that touches disability must say which one it means — including where AGG's *Behinderung* concept is at issue, which is **not** the SGB IX GdB determination.

## Files

| File | Scope |
|---|---|
| [`crs_data_law_stack.md`](crs_data_law_stack.md) | **Which law governs each step** from sensor reading to rated premium — DSGVO Art. 9 and Art. 22, BDSG §22, VVG §213, AGG §20, GenDG §18 — and where the CRS architecture sits in it. Includes the permissibility table, the two consent relationships, and the DPIA question. |
| [`crs_liability_and_ratchet_design.md`](crs_liability_and_ratchet_design.md) | **What can go wrong and who pays** — Beratungshaftung §§60–63 VVG, DSGVO Art. 22 exposure, AGG §20(2) — and the premium-adjustment design that governs which of them bite. Includes the collected questions for a lawyer; this file is a general design analysis and the author's reading. |

**The split between the two**: the first is *what the rules are*; the second is *where the liability lands and how product design moves it*. Open questions are collected in both and would need to go to counsel together.

## Standing caveat

Nothing in this strand is legal advice, and the author is a broker rather than a lawyer. Files here state their confidence per claim — statutory wording verified, commentary-supported, or reasoning — and collect the open questions in a form that could go to counsel as a single instruction.
