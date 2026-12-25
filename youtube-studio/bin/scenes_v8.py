# Video 8 — Zero-based budget for beginners: give every dollar a job (long version, ~9 min).
# Example A (example numbers): take-home $2,400 (two paychecks of $1,200)
#   needs: rent+utilities 1,050 · groceries 260 · transport 180 · phone+internet 80 · debt minimums 120  = 1,690
#   irregular 100 (car registration 120 + holiday gifts 360 + car repair 300 + copays 180 + clothes 240 = 1,200/yr ÷ 12)
#   household 60 · buffer 150 · extra debt 100 · personal 200 → total 2,300 → $100 without a job → buffer 250 → 0 left
# Example B: take-home $1,800, jobs total 1,880 (rent 950, groceries 260, transport 150, phone 70, debt 100,
#   irregular 80, household 50, buffer 60, personal 160) → $80 over → personal -40, groceries -30, household -10 → 0
STEPS_TITLE = "7 steps to a zero-based budget"
STEPS = ["Your real take-home", "Bills with a due date", "Everyday needs", "Irregular costs", "Future you", "Personal money", "Make it zero"]
SCENES = [
 # HOOK
 dict(say="Before you make a 2027 budget, watch this. Twenty-four hundred dollars in, zero without a job. And step seven is the one nobody does.",
      v="big", lines=["$2,400 IN.", "$0 WITHOUT A JOB."], sub="the zero-based budget", color="gold"),
 # TURN
 dict(say="Here's what this video does. First, what zero-based actually means, because the name confuses people. Then seven steps, one full example budget, and what to do when the numbers don't fit.", v="steps", n=0),
 dict(say="These are example numbers. Your rent, your pay, and your bills will be different. This is a starting point, not a rule.", v="note", text="Example numbers.\nYours will be different.", sub="A starting point, not a rule."),
 # WHAT IT MEANS
 dict(say="First, the confusing part. Zero-based does not mean your bank account hits zero. It means your plan hits zero. Income, minus every job you give that money, equals zero.", v="math", left="Income − every job", right="= $0 unassigned", color="green"),
 dict(say="Savings is a job. Paying extra on a card is a job. Fun money is a job. If a dollar doesn't have one, it doesn't disappear. It just leaks out a little at a time, and you don't know where it went.", v="big", lines=["NO JOB?", "IT LEAKS."], sub="a little at a time", color="red"),
 dict(say="Most budgets track what already happened. A zero-based budget decides before the month starts. That's the whole difference. You're not looking back at the damage. You're telling the money where to go.", v="toggle", title="How it works", rows=[("Decide before the month starts", True), ("Track what already happened", False)]),
 # STEP 1
 dict(say="Step one. Your real take-home. Not your salary. Not your hourly rate times forty. The amount that actually lands in your account after taxes and deductions.", v="steps", n=1),
 dict(say="In the example, that's two paychecks of twelve hundred dollars. Twenty-four hundred a month. That's the only number we budget.", v="math", left="2 paychecks × $1,200", right="$2,400 a month", color="gold"),
 dict(say="If your pay changes every month, budget on your lowest month from the last six. Anything above it is a bonus, and we'll give it a job when it shows up.", v="note", text="Pay changes every month?", sub="Budget on your lowest month from the last six."),
 # STEP 2
 dict(say="Step two. Bills with a due date. These are the ones that come no matter what. Rent and utilities. Phone and internet. And the minimum on every debt.", v="steps", n=2),
 dict(say="Write each one down with its real amount and the day it's due. In the example, rent and utilities are ten fifty. Phone and internet, eighty. Debt minimums, one twenty.",
      v="stmt", head="BILLS WITH A DUE DATE", note="example", rows=[("1st", "Rent + utilities", "$1,050"), ("12th", "Phone + internet", "$80"), ("20th", "Debt minimums", "$120"), ("", "Total", "$1,250")], hi=3),
 dict(say="If you get paid every two weeks, give each bill a paycheck. The one that lands before the due date. The two thousand dollar budget video on this channel walks through that split.", v="note", text="Paid every two weeks?", sub="Give each bill the paycheck before its due date."),
 # STEP 3
 dict(say="Step three. Everyday needs. Food and getting around. These change a little every month, so you don't guess. You look.", v="steps", n=3),
 dict(say="Open your banking app and check the last thirty days, like in the January video. In the example, groceries come to two sixty, using the one list, one trip plan. Gas and transport, one eighty. Household things like soap and toilet paper, sixty.",
      v="checklist3", title="From your last 30 days", items=["Groceries: $260", "Gas + transport: $180", "Household: $60"]),
 dict(say="Don't budget food too tight. It's the number one reason people quit. If your real number is three hundred, write three hundred. You can lower it later, once the plan is working.", v="note", text="Don't starve the food line.", sub="Use your real number. Lower it later."),
 # STEP 4
 dict(say="Step four. Irregular costs. This is where most budgets break. These bills don't come every month, so you forget them, and then they show up all at once.", v="steps", n=4),
 dict(say="Make a list of everything that comes once or twice a year. In the example: car registration, holiday gifts, a car repair, doctor copays, and clothes. Together, twelve hundred dollars a year.",
      v="tally", title="Once-a-year costs (example)", total="Per year", rows=[("Car registration", 120), ("Holiday gifts", 360), ("Car repair", 300), ("Doctor copays", 180), ("Clothes + shoes", 240)]),
 dict(say="Divide by twelve. That's one hundred dollars a month. It goes into its own account, and when the registration bill comes, the money is already there. No panic, no card.", v="math", left="$1,200 a year ÷ 12", right="$100 a month", color="green"),
 # STEP 5
 dict(say="Step five. Future you. This gets its job before the fun money, not after. Whatever's left at the end of the month is usually nothing.", v="steps", n=5),
 dict(say="In the example, a hundred fifty goes to the buffer savings account, and a hundred goes as an extra payment on the card with the highest rate. If you watched the minimum payment video, this is the extra fifty and more.",
      v="checklist3", title="Future you (example)", items=["Buffer savings: $150", "Extra on the highest-rate card: $100", "Never less than $50, even in a bad month"]),
 # STEP 6
 dict(say="Step six. Personal money. Yes, it's in the budget on purpose. A plan with no fun in it lasts about two weeks.", v="steps", n=6),
 dict(say="In the example, two hundred dollars a month. Split it by four, and that's fifty dollars a week. Coffee, a movie, takeout, whatever you want. No guilt. When the fifty is gone, the week's fun is done.", v="math", left="$200 a month ÷ 4", right="$50 a week, no guilt", color="gold"),
 # STEP 7
 dict(say="Step seven. The one nobody does. Make it zero. Add up every job and compare it to your take-home.", v="steps", n=7),
 dict(say="In the example, every job together comes to twenty-three hundred dollars. Take-home is twenty-four hundred. So there's one hundred dollars with no job.", v="math", left="$2,400 − $2,300", right="$100 with no job", color="red"),
 dict(say="This is the dollar that leaks. So you give it a job right now. In the example, it goes to the buffer, which becomes two hundred fifty. Now the plan is exactly zero.", v="big", lines=["$100 → BUFFER.", "PLAN = $0."], sub="every dollar has a job", color="green"),
 dict(say="Here's the whole example budget. Rent, food, transport, phone, debt, irregular costs, household, future you, and personal money. Twenty-four hundred in, twenty-four hundred assigned.",
      v="stmt", head="EXAMPLE ZERO-BASED BUDGET", note="$2,400 take-home", rows=[("", "Bills: rent, phone, debt minimums", "$1,250"), ("", "Everyday: food, transport, household", "$500"), ("", "Irregular costs", "$100"), ("", "Future: buffer + extra debt", "$350"), ("", "Personal money", "$200")], hi=3),
 dict(say="Twelve fifty, plus five hundred, plus one hundred, plus three fifty, plus two hundred. Twenty-four hundred. Zero left without a job.", v="math", left="$1,250 + $500 + $100 + $350 + $200", right="$2,400 = $0 left", color="green"),
 # WHEN IT DOESN'T FIT
 dict(say="Now, what if the numbers don't fit? Here's a second example. Take-home is eighteen hundred. But when they list every job, it comes to eighteen eighty. Eighty dollars over.", v="math", left="$1,800 take-home", right="$1,880 in jobs", color="red"),
 dict(say="When you're over, you trim in this order. Personal money first, but not to zero. Then the flexible lines, like groceries and household. Bills with a due date and future you are the last things you touch.",
      v="checklist3", title="Over budget? Trim in this order", items=["1. Personal money (not to zero)", "2. Groceries + household", "3. Future you stays at $50 or more"]),
 dict(say="In the example, personal money goes from one sixty to one twenty. Groceries from two sixty to two thirty. Household from fifty to forty. That's forty, thirty, and ten. Eighty dollars. Back to zero.",
      v="tally", title="Fixing $80 over (example)", total="Trimmed", color="green", rows=[("Personal: $160 → $120", 40), ("Groceries: $260 → $230", 30), ("Household: $50 → $40", 10)]),
 dict(say="And if you trim everything and you're still over, that's not a budgeting failure. That's a sign the problem is income or a big fixed cost, like rent. The budget just showed you the truth, and that's useful too.", v="note", text="Still over after trimming?", sub="The budget is showing you the real problem."),
 # MID-MONTH
 dict(say="Something will go wrong mid-month. It always does. A school trip, a bigger electric bill. The rule is simple. Don't break the budget. Move money.", v="big", lines=["DON'T BREAK IT.", "MOVE MONEY."], sub="the mid-month rule", color="gold"),
 dict(say="Groceries ran over by twenty? Take twenty from personal money, and write it down. The total still equals zero. A budget is a plan you edit, not a test you pass or fail.", v="toggle", title="Groceries over by $20", rows=[("Move $20 from personal money", True), ("Put it on the card", False)]),
 # WHERE THE MONEY LIVES
 dict(say="Now, where does the money actually live? A plan on paper is easy to forget. So it helps to split it across three accounts. Each one has a single job.",
      v="checklist3", title="Three accounts, three jobs", items=["Bills: rent, phone, debt on autopay", "Spending: food, gas, personal money", "Savings: buffer + irregular costs"]),
 dict(say="Payday works like this. The bill money moves to the bills account. The future money moves to savings. And what's left in spending is what you can actually use this week. One balance, no math in the checkout line.", v="note", text="Check one balance.", sub="What's in spending is what you can use."),
 dict(say="Savings can even be at a different bank. A little hard to reach is good. It means the buffer is still there when you really need it.", v="toggle", title="Your savings account", rows=[("A little hard to reach", True), ("Linked to your debit card", False)]),
 # EXTRA MONEY
 dict(say="And when you get more than you planned, overtime, a bonus, a tax refund, give it a job the day it lands. First, fill the irregular costs account. Then the buffer. Then an extra debt payment. If it doesn't get a job that day, it gets spent by Friday.",
      v="checklist3", title="Extra money? Same day:", items=["1. Irregular costs account", "2. Buffer savings", "3. Extra debt payment"]),
 dict(say="What do you write it in? Paper, a notes app, or a free spreadsheet. The tool doesn't matter. What matters is that every line has a number, and the total is zero.", v="note", text="Paper, notes app, spreadsheet.", sub="The tool doesn't matter. Zero does."),
 # MISTAKES
 dict(say="Three mistakes I see all the time. Forgetting the irregular costs. Budgeting food so tight that you quit in week two. And leaving out personal money, so the whole plan feels like punishment.",
      v="checklist3", title="3 common mistakes", items=["Forgetting irregular costs", "Food line too tight", "No personal money"]),
 # HABIT
 dict(say="The first budget takes about an hour. After that, it's ten minutes on payday. Check last month, adjust two or three lines, and make it zero again.", v="note", text="First time: about an hour.", sub="After that: 10 minutes every payday."),
 dict(say="By the third month, you'll know your real numbers without looking. That's when it stops feeling like a budget and starts feeling like control.", v="big", lines=["MONTH THREE:", "IT GETS EASY."], sub="you'll know your numbers", color="green"),
 # PAYOFF
 dict(say="So here's the whole plan. Find your real take-home. List the bills with a due date. Check your everyday needs. Set aside irregular costs. Pay future you. Add personal money. And make it zero.", v="steps", n=8),
 dict(say="Every dollar gets a job before the month starts. And it starts with one number: what actually lands in your account.", v="big", lines=["EVERY DOLLAR.", "ONE JOB."], sub="before the month starts", color="gold"),
 # CLOSE
 dict(say="Tell me in the comments which step will be hardest for you. And if irregular costs keep wrecking your month, the one paycheck ahead video is the next step.", v="endcard", next=["How to Get One", "Paycheck Ahead"], day="Watch next"),
]
PH = {0: "Q3", 4: "A", 7: "HANDS", 10: "B1", 13: "E5", 16: "Q8", 17: "C2", 21: "E6", 25: "MORNING", 27: "T2", 30: "D2", 31: "B3", 34: "B4", 35: "C2", 36: "C4", 39: "NIGHT", 40: "E6", 42: "Q3"}
HERO = ()
