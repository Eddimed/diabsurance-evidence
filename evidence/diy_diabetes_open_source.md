# Open-Source DIY Diabetes Management — GitHub Statistics

*Compiled 2026-05-02 for the evidence dossier on CGM/AID-based risk stratification. Author: B. Reinhold. Working draft v1.0, 2026-11-29.*

This file catalogs the major open-source projects used by people with diabetes, primarily for **DIY-AID (do-it-yourself automated insulin delivery)** and **CGM data viewing / cloud sharing**. Source-of-truth for population estimates is **GitHub fork counts** for the user-build projects and **contributor / star counts** for the developer-facing libraries.

**Why fork counts matter**: DIY-AID requires the end user to build and side-load the app themselves. The standard workflow on iOS-based projects (Loop / Trio / iAPS) is to **fork the repository, configure for personal use, build locally with Xcode, sign with a personal Apple Developer ID, and install on device**. Each active DIY-AID user therefore typically maintains a personal fork. The same is true for Nightscout (each cloud installation = a fork) and to a lesser extent for AndroidAPS (where APK side-loading is more common but signed builds via fork are still standard).

This makes fork count a **better proxy for the active DIY user population than star count or self-report surveys** like OpenAPS Outcomes (which has a self-report floor of 3,262 users as of March 2024 — see `evidence/aid_uptake_global.md`).

---

## 1. Project landscape

### 1.1 DIY-AID (closed-loop) systems

| Project | Platform | Algorithm | Repo | Status |
|---|---|---|---|---|
| **OpenAPS** | RaspberryPi / Edison / Linux | oref0 (reference) | `openaps/oref0` | Original DIY-AID; 2014 Dana Lewis. Algorithm reference still active. |
| **Loop** | iOS | LoopKit + Loop Algorithm | `LoopKit/Loop` + `LoopKit/LoopWorkspace` | Largest iOS DIY user base since 2016. |
| **AndroidAPS / AAPS** | Android | oref0-based | `nightscout/AndroidAPS` | Largest single DIY-AID user base globally (Android side-loading is easier than iOS). |
| **Trio** | iOS | oref0 (Trio variant) | `nightscout/Trio` | Fastest-growing project (created March 2024); Loop fork using oref0 algorithm. |
| **iAPS** | iOS | oref0-based | `Artificial-Pancreas/iAPS` | Loop fork with Apple Watch / Tidepool integrations. |
| **LoopKit** | iOS framework | — | `LoopKit/LoopKit` | Library underlying Loop; not a user-facing app. |

### 1.2 CGM data viewers / sharing platforms

| Project | Platform | Repo | Status |
|---|---|---|---|
| **Nightscout** | Web / Node.js cloud | `nightscout/cgm-remote-monitor` | The "CGM in the cloud" — universal CGM data viewer. Self-hosted via fork → Heroku / Railway / fly.io / etc. |
| **xDrip+** | Android | `NightscoutFoundation/xDrip` (+ `jamorham/xDrip-plus`) | Android CGM app for Dexcom / Libre / many others. Origin of much DIY ecosystem tooling. |
| **xDrip4iOS** | iOS | `JohanDegraeve/xdripswift` | iOS port of xDrip+ functionality. |
| **LoopFollow** | iOS | `loopnlearn/LoopWorkspace` and forks | Watcher / remote-monitor companion to Loop. |

### 1.3 Adjacent ecosystem (commercial-open hybrid)

| Project | Platform | Repo | Notes |
|---|---|---|---|
| **Tidepool** | Web + uploader | `tidepool-org/uploader`, `tidepool-org/blip` | Commercial nonprofit; FDA-cleared Tidepool Loop (regulator-approved version of Loop) launched 2023. Open-source code, regulated product. |
| **Nightguard** | iOS / WatchOS | `nightscout/nightguard` | Apple Watch viewer for Nightscout. |

---

## 2. Headline metrics — May 2026 GitHub snapshot

Sorted by fork count (proxy for active user population for the user-build projects).

| Project | Stars | **Forks** | Contributors | Created | Last push | License | Lang |
|---|---:|---:|---:|---|---|---|---|
| `nightscout/cgm-remote-monitor` (Nightscout) | 2,743 | **73,106** | 182 | 2014-05-22 | 2026-05-02 | AGPL-3.0 | JavaScript |
| `LoopKit/LoopWorkspace` (Loop build wrapper) | 254 | **7,686** | 15 | 2019-07-20 | 2026-05-02 | none | Shell |
| `nightscout/AndroidAPS` (AAPS) | 1,060 | **4,745** | 157 | 2020-09-21 | 2026-05-02 | AGPL-3.0 | Kotlin |
| `nightscout/Trio` | 312 | **1,568** | 55 | 2024-03-02 | 2026-05-02 | MIT | Swift |
| `LoopKit/Loop` | 1,678 | 1,391 | 58 | 2016-05-24 | 2026-03-30 | NOASSERTION | Swift |
| `NightscoutFoundation/xDrip` (xDrip+) | 1,696 | 1,257 | 88 | 2016-09-23 | 2026-04-29 | GPL-3.0 | Java |
| `LoopKit/LoopCaregiver` | 31 | 917 | n/a | n/a | 2026-03-27 | n/a | Swift |
| `Artificial-Pancreas/iAPS` | 236 | **891** | 36 | 2023-03-16 | 2026-05-02 | MIT | Swift |
| `openaps/docs` | 235 | 715 | n/a | n/a | 2026-03-09 | n/a | Markdown |
| `JohanDegraeve/xdripswift` (xDrip4iOS) | 428 | 540 | 40 | 2018-12-02 | 2026-04-19 | GPL-3.0 | Swift |
| `nightscout/share2nightscout-bridge` | 94 | 533 | n/a | n/a | 2026-03-03 | n/a | JavaScript |
| `openaps/oref0` (algorithm reference) | 475 | 403 | 101 | 2015-10-19 | 2026-03-10 | MIT | JavaScript |
| `LoopKit/LoopKit` (framework) | 409 | 399 | n/a | 2016-01-28 | 2026-03-30 | MIT | Swift |
| `jamorham/xDrip-plus` | 362 | 212 | 88 | 2016-01-15 | 2026-04-29 | n/a | Java |
| `nightscout/nightguard` | 275 | 172 | n/a | n/a | 2026-05-01 | n/a | Swift |
| `tidepool-org/uploader` | 128 | 87 | n/a | 2014-06-13 | 2026-04-28 | n/a | JavaScript |

**Core takeaways:**

- **`cgm-remote-monitor` 73,106 forks** is by far the largest fork count — but each fork is a Nightscout *cloud installation*, often shared between multiple family members (parent monitoring child, partner monitoring spouse). Best-estimate active-user-population multiplier: ~1–3 humans per Nightscout fork.
- **`LoopWorkspace` 7,686 forks** is the iOS-Loop build wrapper. Each fork ≈ one DIY-Loop user (because every iOS user must build and re-sign every 7 days for free Apple Developer accounts, or every year for paid). User-population multiplier: ~1.0.
- **`AndroidAPS` 4,745 forks** is the Android side-loading project. AAPS users often install pre-built APKs (which doesn't need a fork), so fork count *understates* user population. User-population multiplier: ~2–4×.
- **`Trio` 1,568 forks** in 791 days = roughly 2 forks/day average — the fastest-growing project. Whether commercial AID rollout (NICE TA943, HMV PG 30) affects DIY adoption is not established by these data.
- **`iAPS` 891 forks** in 1,144 days ≈ 0.8 forks/day — a maturing Loop-fork community.

---

## 3. What can be said about the global DIY-AID population?

Forks are a public proxy with a non-trivial relationship to active users (see §3.1 below). Rather than derive a single point estimate via opinion-based multipliers, the table separates what is **directly observable**, what is **defensibly bounded**, and what is **speculative**.

| Claim | Confidence | Source |
|---|---|---|
| Germany has ~5,800 DIY-AID users (1.7% of 340,000 T1D adults) | **High** | DDG Gesundheitsbericht 2025 / dt-report 2024 survey |
| Global OpenAPS self-report total ≥ 3,262 (March 2024) | **High** | OpenAPS Outcomes opt-in form (`openaps.org/Outcomes`) |
| Total live forks of the major DIY-AID repos = 14,890 | **High** | GitHub API direct count, May 2026 (LoopWorkspace 7,686 + AAPS 4,745 + Trio 1,568 + iAPS 891) |
| Lakshman 2023 multinational survey: 383 participants across 29 countries | **High** | JMIR 2023 (research sample, not a population estimate) |
| Active development across all major projects, May 2026 | **High** | Last-push timestamps; 15–182 contributors per project |
| Global active DIY-AID users **≥ 10,000** | **Defensible** | Germany alone ~5,800 (registry) + Australia, UK, USA, Netherlands have documented communities adding several thousand more — no fork multiplier required |
| Global active DIY-AID users **≤ 50,000** | **Defensible** | Even on the most generous fork-multiplier reading (every iOS fork ≈ 1 user, AAPS multiplier ≈ 5×) the total is bounded here |
| Global active DIY-AID users ≈ 20,000 | **Speculative** | Requires accepting per-project fork-to-user multipliers (Loop/Trio/iAPS ≈ 0.6, AAPS ≈ 3) for which no published data exist |
| Trio is the fastest-growing DIY-AID project (~2 forks/day since launch) | **High** | GitHub API: 1,568 forks in 791 days since 2024-03-02 launch |
| OpenAPS self-report figure systematically undercounts the true global population | **Defensible** | Germany's registry-confirmed 5,800 alone exceeds the global self-report total of 3,262 by ~78%; opt-in surveys with no incentive to register systematically miss users |

The underwriting-relevant point (§6) does not depend on the global headcount, only on the per-applicant fact of whether DIY-AID is used.

### 3.1 Why fork count ≠ active users

GitHub fork count is the best **publicly observable** proxy for the DIY-AID population, but the relationship to active end users is non-bijective in both directions:

**Forks that are NOT active users** (push the multiplier down):
- Dormant forks — clicked once, never built, never used; they persist on GitHub forever
- Exploratory forks by developers studying the code or contributing PRs
- Same-person multiple forks across years
- Auto-forks created by some build/CI tooling

**Active users that are NOT forks** (push the multiplier up):
- **Android APK side-loading** — the dominant AAPS install path. Users obtain pre-built APKs from community Telegram / Facebook / Discord groups and never touch GitHub. AAPS fork count is therefore a **floor**, not a measurement.
- **iOS friend-builds** — one fork can produce one signed `.ipa` distributed to multiple devices (a "buildmaster" community member who builds for several friends; family members on a parent's signed build).
- **Nightscout family co-monitors** — each fork = a single cloud installation, but typically shared by 1–4 humans (patient + spouse + parents).
- **TestFlight / shared signed builds** — newer iOS Loop variants distribute via TestFlight from a centralised build, no per-user fork required.

GitHub does **not** publish clone counts (visible only to repo owners via Insights). Star counts measure endorsement, not usage. Fork count remains the best publicly observable signal — but the multiplier from forks to active users is fundamentally an opinion until at least one project publishes opt-in usage telemetry, which none currently do.

### 3.2 What would be needed to nail this down

- **Opt-in usage telemetry** from one of the major projects (none currently publish this, though OpenAPS Outcomes is the closest)
- **A national DIY-AID registry beyond Germany's DDG** — Sweden NDR, UK NDA, French Entred-3, or Dutch tertiary-centre cohorts could publish equivalent figures
- **A multinational opt-in survey larger than Lakshman 2023** with national-population denominators

---

## 4. Velocity / momentum metrics

### 4.1 Trio (March 2024 launch) — fastest recent growth

Trio was created on **2 March 2024** and reached **1,568 forks by 2 May 2026** — a sustained ~2 forks/day adoption rate over its first two years.

Anecdotal community reports describe Trio absorbing Loop users [unverified; no source].

### 4.2 iAPS (March 2023) — Loop-fork maturation

iAPS reached 891 forks in 1,144 days = ~0.8 forks/day. A more measured curve than Trio, reflecting its earlier launch and overlap with Loop's existing user base.

### 4.3 LoopWorkspace (July 2019) — slow-and-steady

LoopWorkspace reached 7,686 forks in 2,478 days = ~3.1 forks/day on average. The bulk of growth was 2020–2023.

### 4.4 AndroidAPS (September 2020 in current org)

AndroidAPS in `nightscout/AndroidAPS` reached 4,745 forks in 2,051 days = ~2.3 forks/day. The original `MilosKozak/AndroidAPS` repo (predecessor) is no longer actively maintained.

---

## 5. Active development indicators

All major projects show **active May 2026 commits** — none are abandoned:

| Project | Last push | Active? |
|---|---|---|
| nightscout/AndroidAPS | 2026-05-02 | Active |
| nightscout/Trio | 2026-05-02 | Active |
| Artificial-Pancreas/iAPS | 2026-05-02 | Active |
| nightscout/cgm-remote-monitor | 2026-05-02 | Active |
| LoopKit/Loop | 2026-03-30 | Active |
| NightscoutFoundation/xDrip | 2026-04-29 | Active |
| JohanDegraeve/xdripswift | 2026-04-19 | Active |
| openaps/oref0 | 2026-03-10 | Active |

The number of contributors across the main projects (15 to 182) suggests a small but durable global developer community — comparable in size to a mid-sized commercial software team distributed across several volunteer codebases.

---

## 6. Relevance for risk stratification

For a CGM-based score, **DIY-AID adoption signal arrives via two channels**:

1. **DDG-style national registry surveys** — Germany leads (DDG 2025: 1.7% of T1D adults). Other countries lack comparable data.
2. **GitHub fork data** — provides global order-of-magnitude estimates and momentum (Trio's 2-forks-per-day is a leading indicator of mass-market DIY adoption).

Practically:
- A person using AndroidAPS, Loop, Trio or iAPS is **CGM-data-rich and algorithm-modulated**, and could be treated like a commercial-AID user for scoring purposes.
- The CGM data flow is identical (Dexcom / Libre / etc. into the device); only the algorithm and pump-control software differ.
- DIY users typically have above-average engagement (selection effect) and **above-average glycemic outcomes** in published cohort studies (e.g., Nanayakkara 2024 PMC11307222); this is a selection effect, and no DIY-AID mortality or disability data exist.
- A binary "uses AID" feature would include DIY-AID equivalently to commercial AID.

**Risk consideration**: DIY-AID is not regulator-approved as a medical device in any major market. ISPAD 2024 and EASD/ADA position statements remain neutral. What matters for scoring is the CGM-derived metrics (TIR, TBR, CV, GMI), available regardless of whether the AID controller is commercial or DIY.

---

## 7. Reproducibility — how this data was collected

All numbers in §2–§4 of this file are obtained via the `gh` CLI (GitHub REST API) using read-only repository metadata endpoints. To regenerate:

```bash
for repo in openaps/oref0 LoopKit/Loop LoopKit/LoopKit nightscout/AndroidAPS \
            nightscout/Trio Artificial-Pancreas/iAPS NightscoutFoundation/xDrip \
            JohanDegraeve/xdripswift nightscout/cgm-remote-monitor \
            LoopKit/LoopWorkspace jamorham/xDrip-plus; do
  gh api "repos/$repo" --jq '"\(.full_name): stars=\(.stargazers_count) forks=\(.forks_count) created=\(.created_at) pushed=\(.pushed_at)"'
done
```

Contributor counts via the paginated `/contributors?per_page=1` endpoint with the `Link` header `rel="last"` page number.

GitHub does **not** expose **clone counts** publicly — clone metrics are visible only to repository owners via the Insights tab. Star counts are public but represent endorsement, not usage. Fork counts are the best public proxy for active-user populations in this ecosystem because of the build-from-source workflow.

GitLab is not significantly used by this ecosystem; all major projects are GitHub-hosted.

---

## Sources

- OpenAPS Outcomes (3,262+ self-report floor, March 2024). https://openaps.org/outcomes/
- Lakshman et al., JMIR 2023 — Multinational survey, 383 participants across 29 countries. https://www.jmir.org/2023/1/e44002/
- Nanayakkara/Burren et al. 2024 — Australian DIY-APS adult outcomes. https://pmc.ncbi.nlm.nih.gov/articles/PMC11307222/
- DDG Gesundheitsbericht 2025 — Germany 1.7% of T1D adults on DIY-AID (full text consulted).
- Karges et al. *Lancet Diabetes Endocrinol* 2025 — DPV register HCL-vs-open-loop. https://www.thelancet.com/journals/landia/article/PIIS2213-8587(24)00284-5/fulltext
- ISPAD 2024 Clinical Practice Consensus — Diabetes Technologies. https://pmc.ncbi.nlm.nih.gov/articles/PMC11854989/
- Open-source AID international consensus statement. https://www.thelancet.com/journals/landia/article/PIIS2213-8587(21)00267-9/abstract
- Tidepool Loop FDA-cleared (2023, the regulator-approved version of Loop). https://www.tidepool.org/

GitHub repository pages (for live current numbers):

- https://github.com/openaps/oref0
- https://github.com/LoopKit/Loop
- https://github.com/LoopKit/LoopWorkspace
- https://github.com/nightscout/AndroidAPS
- https://github.com/nightscout/Trio
- https://github.com/Artificial-Pancreas/iAPS
- https://github.com/NightscoutFoundation/xDrip
- https://github.com/JohanDegraeve/xdripswift
- https://github.com/nightscout/cgm-remote-monitor

---

*Sibling files: `evidence/cgm_uptake_global.md`, `evidence/aid_uptake_global.md`. This file complements those by quantifying the open-source / DIY part of the ecosystem that national surveys systematically undercount.*
