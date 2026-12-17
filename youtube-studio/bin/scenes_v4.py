# Video 4 — Get One Paycheck Ahead. Source of truth for narration + visuals (photo edition, render4).
STEPS = ["A $200 starter cushion", "Find the first $100", "The payday skim", "The windfall rule", "The switch"]
SCENES = [
 # HOOK (A, 71)
 dict(say="If your rent is due three days before payday, you're not bad with money. In this example, you're fifteen hundred dollars behind. And step four is how you catch up by June.",
      v="big", lines=["NOT BAD WITH MONEY.", "ONE PAYCHECK BEHIND."], sub="and step 4 is how you catch up", color="gold"),
 # TURN
 dict(say="Here's what this video does. We measure your gap, in dollars. Then five steps close it, one at a time, at about forty dollars a week.", v="steps", n=0),
 dict(say="These are example numbers. Your bills will be different. This is a starting point, not a rule.", v="note", text="Example numbers.\nYour bills will be different.", sub="A starting point, not a rule."),
 # THE GAP
 dict(say="First, what paycheck to paycheck actually is. It isn't a spending problem, or not only. It's a timing problem.", v="big", lines=["IT'S A TIMING", "PROBLEM."], color="white"),
 dict(say="Your bills arrive on their dates. Your pay arrives on its dates. When the bills come first, every month starts in a hole, and you fill it with your next paycheck before you've even seen it.", v="timeline2"),
 dict(say="That's where overdrafts and late fees come from. Not from a big mistake. From being a few days early on bills, every single month.", v="note", text="Overdrafts and late fees\ncome from timing.", sub="Not from one big mistake."),
 dict(say="So the goal is simple to say. Get one month ahead. Have this month's bills already sitting in your account, before this month's paycheck lands.", v="big", lines=["GET ONE", "MONTH AHEAD."], color="green"),
 dict(say="Your gap is one month of needs. Rent, utilities, food, transport, minimum payments. Here's one version: fifteen hundred dollars.", v="math", left="One month of needs", right="$1,500", color="gold"),
 dict(say="Do yours now. Pause if you need to. Add up one month of needs only: rent, utilities, food, getting to work, and the minimum payments. That number is your gap. Write it down, because every step from here is about filling it.", v="note", text="Your gap =\none month of needs.", sub="Rent · utilities · food · transport · minimums"),
 dict(say="Fifteen hundred sounds impossible on a tight income. It isn't, because you don't need it at once. You need it in pieces, in the right order.", v="note", text="Not at once.", sub="In pieces, in the right order."),
 # STEP 1
 dict(say="Step one. A two hundred dollar starter cushion. Before anything else.", v="steps", n=1),
 dict(say="Why two hundred? Because most bad weeks are small. A short shift, a prescription, a phone bill that came early. Two hundred dollars turns those from an overdraft into a non-event.", v="math", left="One overdraft avoided", right="up to $35 saved", color="green"),
 dict(say="Keep it in a separate savings account. If you can, at a different bank, so it isn't one tap away. The point of this money is to be a little annoying to reach.", v="note", text="Separate account.\nA little annoying to reach.", sub="Ideally at a different bank."),
 # STEP 2
 dict(say="Step two. Find the first hundred dollars. Not by budgeting harder. By finding money that's already leaking.", v="steps", n=2),
 dict(say="Three places to look. One: a subscription you forgot. Two: one thing in your home you don't use, sold this week. Three: the bank fees from the last video. Even one of those is often worth a hundred dollars in the first month.",
      v="checklist3", title="Where the first $100 hides", items=["A subscription you forgot", "One thing you don't use, sold this week", "A bank fee you can switch off"]),
 dict(say="Everything you find goes straight into the cushion. Not into the week. The week doesn't know it exists.", v="big", lines=["STRAIGHT INTO", "THE CUSHION."], color="green"),
 # STEP 3
 dict(say="Step three. The payday skim. On the day your pay lands, move a fixed amount to the cushion, before you pay anything else.", v="steps", n=3),
 dict(say="Here's one version: forty dollars a week. That's about a hundred and seventy-three dollars a month.", v="math", left="$40 × 52 ÷ 12", right="≈ $173 a month", color="green"),
 dict(say="Make it automatic. Most banks let you schedule a transfer for payday. If it's automatic, you never have to win the argument with yourself.", v="toggle", title="Scheduled transfer", rows=[("Every payday: $40 to savings", True)]),
 dict(say="And if forty is too much, start at twenty. The amount matters less than the habit. You can raise it later. You can't start later.", v="note", text="Too much? Start at $20.", sub="The habit matters more than the amount."),
 # STEP 4
 dict(say="Step four. The one most people skip. The windfall rule.", v="steps", n=4),
 dict(say="A windfall is any money that isn't your normal pay. A tax refund. A bonus. Overtime. Cash for your birthday. Money from selling something.", v="big", lines=["THE WINDFALL", "RULE"], sub="tax refund · bonus · overtime · gifts · selling things", color="gold"),
 dict(say="The rule: until you're one month ahead, every windfall goes to the cushion. All of it. Not half. Because this is where months of skimming happen in a single day.", v="note", text="Until you're a month ahead:\nevery windfall goes in.", sub="All of it. Not half."),
 dict(say="Here's why that matters. Say your tax refund is six hundred dollars. That's three and a half months of skimming, done in one afternoon.", v="math", left="$600 refund", right="≈ 3.5 months of skims", color="green"),
 # TIMELINE
 dict(say="Let's run the example. Start in January at forty a week. Add one six hundred dollar refund in March. By the end of June, you're past fifteen hundred. One month ahead.", v="fill"),
 dict(say="Your numbers will be different. Maybe it takes you a year. That's still one year to stop living a month behind, for the rest of your life.", v="note", text="Maybe it takes a year.", sub="That's still worth it."),
 # STEP 5
 dict(say="Step five. The switch. Once the cushion holds one month of needs, you change one thing. This month's bills get paid with last month's pay.", v="steps", n=5),
 dict(say="When this month's paycheck lands, it doesn't go to this month. It refills the cushion, for next month. You're now living on money you already have, not money you're waiting for.", v="big", lines=["LIVE ON MONEY", "YOU ALREADY HAVE."], color="green"),
 dict(say="Bills can come early now. It doesn't matter. The money is already there.", v="note", text="Bills come early?", sub="It doesn't matter anymore."),
 # BAD MONTH
 dict(say="And when you have to use it, because you will, that's what it's for. Don't treat it as failure. Just restart the skim, and the windfall rule, until it's full again.", v="note", text="Used it? That's what it's for.", sub="Restart the skim until it's full."),
 # WHAT CHANGES
 dict(say="Here's what changes once you're ahead. No more checking your balance before you buy groceries. No more paying a late fee because a bill landed on the wrong day. And you can move every bill to the date that suits you, because the money is already there.", v="checklist3", title="What changes when you're a month ahead", items=["No balance check before groceries", "No late fees from bad timing", "Bills on the dates you choose"]),
 # DEBT
 dict(say="What about debt? Keep paying every minimum, the whole time. Build the two hundred dollar cushion first. Then fill the month. Once you're ahead, the skim keeps going, but now it goes to the most expensive debt. Same order as the leftover split: buffer first, then debt.", v="note", text="Debt? Minimums always.", sub="Cushion → one month ahead → then expensive debt"),
 # PAYOFF
 dict(say="So here's the whole plan on one screen. A two hundred dollar cushion first. Find the first hundred in money that's already leaking. Skim a fixed amount every payday, automatically. Every windfall goes in until you're a month ahead. Then switch, and pay this month with last month's money.", v="steps", n=6),
 dict(say="If you've watched the leftover split video, this is step one of the future half. The buffer comes first, before anything else.", v="note", text="This is the buffer", sub="from the leftover split: step one of the future half."),
 # CLOSE
 dict(say="If you want to know where the money comes from once your needs are paid, the leftover split video is right here.", v="endcard", next=["The 50/30/20", "Rule Is Broken"], day="Watch next"),
]
PH = {0: "C1", 2: "HANDS", 3: "A", 4: "B1", 5: "NIGHT", 6: "MORNING", 7: "TABLE", 8: "HANDS", 10: "C2", 13: "C3", 16: "C2", 18: "HANDS",
      20: "C4", 24: "TABLE", 25: "MORNING", 26: "C2", 27: "MORNING", 29: "B3", 30: "MORNING", 31: "TABLE", 32: "C1", 34: "MORNING"}
HERO = ()
