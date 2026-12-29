"""Ten made-up members for the pretend sign-in, and the sums worked out for each.

Usage: rag/.venv/Scripts/python rag/members.py    (prints every record)

Nobody here is real. Claude never chooses a member: the page sends the chosen id, record()
builds that one record, and only that record is added to what Claude is sent.

Each line of a record has a number. [A1], [A2]... are facts in the account, typed in below.
[W1], [W2]... are worked out here by ordinary code, with the working shown, so that Claude
explains the sums instead of doing them.
"""
from datetime import date, timedelta

import settings

# The records are a snapshot. A signed-in question is answered as if today were this date,
# so that ages and balances always fit together.
TODAY = date(2026, 12, 29)

# Figures from the 2026 Policy Rules Register. check_web.py checks each is still there.
SUMS = {2025: (106_500, 213_000), 2026: (110_200, 220_400), 2027: (114_100, 228_200)}  # Basic, Full
RATES = [(55, 17, 20, 15), (60, 16, 18, 12), (65, 12.5, 12.5, 3.5),
         (70, 9, 7.5, 1), (200, 7.5, 5, 1)]     # up to age: employer %, member %, % to Ordinary Reserve
CEILING, CARE_SUM = 8_000, 79_000               # CARE_SUM is only used to check the made-up balances
ORDINARY, RETIREMENT = 0.025, 0.04              # minimum interest a year
SPREAD = 25                                     # years, our own assumption for rough estimates

MEMBERS = [
    dict(id="nadia", name="Nadia Rahim", about="24, first job, LearnFuture Account",
         ask='Can I use my LearnFuture money for a laptop, and what happens to it later?',
         born=date(2002, 5, 17), status="Citizen", work="Employee", pay=3_200,
         ordinary=21_400, special=5_600, care=7_450, learnfuture=640,
         family="Single, no children", nomination="None made", home="Does not own a home"),
    dict(id="daniel", name="Daniel Okoro", about="38, self-employed, married since his nomination",
         ask='Who gets my savings if I die?',
         born=date(1988, 9, 3), status="Permanent resident since 2015",
         work="Self-employed. Made voluntary contributions in 6 of the last 18 months",
         ordinary=34_900, special=22_300, care=26_800,
         family="Married on 8 June 2024. One child, aged 1",
         nomination="Made on 12 February 2019: 100% to his sister", home="Does not own a home"),
    dict(id="kenji", name="Kenji Mori", about="45, high earner, helping family with hospital bills",
         ask="Can I use my Care Reserve for my mother's and my brother's hospital bills?",
         born=date(1981, 4, 22), status="Citizen", work="Employee", pay=9_000,
         ordinary=138_000, special=96_500, care=71_200,
         family="Married, two children. Mother, 78, not a citizen or permanent resident. "
                "Brother, 41, on a work pass",
         nomination="Made on 3 March 2016, after his marriage: 100% to his wife",
         home="Owns a flat, with no loan left", used_for_home=(date(2010, 1, 1), 60_000)),
    dict(id="priya", name="Priya Nathan", about="54, turns 55 in March, above the Full Reserve Sum",
         ask='How much can I take out when I turn 55?',
         born=date(1972, 3, 14), status="Citizen", work="Employee", pay=6_000,
         ordinary=118_000, special=142_000, care=68_300,
         family="Married, two adult children", nomination="None made",
         home="Owns a flat, with no loan left", used_for_home=(date(2007, 1, 1), 45_000)),
    dict(id="tomas", name="Tomas Reyes", about="54, turns 55 in February, below the Basic Reserve Sum, home loan, diabetes",
         ask='What changes for me when I turn 55?',
         born=date(1972, 2, 2), status="Citizen", work="Employee", pay=4_000,
         ordinary=48_000, special=61_000, care=29_700,
         family="Married, one child, aged 17",
         nomination="Made on 21 July 2009, after his marriage: 50% to his wife, 50% to his child",
         home="Owns a flat with a home loan", used_for_home=(date(2014, 1, 1), 52_000), instalment=900,
         health="Being treated for diabetes, recorded as not complex. No Care Reserve claims in 2026"),
    dict(id="grace", name="Grace Lim", about="55, Full Reserve Sum set aside, divorced, old nomination",
         ask="I'm divorced. Will my ex still get my savings?",
         born=date(1971, 8, 6), status="Citizen", work="Employee", pay=7_000,
         ordinary=64_360, retirement=223_620, care=74_900, set_aside=True,
         family="Married in 1998, divorced in 2023. One adult child",
         nomination="Made on 5 May 2012: 100% to her former husband", home="Does not own a home"),
    dict(id="henry", name="Henry Falk", about="55, lost his job last month, below the Full Reserve Sum",
         ask="I've lost my job. What help can I get, and by when?",
         born=date(1971, 5, 11), status="Citizen", work="Not working. Made redundant",
         ordinary=3_456, retirement=91_312, care=31_050, set_aside=False,
         job_ended=(date(2026, 11, 27), 4_800, 18, True),
         family="Married. One child, aged 12, who lives with him",
         nomination="None made", home="Does not own a home"),
    dict(id="rosa", name="Rosa Delgado", about="56, thinking of selling her flat",
         ask='If I sell my flat, how much goes back and where does it go?',
         born=date(1970, 6, 9), status="Citizen", work="Part-time employee", pay=2_800,
         ordinary=5_700, retirement=171_000, care=40_600, set_aside=False,
         family="Widowed, two adult children",
         nomination="Made on 14 October 2021: 50% to each child",
         home="Owns a flat, with no loan left", used_for_home=(date(2014, 7, 1), 100_000)),
    dict(id="arthur", name="Arthur Penrose", about="64, turns 65 in February, wants a lump sum",
         ask='How much can I take as a lump sum when I turn 65?',
         born=date(1962, 2, 20), status="Citizen", work="Retired",
         ordinary=0, retirement=200_000, care=52_300, set_aside=False, top_ups=20_000, withdrawn=5_000,
         family="Married. Wife, 62, is also a member",
         nomination="Made on 2 April 2018, after his marriage: 100% to his wife",
         home="Does not own a home"),
    dict(id="olga", name="Olga Brandt", about="67, already getting monthly payouts, high blood pressure",
         ask='Can I use my Care Reserve for my blood pressure check-ups?',
         born=date(1959, 10, 30), status="Citizen", work="Retired",
         ordinary=2_150, care=38_400, payout=(date(2024, 11, 1), 1_350),
         family="Married. Husband, 70, is also a member",
         nomination="Made on 9 September 2015, after her marriage: 100% to her husband",
         home="Does not own a home",
         health="Being treated for high blood pressure, recorded as not complex. "
                "$180 of Care Reserve claims under the Long-term Conditions Programme in 2026"),
]


def on(day):
    return f"{day.day} {day:%B %Y}"


def money(amount):
    return f"${amount:,.0f}"


def birthday(m, age):
    return m["born"].replace(year=m["born"].year + age)


def age(m, day=TODAY):
    return day.year - m["born"].year - ((day.month, day.day) < (m["born"].month, m["born"].day))


def contributions(pay, years):
    """Monthly (employer, member, part that goes to the Ordinary Reserve) in dollars."""
    counted = min(pay, CEILING)
    _, employer, member, ordinary = next(r for r in RATES if years <= r[0])
    return counted * employer / 100, counted * member / 100, counted * ordinary / 100


def account(m):
    """The facts, as (label, value)."""
    old = age(m) >= 55
    yield "Name", m["name"]
    yield "Date of birth", f"{on(m['born'])} (aged {age(m)})"
    yield "Status", m["status"]
    yield "Work", m["work"] + (f". Pay before contributions: {money(m['pay'])} a month" if "pay" in m else "")
    if "job_ended" in m:
        last, pay, months, _ = m["job_ended"]
        yield "Last day of work", on(last)
        yield "Average monthly declared earnings (AMDE)", money(pay)
        yield "Contributing months in the 18 months before the last day of work", str(months)
    yield "Ordinary Reserve", money(m["ordinary"])
    if not old:
        yield "Special Reserve", money(m["special"])
    if "retirement" in m:
        yield "Retirement Reserve", money(m["retirement"])
        yield "Full Reserve Sum set aside", "Yes" if m["set_aside"] else "No"
    yield "Care Reserve", money(m["care"])
    if "learnfuture" in m:
        yield "LearnFuture Account", money(m["learnfuture"])
    if "payout" in m:
        start, amount = m["payout"]
        yield "Reserve LIFT", f"Standard plan. Paying {money(amount)} a month since {on(start)}"
    if "top_ups" in m:
        yield "Cash top-ups included in the Retirement Reserve", money(m["top_ups"])
    if "withdrawn" in m:
        yield "Withdrawn since 55 under the $5,000 rule", money(m["withdrawn"])
    yield "Home", m["home"]
    if "used_for_home" in m:
        start, amount = m["used_for_home"]
        yield "Ordinary Reserve savings used for the home", f"{money(amount)}, all on {on(start)}"
    if "instalment" in m:
        yield "Home loan instalment paid from the Ordinary Reserve", f"{money(m['instalment'])} a month"
    yield "Family", m["family"]
    yield "Nomination", m["nomination"]
    if "health" in m:
        yield "Health", m["health"]


def worked_out(m):
    """The sums, as (label, value, working)."""
    now, at_55, at_65 = age(m), birthday(m, 55), birthday(m, 65)
    if "pay" in m:
        # The new rate starts the month after a birthday, so 55 counts as "above 55" from then.
        above = now if now != 55 or (TODAY.year, TODAY.month) == (at_55.year, at_55.month) else 56
        employer, member, ordinary = contributions(m["pay"], above)
        counted = f"on {money(min(m['pay'], CEILING))} a month" + (
            f" (pay above {money(CEILING)} is not counted)" if m["pay"] > CEILING else "")
        yield ("Contributions now", f"{money(employer + member)} a month: {money(member)} from the member "
               f"and {money(employer)} from the employer", f"2026 rates for this age, {counted}")
        if now == 54:
            employer2, member2, ordinary2 = contributions(m["pay"], 56)
            yield ("Contributions from the month after turning 55",
                   f"{money(employer2 + member2)} a month: {money(member2)} from the member and "
                   f"{money(employer2)} from the employer. Take-home pay goes up by {money(member - member2)}",
                   f"2026 rates for above 55 to 60, {counted}")

    start, years, held = None, None, None
    if now == 54:
        basic, full = SUMS[at_55.year]
        both = m["special"] + m["ordinary"]
        moved, left = min(both, full), max(0, both - full)
        yield "Turns 55", f"{on(at_55)}, in {(at_55 - TODAY).days} days", "From the date of birth"
        yield (f"Full Reserve Sum for turning 55 in {at_55.year}", f"{money(full)} (Basic Reserve Sum: {money(basic)})",
               "Register, Schedule A")
        yield ("What would happen on the 55th birthday, at today's balances",
               f"{money(moved)} moves to the Retirement Reserve. " + (
                   f"The Full Reserve Sum is reached, and {money(left)} is left in the Ordinary Reserve"
                   if both >= full else
                   f"That is {money(full - both)} short of the Full Reserve Sum, and nothing is left in the Ordinary Reserve"),
               f"Special Reserve {money(m['special'])} + Ordinary Reserve {money(m['ordinary'])} = {money(both)}, "
               f"compared with {money(full)}. Leaves out new contributions and interest before the birthday")
        yield ("Could withdraw from 55, at today's balances",
               f"Any amount from the Ordinary Reserve, about {money(left)}" if both >= full else "Up to $5,000",
               "Register 3.4")
        if "instalment" in m:
            yield ("Home loan after turning 55",
                   f"About {money(ordinary2)} a month would go into the Ordinary Reserve, against an instalment of "
                   f"{money(m['instalment'])}. That is {money(m['instalment'] - ordinary2)} a month short, "
                   f"with {money(left)} left in the Ordinary Reserve to cover it",
                   f"12% of {money(m['pay'])} goes to the Ordinary Reserve above 55. Now it is 15%, or {money(ordinary)}")
        start, years, held = moved, 10, "moved on the 55th birthday"
    elif 55 <= now < 65:
        if at_55.year in SUMS:
            yield (f"Full Reserve Sum for turning 55 in {at_55.year}", money(SUMS[at_55.year][1]), "Register, Table 3")
        yield ("Can withdraw now", f"Any amount from the Ordinary Reserve, up to {money(m['ordinary'])}"
               if m["set_aside"] else "Up to $5,000 in total between 55 and 64"
               + (f", of which {money(m['withdrawn'])} is already taken, leaving {money(5_000 - m['withdrawn'])}" if "withdrawn" in m else ""), "Register 3.4")
        start, years, held = m["retirement"], (at_65 - TODAY).days / 365.25, "in the Retirement Reserve now"

    if start:
        final = start * (1 + RETIREMENT) ** years
        month = (1 + RETIREMENT) ** (1 / 12) - 1
        monthly = final * month / (1 - (1 + month) ** (-12 * SPREAD))
        yield ("Rough estimate: Retirement Reserve at 65", f"About {money(round(final, -3))}",
               f"{money(start)} {held}, growing at 4% a year for {years:.1f} years. Assumes the 4% minimum continues "
               "(it is confirmed only to 31 December 2027) and leaves out new contributions, top-ups and extra interest")
        yield (f"Rough estimate: monthly amount from 65 if spread over {SPREAD} years",
               f"About {money(round(monthly, -1))} a month",
               f"{money(round(final, -3))} paid out evenly over {SPREAD} years, with the rest still earning 4%. The {SPREAD} "
               "years is an assumption. Not an official payout figure: Reserve LIFT pays for life, and GMP does "
               "not publish how it works out payouts")
    if now == 64:
        counted = m["retirement"] - m["top_ups"]
        yield "Turns 65", f"{on(at_65)}, in {(at_65 - TODAY).days} days", "From the date of birth"
        yield ("Lump sum from 65, at today's balance", money(0.2 * counted - m["withdrawn"]),
               f"20% of ({money(m['retirement'])} - {money(m['top_ups'])} of top-ups) = {money(0.2 * counted)}, "
               f"less {money(m['withdrawn'])} already withdrawn. The real figure uses the balance at 65")
    if "used_for_home" in m:
        since, used = m["used_for_home"]
        interest = used * ((1 + ORDINARY) ** ((TODAY - since).days / 365.25) - 1)
        yield ("Rough estimate: refund if the home were sold today",
               f"About {money(round(used + interest, -2))}: {money(used)} used plus about {money(round(interest, -2))} of interest",
               f"{money(used)} at 2.5% a year from {on(since)}. Assumes 2.5% throughout. "
               "Less may be due if the home sells at market value and too little is left after the loan")
        if now >= 55 and not m["set_aside"]:
            full, refund = SUMS[at_55.year][1], round(used + interest, -2)
            first = min(refund, full - m["retirement"])
            yield ("Rough estimate: where that refund would go",
                   f"About {money(first)} to the Retirement Reserve and about {money(refund - first)} to the Ordinary Reserve",
                   f"Full Reserve Sum {money(full)} - Retirement Reserve {money(m['retirement'])} = {money(full - m['retirement'])} "
                   "to fill first. The rest goes to the Ordinary Reserve (Register 9.3)")
    if "job_ended" in m:
        last, pay, months, dependant = m["job_ended"]
        yield ("Jobseeker Bridge Support, if approved", f"{money(min(0.4 * pay, 1_600))} a month for {6 if dependant else 4} months",
               f"40% of {money(pay)} = {money(0.4 * pay)}, and the most anyone can get is $1,600 a month. "
               f"{6 if dependant else 4} months, {'with' if dependant else 'without'} a dependant")
        yield "Last day to apply for Jobseeker Bridge Support", on(last + timedelta(days=60)), f"60 calendar days after {on(last)}"


def find(member_id):
    return next((m for m in MEMBERS if m["id"] == member_id), None)


def record(m):
    """The record as numbered lines. This is both what Claude is sent and what the page shows."""
    return ([{"ref": f"A{n}", "label": label, "value": value, "working": ""}
             for n, (label, value) in enumerate(account(m), 1)]
            + [{"ref": f"W{n}", "label": label, "value": value, "working": working}
               for n, (label, value, working) in enumerate(worked_out(m), 1)])


def for_claude(m):
    """What is added to the message for a signed-in member: how to use the record, then the record."""
    how = (settings.HERE / "signed_in.txt").read_text(encoding="utf-8").replace("{today}", on(TODAY))
    return f"=== THE SIGNED-IN MEMBER ===\n\n{how}\n{as_text(record(m))}"


def as_text(lines):
    return "\n".join(f"[{x['ref']}] {x['label']}: {x['value']}." + (f" Working: {x['working']}." if x["working"] else "")
                     for x in lines)


if __name__ == "__main__":
    for member in MEMBERS:
        print(f"\n===== {member['name']}: {member['about']}\n{as_text(record(member))}")
