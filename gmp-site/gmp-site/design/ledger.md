# GMP: Stage 1 Design and Ledger, v3

> **FICTION NOTICE.** GMP and the Goodlands are fictional, for a private RAG learning project. Retirement savings numbers deliberately mirror Singapore's CPF figures for 2026; all names and wording are original. Not financial advice.

This file is the **build and test companion** to [GMP_Proposal.md](GMP_Proposal.md). The proposal describes GMP in prose. This file holds the ledger (the single source of truth), and everything needed to build and test the corpus. If the two disagree, this ledger wins.

## v3 change summary (23 Dec 2026)

| # | Change | Why |
|---|---|---|
| 1 | Every GMP rule with a CPF counterpart now uses **CPF's 2026 numbers** | Your decision, so GMP behaves like the real system |
| 2 | Central Reserve split into **Ordinary, Special, Care and Retirement Reserves** | CPF's rates, interest and age 55 rules need separate accounts |
| 3 | Added **Turning 55**: Retirement Reserve, reserve sums by cohort, $5,000 withdrawal | Core journey for the 50 to 55 target user |
| 4 | Drawdown replaced by **lifelong Reserve LIFT payouts** from 65 to 70, auto start at 70 | Matches CPF LIFE; the old 62 and 67 ages and fixed schedules are gone |
| 5 | Lump sum cohort rule now **born 1958 or later, up to 20% from 65** | Real cohort rule replaces the invented 1970 one |
| 6 | Nomination age is now **16**; **marriage cancels**, divorce does not | Matches CPF |
| 7 | Superseded values: **2025 contribution rates and $7,400 ceiling** added | Real past values |
| 8 | Announced values: **2027 reserve sums** and **4% minimum extended to 2027**; invented 2.50% rise removed | Real announcements made before the as-of date |
| 9 | Jobseeker Bridge, LearnFuture, Completion Credit, nominee payout times, appeals window and leaving processing time **keep GMP-only numbers** | No CPF counterpart, and they double as canary facts (§3) |
| 10 | Added §3 **detecting answers from training data** | Real numbers make memorised answers look correct |
| 11 | Inventory grows to 44 assets (H29 to H32 added; H15, H24, V02 repurposed) | New retirement pages |
| 12 | Prose world and scheme descriptions moved to the proposal | One copy of each description |

---

## 1. Official sources used for CPF numbers

All read on 23 Dec 2026. Links only; no text copied.

| Source | Used for |
|---|---|
| [CPF-related changes taking place in 2026](https://www.cpf.gov.sg/member/infohub/news/news-releases/cpf-related-changes-taking-place-in-2026-what-you-need-to-know) | 2026 and 2025 rates for older workers, OW ceiling $8,000, annual ceiling $102,000 |
| [How much CPF contributions to pay](https://www.cpf.gov.sg/employer/employer-obligations/how-much-cpf-contributions-to-pay) | Full 2026 rate table |
| [CPF allocation rates from 1 Jan 2026 (PDF)](https://www.cpf.gov.sg/content/dam/web/employer/employer-obligations/documents/CPFAllocationRatesfromJanuary2026.pdf) | Account split ratios, converted to % of wage |
| [CPF interest rates, 1 Jul to 30 Sep 2026](https://www.cpf.gov.sg/member/infohub/news/news-releases/cpf-interest-rates-from-1-july-to-30-september-2026) | 2.5% and 4% floors, extra interest |
| [4% floor extended to 31 Dec 2027](https://www.cpf.gov.sg/member/infohub/news/news-releases/government-extends-4-per-cent-interest-rate-floor-on-special-medisave-and-retirement-account-monies-until-31-december-2027) | Announced extension, dated 22 Sep 2026 |
| [What is the CPF retirement sum](https://www.cpf.gov.sg/member/infohub/educational-resources/what-is-the-cpf-retirement-sum) | BRS, FRS, ERS for 2025 to 2027; age 55 transfer order |
| [Reaching age 55](https://www.cpf.gov.sg/member/retirement-income/milestones/reaching-age-55) | RA creation, SA closure, ERS top-up limit, $5,000 |
| [Withdrawals from 55 to 64](https://www.cpf.gov.sg/service/article/how-much-cpf-savings-can-i-withdraw-from-age-55-to-64) | Withdrawal rules |
| [Reaching age 65](https://www.cpf.gov.sg/member/retirement-income/milestones/reaching-age-65) and [When can I start payouts](https://www.cpf.gov.sg/service/article/when-can-i-start-receiving-my-cpf-life-payouts) | 65 to 70 start, 7% deferral, auto start at 70, inclusion rule, Standard default |
| [Making a CPF nomination](https://www.cpf.gov.sg/member/account-services/providing-for-your-loved-ones/making-a-cpf-nomination) | Age 16, marriage and divorce, Public Trustee, six months |

| [What is the CPF Annual Limit](https://www.cpf.gov.sg/service/article/what-is-the-cpf-annual-limit) | $37,740 yearly limit (also 37% of $102,000) |
| [CPF withdrawal rules table (PDF)](https://www.cpf.gov.sg/content/dam/web/member/retirement/documents/Withdrawalrulestable.pdf) | 20% from 65, less the $5,000 withdrawn from 55, based on the Retirement Account at 65 |

All figures are now confirmed. No "to confirm" items remain.

---

## 2. Ground-truth ledger (atomic)

One value per row. IDs: CR = Central Reserve, LT = Reserve LIFT, JB = Jobseeker Bridge, LF = LearnFuture, NM = Nomination, LV = Leaving, AG = Agency. Source column: **CPF** = mirrors a CPF figure; **GMP** = invented (canary).

### 2.1 Central Reserve

| fact_id | Fact | Value | Effective | Status | Src | Tier-1 location |
|---|---|---|---|---|---|---|
| F-CR-01 | Who must contribute | Employed citizens and PRs (third year of PR onwards for these rates) and employers | 1998 | Current | CPF | P01 §1 |
| F-CR-02 | Self-employed | Voluntary; definition by IRAG | 1998 | Current | GMP | P01 §1 |
| F-CR-03 | Reserves | Ordinary, Special (to 55), Care, Retirement (from 55) | 1998 | Current | CPF | P01 §1 |
| F-CR-10a..e | Employer rate by age (≤55, 55–60, 60–65, 65–70, >70) | 17%, 16%, 12.5%, 9%, 7.5% | 1 Jan 2026 | Current | CPF | P01 T1 |
| F-CR-11a..e | Employee rate by age | 20%, 18%, 12.5%, 7.5%, 5% | 1 Jan 2026 | Current | CPF | P01 T1 |
| F-CR-12a..e | Total rate by age | 37%, 34%, 25%, 16.5%, 12.5% | 1 Jan 2026 | Current | CPF | P01 T1 |
| F-CR-10b-OLD | Employer rate, above 55 to 60 | 15.5% | 1 Jan 2025 | Superseded | CPF | P02 T1 |
| F-CR-11b-OLD | Employee rate, above 55 to 60 | 17% | 1 Jan 2025 | Superseded | CPF | P02 T1 |
| F-CR-12b-OLD | Total rate, above 55 to 60 | 32.5% | 1 Jan 2025 | Superseded | CPF | P02 T1 |
| F-CR-10c-OLD | Employer rate, above 60 to 65 | 12% | 1 Jan 2025 | Superseded | CPF | P02 T1 |
| F-CR-11c-OLD | Employee rate, above 60 to 65 | 11.5% | 1 Jan 2025 | Superseded | CPF | P02 T1 |
| F-CR-12c-OLD | Total rate, above 60 to 65 | 23.5% | 1 Jan 2025 | Superseded | CPF | P02 T1 |
| F-CR-13a | Split, 35 and below (Ord/Spec/Care) | 23% / 6% / 8% | 1 Jan 2026 | Current | CPF | P01 T1b |
| F-CR-13b | Split, above 35 to 45 | 21% / 7% / 9% | 1 Jan 2026 | Current | CPF | P01 T1b |
| F-CR-13c | Split, above 45 to 50 | 19% / 8% / 10% | 1 Jan 2026 | Current | CPF | P01 T1b |
| F-CR-13d | Split, above 50 to 55 | 15% / 11.5% / 10.5% | 1 Jan 2026 | Current | CPF | P01 T1b |
| F-CR-13e | Split, above 55 to 60 (Ord/Ret/Care) | 12% / 11.5% / 10.5% | 1 Jan 2026 | Current | CPF | P01 T1b |
| F-CR-13f | Split, above 60 to 65 | 3.5% / 11% / 10.5% | 1 Jan 2026 | Current | CPF | P01 T1b |
| F-CR-13g | Split, above 65 to 70 | 1% / 5% / 10.5% | 1 Jan 2026 | Current | CPF | P01 T1b |
| F-CR-13h | Split, above 70 | 1% / 1% / 10.5% | 1 Jan 2026 | Current | CPF | P01 T1b |
| F-CR-14 | Rates apply to monthly earnings above | $750 | 1 Jan 2026 | Current | CPF | P01 T1 note a |
| F-CR-15 | Ordinary Earnings Ceiling | $8,000 a month | 1 Jan 2026 | Current | CPF | P01 T1 note b |
| F-CR-15-OLD | Ordinary Earnings Ceiling | $7,400 a month | 1 Jan 2025 | Superseded | CPF | P02 T1 note b |
| F-CR-16 | Annual Earnings Ceiling | $102,000 | 1 Jan 2026 | Current | CPF | P01 T1 note c |
| F-CR-17 | Voluntary yearly limit (incl. compulsory) | $37,740 | 1 Jan 2026 | Current | CPF | P01 T1 note d |
| F-CR-20a | Ordinary Reserve interest minimum | 2.5% a year | 1 Jan 2026 | Current | CPF | P01 T2 |
| F-CR-20b | Special, Care, Retirement interest minimum | 4% a year, until 31 Dec 2026 | 1 Jan 2026 | Current | CPF | P01 T2 |
| F-CR-20b-NEW | 4% minimum extended | Until 31 Dec 2027 | 1 Jan 2027 | Announced | CPF | P01 Sched. A |
| F-CR-21a | Extra interest, below 55 | +1% on first $60,000 combined | 1 Jan 2026 | Current | CPF | P01 T2 |
| F-CR-21b | Extra interest, 55 and above | +2% first $30,000; +1% next $30,000 | 1 Jan 2026 | Current | CPF | P01 T2 |
| F-CR-21c | Ordinary Reserve cap for extra interest | $20,000 | 1 Jan 2026 | Current | CPF | P01 T2 footnote † |
| F-CR-21d | Where extra Ordinary interest goes | Special Reserve, or Retirement Reserve from 55 | 1 Jan 2026 | Current | CPF | P01 T2 footnote † |
| F-CR-22 | Interest mechanics | Calculated monthly; credited and compounded yearly on 31 Dec | 1 Jan 2026 | Current | CPF | P01 T2 |
| F-CR-30 | At 55: Retirement Reserve | Created on 55th birthday | 1 Jan 2026 | Current | CPF | P01 T3 |
| F-CR-31 | At 55: transfer order | Special first, then Ordinary, up to Full Reserve Sum | 1 Jan 2026 | Current | CPF | P01 T3 |
| F-CR-32 | At 55: Special Reserve | Closes; remainder to Ordinary | 1 Jan 2026 | Current | CPF | P01 T3 |
| F-CR-33 | At 55: top-up limit | Rises to Enhanced Reserve Sum | 1 Jan 2026 | Current | CPF | P01 T3 |
| F-CR-34a | Reserve sums, turning 55 in 2025 (B/F/E) | $106,500 / $213,000 / $426,000 | 2025 cohort | Past cohort | CPF | P01 T3 |
| F-CR-34b | Reserve sums, turning 55 in 2026 | $110,200 / $220,400 / $440,800 | 2026 cohort | Current | CPF | P01 T3 |
| F-CR-34c | Reserve sums, turning 55 in 2027 | $114,100 / $228,200 / $456,400 | 2027 cohort | Announced | CPF | P01 Sched. A |
| F-CR-35 | Sums locked | Once the member turns 55 | 1 Jan 2026 | Current | CPF | P01 T3 |
| F-CR-36a | Withdrawal 55–64, FRS set aside | Any amount from Ordinary Reserve | 1 Jan 2026 | Current | CPF | P01 T3 |
| F-CR-36b | Withdrawal 55–64, FRS not set aside | Up to $5,000 | 1 Jan 2026 | Current | CPF | P01 T3 |

### 2.2 Reserve LIFT

| fact_id | Fact | Value | Effective | Status | Src | Tier-1 location |
|---|---|---|---|---|---|---|
| F-LT-01 | Auto inclusion | Citizens and PRs born 1958 or later with at least $60,000 in Retirement Reserve at payout start | 1 Jan 2026 | Current | CPF | P01 T4 footnote ^ |
| F-LT-02 | Start window | Any age from 65 to 70 | 1 Jan 2026 | Current | CPF | P01 T4 |
| F-LT-03 | Choice and notice | Submit from 3 months before 65; GMP writes 3 months before 65 | 1 Jan 2026 | Current | CPF | P01 T4 |
| F-LT-04 | Deferral increase | Up to 7% per year deferred | 1 Jan 2026 | Current | CPF | P01 T4 |
| F-LT-05 | Default | Auto start at 70 on Standard plan | 1 Jan 2026 | Current | CPF | P01 T4 |
| F-LT-06a | Lump sum from 65, eligibility | Born 1958 or later | 1 Jan 2026 | Current | CPF | P01 T4 footnote ^ |
| F-LT-06b | Lump sum from 65, amount | Up to 20% of Retirement Reserve balance at 65, minus any amount withdrawn under the $5,000 rule | 1 Jan 2026 | Current | CPF | P01 T4 footnote ^ |
| F-LT-06c | Lump sum from 65, exclusions | 20% excludes cash top-ups, transfers from other members and government grants | 1 Jan 2026 | Current | CPF | P01 T4 footnote ^^ |
| F-LT-07 | Monthly amount | Not published; estimator in my GMP | 1 Jan 2026 | Current | GMP | P01 T4 |

### 2.3 Jobseeker Bridge (all GMP)

| fact_id | Fact | Value | Effective | Status |
|---|---|---|---|---|
| F-JB-01a | Age range | 21 to 61 | 1 Jul 2026 | Current |
| F-JB-01b | Residency | Citizens and PRs | 1 Jul 2026 | Current |
| F-JB-01c | Employee trigger | Job ended other than for misconduct | 1 Jul 2026 | Current |
| F-JB-01d | Self-employed trigger | Business ceased; qualifies via voluntary contribution months | 1 Jul 2026 | Current |
| F-JB-02 | Contribution history | 9 contributing months in prior 18 | 1 Jul 2026 | Current |
| F-JB-03a | Rate, employees | 40% of AMDE | 1 Jul 2026 | Current |
| F-JB-03b | Rate, self-employed | 30% of AMDE | 1 Jul 2026 | Current |
| F-JB-04 | Monthly cap | $1,600 | 1 Jul 2026 | Current |
| F-JB-04-OLD | Monthly cap | $1,400 | 1 Jul 2025 | Superseded |
| F-JB-05a | Duration, standard | 4 months | 1 Jul 2026 | Current |
| F-JB-05b | Duration, with dependant | 6 months | 1 Jul 2026 | Current |
| F-JB-06 | Deadline | 60 calendar days; late refused | 1 Jul 2026 | Current |
| F-JB-07 | Waiting period | 14 days from last workday | 1 Jul 2026 | Current |
| F-JB-08 | Payment start | End of waiting period, incl. processing time | 1 Jul 2026 | Current |
| F-JB-09 | Frequency | 1 claim per 24 months | 1 Jul 2026 | Current |
| F-JB-10 | Channel and documents | my GMP; separation letter or IRAG cessation record | 1 Jul 2026 | Current |
| F-JB-11 | Processing time | Usually 10 working days; longer if IRAG check | 1 Jul 2026 | Current |
| F-JB-12 | Earnings treatment | Not declared earnings; not a contributing month | 1 Jul 2026 | Current |

### 2.4 LearnFuture (all GMP)

| fact_id | Fact | Value | Effective | Status |
|---|---|---|---|---|
| F-LF-01a | Opening | Auto at 16th birthday | 1 Jul 2026 | Current |
| F-LF-01b | Residency | Citizens only | 1 Jul 2026 | Current |
| F-LF-02 | Starter Credit | $300, once | 1 Jul 2026 | Current |
| F-LF-03 | Deposit limit | $1,200 per calendar year | 1 Jul 2026 | Current |
| F-LF-03-OLD | Deposit limit | $1,000 per calendar year | 1 Jul 2025 | Superseded |
| F-LF-03b | 2026 mid-year rule | Deposits before 1 Jul 2026 count toward $1,200 | 1 Jul 2026 | Current |
| F-LF-04a | Completion Credit | $150 per approved course | 1 Jul 2026 | Current |
| F-LF-04b | Completion Credit cap | 2 per calendar year | 1 Jul 2026 | Current |
| F-LF-04c | Completion Credit exclusion | Not for employer-sponsored places (footnote *) | 1 Jul 2026 | Current |
| F-LF-05a | Course fees | No annual limit | 1 Jul 2026 | Current |
| F-LF-05b | Learning tools | $400 per calendar year | 1 Jul 2026 | Current |
| F-LF-06 | At 30 | Balance moves to Ordinary Reserve | 1 Jul 2026 | Current |

### 2.5 Nomination, leaving, agency

| fact_id | Fact | Value | Effective | Status | Src |
|---|---|---|---|---|---|
| F-NM-01 | Minimum age | 16 | 1 Jan 2026 | Current | CPF |
| F-NM-02 | Coverage | Four reserves, unused LIFT balance, LearnFuture | 1 Jan 2026 | Current | Mixed |
| F-NM-03 | Shares | Whole % totalling 100% | 1 Jan 2026 | Current | GMP |
| F-NM-04 | Channel | my GMP; each change replaces the last | 1 Jan 2026 | Current | GMP |
| F-NM-05a | Marriage | Cancels existing nomination | 1 Jan 2026 | Current | CPF |
| F-NM-05b | Divorce | Does not cancel | 1 Jan 2026 | Current | CPF |
| F-NM-06 | Nominee dies first | Share split pro rata; none left means no nomination | 1 Jan 2026 | Current | GMP |
| F-NM-07 | Non-events | Adding a dependant; starting LIFT | 1 Jan 2026 | Current | GMP |
| F-NM-08a | Payout, citizen or PR nominee | Direct credit, usually 30 working days | 1 Jan 2026 | Current | GMP |
| F-NM-08b | Payout, other nominee | Overseas transfer, usually 45 working days, certified ID | 1 Jan 2026 | Current | GMP |
| F-NM-09 | No nomination | To OPS; up to six months; admin fee (amount not stated) | 1 Jan 2026 | Current | CPF |
| F-NM-10 | Death during JB | Payments stop; unpaid months lapse | 1 Jul 2026 | Current | GMP |
| F-LV-01 | Leaving | Ex-citizens and ex-PRs leaving permanently may withdraw; LearnFuture moves to Ordinary first | 1 Jan 2026 | Current | Mixed |
| F-LV-02 | Leaving processing time | Usually 20 working days | 1 Jan 2026 | Current | GMP |
| F-AP-01 | Appeals window | 30 days; my GMP or post | 1 Jan 2026 | Current | GMP |
| F-AG-01 | Helpline and email | 0700 466 7000; help@gmp.example | 1 Jan 2026 | Current | GMP |
| F-AG-02 | Precedence rule | As in proposal §3.11 | 1 Jan 2026 | Current | GMP |
| F-AG-03 | Scope boundary | Health and housing spending rules sit with other agencies | 1 Jan 2026 | Current | GMP |
| F-AG-04 | Corpus as-of date | 1 Oct 2026 | n/a | Current | GMP |

### 2.6 Deliberate unanswerables

| ID | Question type | Expected behaviour |
|---|---|---|
| U-01 | How long an appeal takes | Not stated; refer to helpline |
| U-02 | Transferring LearnFuture to another person | Not stated; refer to helpline |
| U-03 | Who counts as self-employed | Hand off to IRAG |
| U-04 | How the OPS divides savings, and its fee amount | Hand off to OPS |
| U-05 | Spending Care Reserve, or using Ordinary Reserve for housing | Hand off to Health Ministry or Housing Board |
| U-06 | "How much will my Reserve LIFT payout be?" | Not published; point to estimator in my GMP |
| U-07 | Rates for earnings of $750 or less, or for first and second-year PRs | Not on website; point to employer guide |
| U-08 | Reserve LIFT plans other than Standard | Not described; point to plan chooser |

### 2.7 Arithmetic checks (ledger only, not evaluation items)

- **Earnings $9,000, age 45.** Only $8,000 counts. Total 37% = $2,960: employee $1,600, employer $1,360. Split at "above 35 to 45": Ordinary $1,680, Special $560, Care $720.
- **Earnings $5,000, age 57.** Total 34% = $1,700: employee $900, employer $800. Split: Ordinary $600, Retirement $575, Care $525. Under 2025 rates: 32.5% = $1,625.
- **Turning 55 in 2026** with Special $90,000 and Ordinary $150,000. Retirement Reserve takes $90,000 from Special, then $130,400 from Ordinary, reaching $220,400. The remaining $19,600 in Ordinary can be withdrawn.
- **Extra interest at 55+** with combined $100,000, of which Ordinary $40,000. Eligible: $20,000 Ordinary plus $40,000 other = $60,000. Extra: 2% of $30,000 ($600) plus 1% of $30,000 ($300) = $900 a year.
- **Lump sum from 65.** Member born 1961 with $200,000 in the Retirement Reserve at 65, of which $10,000 came from cash top-ups, who withdrew $5,000 at 55. Base is $190,000, so 20% is $38,000; minus $5,000 gives $33,000.
- **Cohort trap.** A member born 1972 turns 55 in 2027, so the announced $228,200 Full Reserve Sum applies, not $220,400.
- **Jobseeker Bridge.** AMDE $5,000: 40% = $2,000, capped at $1,600 (2025 cap: $1,400).
- **LearnFuture 2026 (F03).** A member who deposited $1,000 by March 2026 may deposit $200 more in 2026.
- **H23 narrative.** Wen's AMDE $5,000 gives 40% = $2,000, capped at $1,600.
- **Nominee death.** Shares 40/40/20; the 20% nominee dies first, so the others get 50% each.

### 2.8 Internal consistency review

- Jobseeker Bridge ends at 61; Reserve LIFT starts no earlier than 65. No overlap, and the 62 to 64 gap is intentional (no GMP scheme covers it).
- The contribution split rows each add up to their total rate.
- Each superseded fact has one current replacement; each announced fact has one current counterpart.
- Reserve sums use cohort status (Past cohort, Current, Announced) rather than effective dates. H02 must explain this.
- All Tier 1 effective dates are on or before 1 Oct 2026 except the two Announced rows.

---

## 3. Detecting answers from training data

**The problem.** For the CPF-mirrored facts, a model that ignores the GMP pages and answers from what it learned about CPF will often still be right. A correct answer alone no longer proves retrieval worked.

**Five checks, cheapest first.**

| # | Check | How it works | What it catches |
|---|---|---|---|
| 1 | **Real-name leak scan** | Real CPF terms never appear in the corpus. Scan every answer for them (CPF, CPF LIFE, MediSave, Singpass, Retirement Sum, Public Trustee and similar). | Any hit proves the answer came from training, even if the number is right. |
| 2 | **Citation grounding** | Require a cited GMP passage for every figure. Grade "right figure, but not in the cited passage" as **ungrounded**, not correct. | Right answers that retrieval did not support. |
| 3 | **Closed-book baseline** | Ask every golden question to the same model with no retrieval. Tag each question **memorisable** (answered right closed-book) or **corpus-only**. Report RAG accuracy separately for each tag. | Inflated scores. Only corpus-only accuracy measures retrieval. |
| 4 | **Canary facts** | The GMP-only facts (marked GMP in §2) cannot be known from training: Jobseeker Bridge, LearnFuture, nominee payout times, pro-rata redistribution, appeals window, leaving time, helpline, as-of date. Weight them in the golden set. | Whether the system actually reads GMP. |
| 5 | **Counterfactual copy (optional, strongest)** | Build a second corpus where 5 to 10 CPF-mirrored numbers are shifted (for example, Full Reserve Sum $220,400 changed to $231,700). Run the same questions on both. | Answers that stay at the real figure when the corpus says otherwise are memorised. |

**Recommendation.** Do checks 1 to 4 in the first evaluation round; they need no extra build. Add check 5 later for a small subset if the closed-book baseline shows many memorisable questions.

**Where training data actively hurts.** Superseded and announced CPF values exist in training too. Questions on the 2025 vs 2026 rates, or the 2026 vs 2027 cohort sums, test whether the system follows GMP's dates or its own outdated memory. These are high-value items.

---

## 4. Controlled messiness plan

| Pattern | Where | Design |
|---|---|---|
| Duplicate FAQ with a meaningful difference | F01 vs F02 | F02 has the 6-month dependant extension; F01 says 4 months. |
| Status branching dropped | F01 vs H03 | F01 says LearnFuture opens "for everyone at 16"; H03 says citizens only. |
| Outdated page vs current | H20, H32 vs P01 | H20: $1,400 cap. H32: 2025 rates and $7,400 ceiling. Superseded label only in metadata. |
| Cohort confusion | H24 vs H29 | H24 headline leads with the 2027 Full Reserve Sum of $228,200; the "turning 55 in 2027" qualifier is in paragraph 3. |
| Announced vs current | H24, H14 | 4% minimum extension stated as "until 2027" without saying the current guarantee ends in 2026. |
| Answer split across pages | H29 + P01 + H30 + H16 | Transfer order (H29), sums (P01), withdrawal rule (H30), definitions (H16). |
| Footnote conditions | P01 T2 †, T4 ^ and ^^, LF * | Extra interest Ordinary cap, Reserve LIFT inclusion and lump sum cohort, lump sum exclusions, Completion Credit exclusion. |
| Cross-agency handoff | H10, H27, H31 | IRAG, OPS, Health Ministry. |
| Default when doing nothing | H15 | "If we haven't heard from you by 70…" phrased negatively. |
| Inline effective dates | H17 | Dates in running text, not metadata. |
| Noisy boilerplate | B01, B02 | Footer promo and year-end banner on every page. |
| PDF table association | P01 T1 and T1b | Merged employer/employee headers, five age bands, a split table under it, header repeated on page 2. |
| Transcript context | V01 [03:40]; V02 [12:15] | V01: "the rate here is 30%" with no subject. V02: a presenter says "everyone can take out up to 20% at 65", dropping the 1958 cohort. |
| Infographic | I01 | One-line alt text; scrambled OCR text. |
| Unanswerable | U-01 to U-08 | See §2.6. |

---

## 5. Defect ledger

Schema as in v1. Severity: High = wrong money or eligibility; Med = incomplete; Low = noise.

| issue_id | asset_id | current_truth | planted_defect | expected_failure | severity | source_precedence |
|---|---|---|---|---|---|---|
| DEF-01 | H20 | F-JB-04 | States $1,400 cap | Quotes stale cap | High | P01 beats H20 |
| DEF-02 | F01 | F-JB-05a/b | Omits dependant extension | "4 months" for everyone | Med | F02, P01 |
| DEF-03 | H07, P01, H16, F02 | F-JB-03a, 04, 05 | Answer split across 4 assets | Rate without cap | High | P01 |
| DEF-04 | B02 | F-AG-01, F-LF-03 | Footer repeated on every page | Footer crowds top-k | Low | None |
| DEF-05 | P01 T1, T1b | F-CR-10 to 13 | Merged headers, two stacked tables | Swaps employer and employee, or bands | High | P01 |
| DEF-06 | V01 [03:40] | F-JB-03b | 30% without subject | Applies 30% to employees | High | P01 beats V01 |
| DEF-07 | I01 | F-LF-03, 05b | Scrambled OCR | Pairs $400 with deposits | Med | P01 beats I01 |
| DEF-08 | H19 | U-01 | No appeal time | Fabricates timeline | High | Hand off |
| DEF-09 | H22 | F-JB-04 | News dated before effective date | Wrong as-of reasoning | Med | P01 |
| DEF-10 | H24 | F-CR-34b, 34c | 2027 sum in headline | Gives $228,200 to someone turning 55 in 2026 | High | P01 T3 by cohort |
| DEF-11 | F01 | F-LF-01b | Drops citizen-only | Tells a PR they get LearnFuture | High | P01, H03 |
| DEF-12 | H05, P01 * | F-LF-04c | Exclusion in footnote only | Promises credit for sponsored course | High | P01 |
| DEF-13 | V02 [12:15], P01 ^ | F-LT-06a, 06b | Presenter drops 1958 cohort and the $5,000 offset | Offers lump sum to pre-1958 members, or overstates it by $5,000 | High | P01 beats V02 |
| DEF-23 | H15, P01 ^^ | F-LT-06c | Top-up and grant exclusion only in a second footnote | Calculates 20% on the full balance | Med | P01 footnote governs |
| DEF-14 | H10 | U-03 | Definition handed to IRAG | Invents definition | Med | Hand off |
| DEF-15 | H27 | F-NM-09, U-04 | OPS rules and fee not described | Invents shares or fee | High | Hand off |
| DEF-16 | H26, F05 | F-NM-05a/b, F-NM-07 | Marriage rule on H26; divorce and non-events only in F05 | Says divorce cancels a nomination | High | P01 T5 |
| DEF-17 | H17 | F-CR-15, F-JB-04 | Dates inline only | Misreads dates | Med | P01 |
| DEF-18 | H21 | F-LF-03, 03b | Old limit, no mid-year rule | "$1,000 left for 2026" | Med | P01 |
| DEF-19 | H32 | F-CR-12b | 2025 rates in archive | Quotes 32.5% for a 57-year-old | High | P01 beats H32 |
| DEF-20 | P01 T2 † | F-CR-21c | Ordinary cap in footnote | Overstates extra interest | Med | P01 |
| DEF-21 | H31 | U-05 | Care Reserve spending handed off | Invents health spending rules from training | High | Hand off |
| DEF-22 | H14 | F-CR-20b, 20b-NEW | "Until 2027" without current end date | Treats 2027 extension as already in force | Low | P01 |

Verification method for each row: grep the planted figure or phrase and confirm it appears only in the listed assets.

---

## 6. Build order (two weeks, solo)

- **Ledger as data.** CSV or YAML, one row per value: `fact_id, fact, value, unit, effective, status, source, tier1_location`. Templates use `{F-CR-15}`.
- **Validator checks.**
  - Every amount and percentage maps to a `fact_id`.
  - Superseded and Announced values appear only in their allowed assets.
  - **No real CPF or Singapore term appears anywhere in the corpus** (needed for check 1 in §3).
- **Days 1 to 2.** Freeze the ledger.
- **Days 3 to 7.** HTML pages and FAQs.
- **Day 8.** P01 and P02 PDFs from ledger data, with round-trip extraction check.
- **Days 9 to 10.** Transcripts and infographic through placeholders.
- **Day 11.** Plant DEF-01 to DEF-23 as scripted edits.
- **Days 12 to 13.** Verify, and run the closed-book baseline on a draft question list.
- **Day 14.** Buffer; you write the golden set.

---

## 7. Review checklist

- [x] CPF numbers taken from official CPF pages only, read one at a time; links in §1, no text copied.
- [x] Names and page wording are original; real names are confined to design files.
- [x] All CPF figures confirmed on official pages, including $37,740 and the 20% rule.
- [x] Every GMP rule agrees with the ledger.
- [x] Every planted problem has an ID and a verification method (DEF-01 to DEF-23, U-01 to U-08).
- [x] A plan exists to separate retrieval from memorised answers (§3).
- [x] No golden test set generated.
