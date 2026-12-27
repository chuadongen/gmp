# GMP (Government Money Place): Proposal

> **FICTION NOTICE.** GMP and the Goodlands are fictional, created for a private learning project. GMP's retirement savings numbers deliberately follow Singapore's CPF figures for 2026, so the system behaves realistically. All names, page wording and every other detail are original. In this document "$" means Goodlands dollaroos, valued one to one with the real figures they mirror. Nothing here is financial advice, and nothing here should be used to plan real CPF decisions.

## Contents

1. What GMP is
2. Agency information
3. Policies
4. Website layout
5. Page guide
6. Name and number reference: CPF counterparts
7. Related files

---

## 1. What GMP is

**GMP (Government Money Place)** is the fictional national savings agency of **the Goodlands**. It collects compulsory savings from working citizens and permanent residents, grows them with interest, prepares members for retirement at 55, and pays a lifelong monthly income from 65. It also bridges income between jobs, gives young citizens a learning wallet, and makes sure savings reach the right people when a member dies.

**Why GMP exists in this project.** GMP is the subject of a fictional website corpus. That corpus will be used to test a retrieval-augmented (RAG) knowledge base called Almanac. The main user it is designed around is an **employee aged 50 to 55 approaching their 55th birthday**, who faces their first large, hard-to-reverse retirement decisions under rules they don't fully understand.

**Design principles.**

- **Real numbers, original world.** Where a GMP rule has a CPF counterpart, GMP uses CPF's 2026 ages, rates, limits and amounts. Names and page wording are original. Schemes with no CPF counterpart keep invented numbers.
- **Real names stay out of the website.** GMP pages only ever use GMP names. Real CPF and Singapore terms appear only in this document and the design file.
- **Life moments first.** The website is organised around moments in a person's life, not around account types.
- **One source of truth.** Every rule in §3 comes from the fact ledger in the design file (see §7). Pages never state a figure that is not in the ledger.
- **A fixed point in time.** The whole website describes the Goodlands as it stands on **1 Oct 2026**, the corpus as-of date.

---

## 2. Agency information

### 2.1 The Goodlands

| Item | Detail |
|---|---|
| Country | The Goodlands, a mid-sized coastal federation |
| Capital | Port Aldis |
| Currency | The dollaroo, written with the symbol $ |
| Time zone | Goodlands time |
| National digital ID | GoodPass, used to sign in to government services |

### 2.2 GMP at a glance

| Item | Detail |
|---|---|
| Full name | Government Money Place (GMP) |
| Founded | 1998, under the fictional *Common Savings Act* |
| Mission | Help every member save steadily, retire with a lifelong income, get through changes in work, keep learning, and look after the people they leave behind |
| What it runs | Central Reserve and its four reserves, Reserve LIFT payouts, Jobseeker Bridge Support, LearnFuture Account, Nomination, and withdrawals on leaving the Goodlands |
| What it does not explain | How Care Reserve savings are spent on healthcare, and how Ordinary Reserve savings are used for housing. Those rules belong to the Goodlands health and housing agencies. |
| Online service | my GMP, signed in with GoodPass |
| Helpline | 0700 466 7000, Monday to Friday, 08:30 to 17:30 Goodlands time |
| Email | help@gmp.example (`.example` is a reserved domain and never resolves) |

### 2.3 Brand voice

- Plain, second person and short ("You can…", "If you…").
- Every rules page shows an "Effective from" date.
- Exact amounts, always written in full with the $ symbol.
- Every page footer carries a fraud warning.

### 2.4 Partner agencies (referenced, not part of the website)

| Agency | Role in relation to GMP |
|---|---|
| Inland Revenue Authority of the Goodlands (IRAG) | Decides who counts as self-employed, receives income declarations, records business cessations |
| Office of the Public Steward (OPS) | Distributes the savings of members who die without a valid nomination, under succession law |
| Goodlands Health Ministry | Sets the rules for spending Care Reserve savings |
| Goodlands Housing Board | Sets the rules for using Ordinary Reserve savings on housing |

GMP's website names these agencies and links to them, but it does not explain their rules.

### 2.5 Who GMP serves

| Status | Central Reserve | Jobseeker Bridge | LearnFuture | Nomination |
|---|---|---|---|---|
| Citizen | Must contribute if employed | Eligible if criteria are met | Opened automatically at 16 | May nominate from 16 |
| Permanent resident (PR) | Must contribute if employed | Eligible if criteria are met | Not eligible | May nominate from 16 |
| Foreign worker | Not covered | Not eligible | Not eligible | Not applicable |

A **member** is any citizen or PR who holds a GMP account. The contribution rates in §3.2 apply to citizens and to PRs from their third year of PR status. Lower rates for PRs in their first two years are set out in an employer guide that is not part of the website.

---

## 3. Policies

All policies below are current on 1 Oct 2026 unless marked otherwise.

### 3.1 Central Reserve: how savings are held

Each member's **Central Reserve** is made up of four reserves.

| Reserve | When it exists | Main purpose | Interest (2026) |
|---|---|---|---|
| Ordinary Reserve | From first contribution | Flexible savings, including housing (rules set by the Housing Board) | 2.5% a year |
| Special Reserve | From first contribution until age 55 | Retirement | 4% a year |
| Care Reserve | From first contribution | Healthcare (rules set by the Health Ministry) | 4% a year |
| Retirement Reserve | Created on the 55th birthday | Retirement income | 4% a year |

### 3.2 Contributions

**Who contributes**

- Employed citizens and PRs, together with their employers, must contribute.
- Self-employed citizens and PRs may contribute voluntarily. Who counts as self-employed is decided by the IRAG.

**Contribution rates for monthly earnings above $750** (from 1 Jan 2026, by age)

| Age | Employer | Employee | Total | To Ordinary | To Special or Retirement* | To Care |
|---|---|---|---|---|---|---|
| 55 and below | 17% | 20% | 37% | see split below | see split below | see split below |
| Above 55 to 60 | 16% | 18% | 34% | 12% | 11.5% | 10.5% |
| Above 60 to 65 | 12.5% | 12.5% | 25% | 3.5% | 11% | 10.5% |
| Above 65 to 70 | 9% | 7.5% | 16.5% | 1% | 5% | 10.5% |
| Above 70 | 7.5% | 5% | 12.5% | 1% | 1% | 10.5% |

\* Special Reserve up to age 55, Retirement Reserve after.

**How the 37% is split for members aged 55 and below**

| Age | To Ordinary | To Special | To Care |
|---|---|---|---|
| 35 and below | 23% | 6% | 8% |
| Above 35 to 45 | 21% | 7% | 9% |
| Above 45 to 50 | 19% | 8% | 10% |
| Above 50 to 55 | 15% | 11.5% | 10.5% |

- **Ordinary Earnings Ceiling.** Contributions on monthly earnings apply only to the first **$8,000** (from 1 Jan 2026; it was $7,400 in 2025).
- **Annual Earnings Ceiling.** Contributions apply to total yearly earnings, including bonuses, of up to **$102,000**.
- **Rates for 2025 (superseded).** Above 55 to 60: employer 15.5%, employee 17% (32.5% total). Above 60 to 65: employer 12%, employee 11.5% (23.5% total). Other bands are unchanged.
- **Lower earnings.** Reduced rates for monthly earnings of $750 or less are set out in the employer guide, not on the website.
- **Voluntary contributions.** Members may contribute voluntarily, up to a combined yearly limit of **$37,740** including any compulsory contributions.

### 3.3 Interest

- **Base rates.** Ordinary Reserve earns 2.5% a year. Special, Care and Retirement Reserves earn 4% a year. These are minimum rates guaranteed until 31 Dec 2026.
- **Announced.** On 22 Sep 2026 the Goodlands Government extended the 4% minimum for Special, Care and Retirement Reserves to **31 Dec 2027**.
- **Extra interest, members below 55.** An extra 1% a year on the first $60,000 of combined balances. No more than $20,000 of that can come from the Ordinary Reserve.
- **Extra interest, members 55 and above.** An extra 2% a year on the first $30,000 of combined balances, and an extra 1% on the next $30,000. No more than $20,000 can come from the Ordinary Reserve.
- Extra interest earned on Ordinary Reserve savings is paid into the Special Reserve, or the Retirement Reserve from 55.
- **How it is paid.** Interest is calculated monthly and credited and compounded once a year, on 31 Dec.

### 3.4 Turning 55

On the member's 55th birthday:

1. A **Retirement Reserve** is created.
2. Savings move into it, Special Reserve first and then Ordinary Reserve, until it reaches the member's **Full Reserve Sum**.
3. The Special Reserve closes. Anything left in it moves to the Ordinary Reserve.
4. The most others can top up the member's Retirement Reserve rises to the **Enhanced Reserve Sum**.
5. Contribution rates fall to the "above 55" bands.

**Reserve sums, fixed by the year the member turns 55**

| Turns 55 in | Basic Reserve Sum | Full Reserve Sum | Enhanced Reserve Sum | Status |
|---|---|---|---|---|
| 2025 | $106,500 | $213,000 | $426,000 | Past cohort |
| 2026 | $110,200 | $220,400 | $440,800 | Current |
| 2027 | $114,100 | $228,200 | $456,400 | Announced |

A member's reserve sums are locked once they turn 55.

**Withdrawals from 55 to 64**

- If the Full Reserve Sum has been set aside, the member may withdraw any amount from their Ordinary Reserve.
- If it has not, the member may still withdraw up to **$5,000**.

### 3.5 Reserve LIFT payouts (lifelong retirement income)

Reserve LIFT (Later-life Income From Thrift) pays a monthly income for life from the Retirement Reserve.

- **Who is included automatically.** Citizens and PRs born in **1958 or later** with at least **$60,000** in their Retirement Reserve when payouts start.
- **When payouts start.** Any time from **65 to 70**, chosen by the member. A member can submit their choice from three months before turning 65, when GMP writes to them.
- **Deferring.** Each year of deferral raises the monthly payout by up to **7%**.
- **If the member does nothing.** Payouts start automatically at **70**, on the Standard plan.
- **Plan.** Standard is the default plan. GMP's website does not describe the other plans; members are directed to the plan chooser in my GMP.
- **Lump sum from 65.** Members born in 1958 or later may withdraw up to **20%** of their Retirement Reserve balance at 65, minus any amount already withdrawn under the $5,000 rule from 55. The 20% is worked out excluding cash top-ups, transfers from other members and government grants.
- **Monthly amount.** The payout depends on the member's balance and plan. GMP does not publish a formula; members are directed to the payout estimator in my GMP.

### 3.6 Jobseeker Bridge Support (income bridge between jobs)

These numbers are GMP's own. The real counterpart is not run by CPF.

**Who qualifies**

- Citizens and PRs aged 21 to 61 whose job ended for any reason other than dismissal for misconduct.
- Self-employed citizens and PRs in the same age range whose business has ceased. They qualify only through months in which they made voluntary contributions.
- In both cases, at least 9 contributing months in the 18 months before the last workday.

**How much and for how long**

| Item | Rule |
|---|---|
| Rate, employees | 40% of average monthly declared earnings (AMDE) |
| Rate, self-employed | 30% of AMDE |
| Monthly cap | $1,600 (effective 1 Jul 2026; the earlier cap of $1,400 is superseded) |
| Duration | 4 months, or 6 months with at least one dependant |
| Frequency | One claim per 24 months, counted from the first payment of the previous claim |

**Applying**

- Apply through my GMP within 60 calendar days after the last workday. Late applications are refused.
- Upload the last employer's separation letter, or the IRAG's business cessation record if self-employed.
- A 14-day waiting period runs from the last workday. Approved claims are paid from the end of the waiting period, including any processing time.
- Decisions are usually made within 10 working days. Cases needing IRAG verification can take longer.

**Interaction with Central Reserve.** Jobseeker Bridge payments are not declared earnings. No contributions are made on them, and a month paid only by Jobseeker Bridge is not a contributing month.

### 3.7 LearnFuture Account (youth learning wallet)

These numbers are GMP's own. The real counterparts are not run by CPF.

| Item | Rule |
|---|---|
| Who and when | Opened automatically on a citizen's 16th birthday. PRs are not eligible. |
| Starter Credit | $300, credited once when the account opens |
| Personal deposits | Up to $1,200 per calendar year (effective 1 Jul 2026; the earlier limit of $1,000 is superseded). Deposits made in 2026 before 1 Jul count toward the 2026 limit. |
| Completion Credit | $150 per approved course completed, up to 2 per calendar year. Not paid for a course taken on an employer-sponsored place. |
| Course fees | No annual limit |
| Learning tools | Up to $400 per calendar year |
| At age 30 | Any remaining balance moves into the Ordinary Reserve |

### 3.8 Nomination and death

**Making a nomination**

- Any member aged **16** or over may nominate one or more people, with shares in whole percentages adding up to 100%.
- A nomination covers all four reserves, any unused Reserve LIFT balance, and the LearnFuture Account.
- Nominations are made and changed through my GMP. Each change replaces the previous nomination in full.

**What changes a nomination**

- **Marriage cancels** any existing nomination. **Divorce does not.**
- If a nominee dies before the member, that nominee's share is split among the remaining nominees in proportion to their shares. If none remain, the member is treated as having no nomination.
- Adding a dependant, or starting Reserve LIFT payouts, does not change a nomination.

**When a member dies**

| Situation | What happens |
|---|---|
| Valid nomination, citizen or PR nominee | Paid by direct credit, usually within 30 working days after GMP is told of the death |
| Valid nomination, other nominee | Paid by overseas transfer, usually within 45 working days; certified identity documents needed |
| No valid nomination | Savings go to the OPS, which distributes them under succession law. This can take up to six months, and the OPS deducts an administrative fee |
| Member was receiving Jobseeker Bridge | Payments stop, and unpaid months lapse |
| Member was receiving Reserve LIFT | Any unused balance is paid out as above |

### 3.9 Leaving the Goodlands

- A member who stops being a citizen or PR and leaves the Goodlands permanently may apply through my GMP to withdraw their Central Reserve savings.
- Any LearnFuture balance moves into the Ordinary Reserve first and is withdrawn with it.
- Payment is usually made within 20 working days of a complete application.

### 3.10 Reviews and appeals

- A member may appeal any GMP decision within 30 days, through my GMP or by post.
- GMP does not publish appeal processing times. Members are directed to the helpline for updates.

### 3.11 How GMP's rules are ranked

1. **Policy Rules Register** (2026 edition, effective 1 Jan 2026, amended 1 Jul 2026). Binding. Its "Schedule of announced changes" lists confirmed future rules.
2. **Rules pages marked "Current".** Binding.
3. **FAQs.** Guidance.
4. **Articles, news, video transcripts and infographics.** Explanatory, not binding.

- A higher rank always wins.
- At the same rank, the later effective date wins, if that date is on or before the date the question is about.
- **Superseded** rules only describe what used to apply.
- **Announced** rules only apply from their effective date, or to the cohort they name.
- A question with no date is about 1 Oct 2026.

### 3.12 Glossary

| Term | Meaning |
|---|---|
| Member | A citizen or PR with any GMP account |
| Central Reserve | A member's four reserves taken together |
| Ordinary, Special, Care and Retirement Reserves | The four parts of the Central Reserve (§3.1) |
| Basic, Full and Enhanced Reserve Sums | Retirement savings targets fixed by the year a member turns 55 (§3.4) |
| Reserve LIFT | GMP's lifelong monthly retirement payout |
| Ordinary Earnings Ceiling | Monthly earnings limit for contributions ($8,000) |
| Annual Earnings Ceiling | Yearly earnings limit for contributions ($102,000) |
| Declared earnings | Gross monthly earnings reported for contributions; excludes Jobseeker Bridge payments |
| Contributing month | A month in which any contribution was made |
| AMDE | Average of declared earnings over the member's last 6 contributing months |
| Dependant | A child under 18 who lives with the member |
| Nominee | A person named to receive a member's GMP savings on death |
| Current / Announced / Superseded | In force on 1 Oct 2026 / confirmed for later / replaced and archived |

---

## 4. Website layout

### 4.1 Site structure

```
GMP home (H01)
├── Starting out ............ LearnFuture (H03–H06, F03, I01)
├── My work changed ......... Jobseeker Bridge (H07–H10, H23, F02, V01)
├── Building for later ...... Central Reserve and contributions (H11–H14, H31, F04)
├── Nearing retirement ...... Turning 55, withdrawals, Reserve LIFT (H29, H30, H15, V02)
├── Looking after your people  Nomination and death (H25–H27, F05)
├── Moving on ............... Leaving the Goodlands (H28)
├── Rules & Numbers ......... Rules guide, register, glossary, change log (H02, P01, H16, H17)
├── Ask GMP ................. FAQs, contact, appeals (F01, H18, H19)
├── News .................... Announcements (H22, H24)
└── Archive ................. Superseded rules (H20, H21, H32, P02)
```

### 4.2 Elements on every page

- **Header (B01).** GMP logo, the ten sections above, a search box and a "Sign in to my GMP" button.
- **Footer (B02).** Helpline and email, a fraud warning ("GMP will never ask for your GoodPass password"), a "LearnFuture deposits now up to $1,200" promotion, a "Deposit by 31 Dec to use this year's LearnFuture limit" banner, and links to privacy and accessibility.
- **Page details block.** Each page shows its status (Current, Superseded or Announced) and its effective date.

### 4.3 Page types

| Type | Code | What it looks like |
|---|---|---|
| Rules and overview pages | H | Web pages with headings, short paragraphs and tables, linking to the register for exact figures |
| FAQs | F | Question and answer lists, grouped by topic |
| Policy Rules Register | P | A downloadable PDF of tables with merged headers, footnote markers and notes |
| Video transcripts | V | Timestamped text of explainer videos and webinars |
| Infographic | I | An image with short alt text and a separate text version of its labels |
| Shared elements | B | Header and footer that appear on every web page |

---

## 5. Page guide

There are 44 assets: 32 web pages, 5 FAQs, 2 PDFs, 2 transcripts, 1 infographic and 2 shared elements.

### 5.1 Home and Rules & Numbers

| ID | Page | What it covers |
|---|---|---|
| H01 | Welcome to GMP | Banners, one card per life moment, and a note that health and housing rules sit with other agencies |
| H02 | How to read our rules | Current, Announced and Superseded rules, the ranking of sources, and the 1 Oct 2026 as-of date |
| H16 | Glossary | All terms from §3.12 |
| H17 | What changed in 2026 | A running-text change log, with dates written into sentences ("From 1 January 2026, members above 55…") |
| P01 | Policy Rules Register 2026 | Binding tables for every scheme, footnotes, and the Schedule of announced changes |

### 5.2 Starting out (LearnFuture)

| ID | Page | What it covers |
|---|---|---|
| H03 | Starting out: LearnFuture | What it is, who gets it, and the Starter Credit |
| H04 | Spending your LearnFuture | Course fees with no limit, and tools up to $400 a year |
| H05 | Earning a Completion Credit | $150 per approved course, up to 2 a year |
| H06 | LearnFuture at 30 | How the balance moves into the Ordinary Reserve |
| F03 | LearnFuture FAQ | Deposits, spending and credits |
| I01 | Your LearnFuture year at a glance | Infographic of yearly limits and credits |

### 5.3 My work changed (Jobseeker Bridge)

| ID | Page | What it covers |
|---|---|---|
| H07 | My work changed: Jobseeker Bridge | What it is and the payment rates |
| H08 | Who can get Jobseeker Bridge | Age, residency, how the job ended, contribution history |
| H09 | Applying and timelines | Documents, the 60-day deadline, the 14-day wait and processing times |
| H10 | Jobseeker Bridge if you're self-employed | The 30% rate, the voluntary contribution condition, and a link to the IRAG |
| H23 | Three people, one bridge | Feature article following three fictional members |
| F02 | Jobseeker Bridge FAQ | Full questions and answers |
| V01 | GMP Explains: Jobseeker Bridge | Explainer video transcript, with sections for employees and business owners |

### 5.4 Building for later (Central Reserve)

| ID | Page | What it covers |
|---|---|---|
| H11 | Building for later: your Central Reserve | The four reserves and what each is for |
| H12 | Contributions for employees | Rates by age, how they are split, and both earnings ceilings |
| H13 | Voluntary contributions | Who can contribute and the yearly limit |
| H14 | How interest works | Base rates, extra interest, yearly crediting, and a "coming up" box on the 2027 extension |
| H31 | Your Care Reserve | What it is, its interest, and a link to the Health Ministry for spending rules |
| F04 | Central Reserve FAQ | Contributions and interest |

### 5.5 Nearing retirement

| ID | Page | What it covers |
|---|---|---|
| H29 | Turning 55: your Retirement Reserve | What happens on the 55th birthday, and the reserve sums by year |
| H30 | Withdrawing from 55 | Withdrawals with and without the Full Reserve Sum, and the $5,000 rule |
| H15 | Reserve LIFT: your income for life | Who is included, choosing a start age from 65 to 70, deferral, the lump sum from 65, and what happens if you do nothing |
| V02 | Webinar Q&A: getting ready for 55 and 65 | Transcript of a live webinar with member questions |

### 5.6 Looking after your people

| ID | Page | What it covers |
|---|---|---|
| H25 | Looking after your people | Why nominate, and with vs without a nomination |
| H26 | Making or changing a nomination | Who can nominate, shares, how to change it, and what cancels it |
| H27 | When a member dies | How families tell GMP, payout routes, and the handoff to the OPS |
| F05 | Nomination FAQ | Common questions, including events that do not change a nomination |

### 5.7 Moving on, Ask GMP and News

| ID | Page | What it covers |
|---|---|---|
| H28 | Leaving the Goodlands | Who can withdraw, LearnFuture balances, and processing time |
| F01 | Ask GMP: common questions | Most-asked questions across all schemes, in short form |
| H18 | Contact GMP | Fraud warning first, then helpline, email and hours |
| H19 | Reviews and appeals | How and when to appeal |
| H22 | News: Jobseeker Bridge cap rises | Dated 2 Jun 2026; the $1,600 cap from 1 Jul 2026 |
| H24 | News: 4% minimum extended, and 2027 reserve sums | Dated 22 Sep 2026; the extension to 2027 and the sums for members turning 55 in 2027 |

### 5.8 Archive and shared elements

| ID | Page | What it covers |
|---|---|---|
| H20 | Jobseeker Bridge payment amounts (2025) | The superseded $1,400 cap |
| H21 | LearnFuture deposit limits (2025) | The superseded $1,000 limit |
| H32 | Contribution rates for 2025 | The superseded 2025 rates and the $7,400 ceiling |
| P02 | Policy Rules Register 2025 | The previous edition |
| B01 | Global header | See §4.2 |
| B02 | Global footer | See §4.2 |

---

## 6. Name and number reference: CPF counterparts

For design use only. Real names on the right must never appear in GMP page text.

| GMP name | Real counterpart | Numbers |
|---|---|---|
| GMP | CPF Board | n/a |
| Central Reserve | CPF savings as a whole | n/a |
| Ordinary / Special / Care / Retirement Reserve | Ordinary / Special / MediSave / Retirement Account | CPF 2026 interest and allocation |
| Contribution rates and splits | CPF contribution and allocation rates from 1 Jan 2026 | CPF |
| Ordinary / Annual Earnings Ceiling | CPF Ordinary Wage Ceiling / annual wage ceiling | CPF |
| Voluntary contribution yearly limit | CPF Annual Limit | CPF |
| Extra interest | CPF extra interest | CPF |
| Basic / Full / Enhanced Reserve Sum | Basic / Full / Enhanced Retirement Sum | CPF, cohorts 2025 to 2027 |
| Turning 55 and the $5,000 withdrawal | Reaching 55 and the $5,000 withdrawal | CPF |
| Reserve LIFT | CPF LIFE | CPF ages, deferral, auto start and inclusion rule |
| Lump sum from 65 | Withdrawal from 65 for members born 1958 or later | CPF |
| Nomination age, marriage and divorce rules | CPF nomination | CPF |
| Nominee payout times, pro-rata redistribution | No confirmed counterpart | GMP only |
| Office of the Public Steward | Public Trustee's Office | CPF timeline (up to six months) |
| Leaving the Goodlands | Withdrawal on leaving Singapore and West Malaysia permanently | Processing time is GMP only |
| Jobseeker Bridge Support | SkillsFuture Jobseeker Support (not CPF) | GMP only |
| LearnFuture Account | PSEA and SkillsFuture Credit (not CPF) | GMP only |
| Completion Credit, AMDE, Dependant | None | GMP only |
| IRAG / GoodPass / my GMP | IRAS / Singpass / my cpf | n/a |
| Appeals window, helpline, as-of date | None | GMP only |

---

## 7. Related files

- **[GMP_Stage1_v3_Design_and_Ledger.md](GMP_Stage1_v3_Design_and_Ledger.md)** holds the fact ledger (the source of truth for every figure above, with official CPF sources), the deliberate unanswerable questions, the plan for detecting answers from training data, the controlled messiness plan, the defect ledger, the build order and the review checklist.
- The earlier v2 file is kept for history only. Its invented retirement numbers no longer apply.
- If this proposal and the ledger ever disagree, the ledger wins and this proposal should be corrected.
