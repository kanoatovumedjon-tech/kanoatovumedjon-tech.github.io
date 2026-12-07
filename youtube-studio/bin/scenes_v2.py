# Video 2 — The 50/30/20 Rule Is Broken. Source of truth for narration + visuals.
RENDERER = "render2"
NEEDS_B = [("Rent", 1100), ("Utilities", 120), ("Groceries", 350), ("Car insurance + gas", 250), ("Phone", 60)]

SCENES = [
 # HOOK
 dict(say="Before you try fifty thirty twenty again, watch what happens when you put real rent into it. It never fits.", v="pie3", stage=1),
 dict(say="So here's the replacement. One that works at two thousand a month, and still works at four.", v="big", lines=["HERE'S THE", "REPLACEMENT."], color="gold"),
 # TURN
 dict(say="Here's what this video does. We find the exact point where fifty thirty twenty breaks. We swap in a split that bends with your real bills. Then we run it on three different paychecks, so you can see yours.", v="cards",
      title="Three example paychecks", items=[("$1,800", "a month", "red"), ("$3,000", "a month", "white"), ("$4,000", "a month", "green")]),
 dict(say="These are example numbers. Your bills will be different. Treat this as a starting point, not a rule.", v="note", text="Example numbers.\nYour bills will be different.", sub="A starting point, not a rule."),
 # BEAT 1
 dict(say="Quick reminder of the rule. Fifty percent of your take-home pay on needs. Thirty on wants. Twenty on savings and debt.", v="pie3", stage=0),
 dict(say="The whole thing rests on one assumption: that your needs fit inside half your pay.", v="big", lines=["NEEDS ≤ HALF", "YOUR PAY?"], color="white"),
 dict(say="Let's test it. Say you take home three thousand a month. Half is fifteen hundred for needs.", v="stack", n=0),
 dict(say="Rent, eleven hundred. Utilities, a hundred and twenty. Groceries, three hundred and fifty. Car insurance and gas, two hundred and fifty. Phone, sixty. That's already eighteen hundred and eighty.", v="stack", n=5, build=True),
 dict(say="Three hundred and eighty dollars over, before a single want.", v="stack", n=5, over=True),
 dict(say="So where does that money come from? Not from the rent. It comes out of the twenty percent. Every month you fail the rule, and the part that fails is your savings.", v="drainsave"),
 dict(say="That's the real damage. Not that the rule is strict. It's that it tells you you're failing, when the math was never possible.", v="big", lines=["THE MATH WAS", "NEVER POSSIBLE."], color="red"),
 # BEAT 2
 dict(say="So flip it. Stop splitting your whole paycheck. Split what's left.", v="big", lines=["DON'T SPLIT YOUR PAYCHECK.", "SPLIT WHAT'S LEFT."], color="gold"),
 dict(say="Step one: pay your needs at their real cost. Not fifty percent. Whatever they actually are.", v="flow", stage=1),
 dict(say="Step two: whatever is left over, split it in half. Half goes to future you: savings, and extra payments on debt. Half goes to life right now: food out, fun, gifts, the things that make the month bearable.", v="flow", stage=2),
 dict(say="Step three: future you never gets less than fifty dollars. Even in a bad month.", v="flow", stage=3),
 dict(say="Needs first, at real cost. Then the leftover, fifty fifty, with a floor. Call it the leftover split.", v="big", lines=["THE LEFTOVER", "SPLIT"], sub="Needs at real cost  ·  leftover 50/50  ·  $50 floor", color="green"),
 # BEAT 3
 dict(say="But this only works if needs really means needs. And this is where most budgets quietly cheat.", v="note", text="\"Needs\" must mean needs.", sub="This is where budgets quietly cheat."),
 dict(say="Here's the test. If you stopped paying it for sixty days, would something actually break? Would you lose the apartment, the car, the job, or the power?", v="big", lines=["THE 60-DAY TEST"], sub="Stop paying for 60 days. Does something break?", color="gold"),
 dict(say="Rent: yes. Car insurance, if you drive to work: yes. Minimum debt payments: yes, because a missed payment costs more than the payment.", v="checklist",
      items=[("Rent", True), ("Car insurance (if you drive to work)", True), ("Debt minimums", True)]),
 dict(say="Your streaming services: no. The phone upgrade on a payment plan: the phone is a need, the upgrade isn't. Takeout because you're tired: that's life money, not needs money.", v="checklist",
      items=[("Rent", True), ("Car insurance (if you drive to work)", True), ("Debt minimums", True), ("Streaming", False), ("Phone upgrade", False), ("Takeout", False)], start=3),
 dict(say="Anything that fails the sixty-day test goes in the life half. It isn't banned. It just has to share that half with everything else that's fun.", v="note", text="Fails the test? → the Life half.", sub="Not banned. It just has to share."),
 dict(say="That one rule does more than any percentage, because it makes every want compete with every other want.", v="big", lines=["EVERY WANT", "COMPETES."], color="white"),
 # BEAT 4
 dict(say="Now let's run it on three example paychecks. First: eighteen hundred a month. Real needs, fifteen hundred. Leftover, three hundred. A hundred and fifty to future you, a hundred and fifty to life.", v="paycheck", inc=1800, needs=1500, tag="≈ 8% saved"),
 dict(say="That's about eight percent saved. Fifty thirty twenty would call that a failure. It isn't. It's a hundred and fifty dollars that didn't exist last month.", v="big", lines=["NOT A FAILURE."], sub="$150 that didn't exist last month.", color="green"),
 dict(say="Second: three thousand a month, the one that broke the rule a minute ago. Real needs, eighteen hundred and eighty. Leftover, eleven hundred and twenty. Five hundred and sixty to the future, five hundred and sixty to life.", v="paycheck", inc=3000, needs=1880, tag="≈ 19% saved"),
 dict(say="That's almost nineteen percent saved, from the person who was failing the rule.", v="big", lines=["≈ 19% SAVED"], sub="from the paycheck that \"failed\" 50/30/20", color="green"),
 dict(say="Third: four thousand a month. Real needs, twenty-two hundred. Leftover, eighteen hundred. Nine hundred each.", v="paycheck", inc=4000, needs=2200, tag="22.5% saved"),
 dict(say="That's twenty-two and a half percent saved. More than the rule asked for.", v="big", lines=["22.5% SAVED"], sub="More than the rule asked for.", color="green"),
 dict(say="Now do yours. Pause here if you need to. Write down your take-home pay for one month. Not your salary. What actually lands in your account.", v="blank", n=1),
 dict(say="Then add up only the bills that pass the sixty-day test. Take one from the other, and cut the result in half. That number is your future half. Most people are surprised by it, in one direction or the other.", v="blank", n=3),
 dict(say="See what happened? The split grows with you. When your income rises and your needs don't, the future half grows on its own. You never have to rewrite the rule.", v="three"),
 # BEAT 5
 dict(say="Now the bad month. A car repair, a medical bill, a short paycheck. Say your leftover drops to eighty dollars.", v="badmonth", stage=0),
 dict(say="Future you still gets fifty. Life gets thirty. That's what the floor is for. In a bad month, fun shrinks first, and savings shrink last.", v="badmonth", stage=1),
 dict(say="Why fifty? Because the habit matters more than the amount. One month at zero makes the next zero easier.", v="note", text="The habit > the amount.", sub="One month at zero makes the next zero easier."),
 dict(say="And if your leftover is under fifty dollars every single month, that isn't a budgeting problem. It's a needs problem or an income problem. I covered that in the two-thousand-dollar video, and the honest fix is the same: housing, or income.", v="big", lines=["LEFTOVER < $50", "EVERY MONTH?"], sub="Not a budgeting problem. Housing, or income.", color="red"),
 # BEAT 6
 dict(say="So where does the future half go? In this order.", v="ladder", step=0),
 dict(say="One. A buffer worth one month of your needs, in a separate savings account. Not invested. Just there.", v="ladder", step=1),
 dict(say="Two. Any debt charging more than about ten percent interest. That's usually credit cards. Highest rate first.", v="ladder", step=2),
 dict(say="Three. Once the buffer exists and the expensive debt is gone, long-term saving: a retirement account, especially if your employer matches what you put in.", v="ladder", step=3),
 dict(say="Same order every month. You don't decide again. You just check which step you're on.", v="note", text="Same order. Every month.", sub="Just check which step you're on."),
 # BEAT 7
 dict(say="And the life half? Same trick as last time. Don't hand it to yourself monthly. Divide it by four and pay it weekly. Five hundred and sixty a month becomes a hundred and forty a week. When the week's money is gone, the week is done.", v="weeks", total=560, each=140),
 # BEAT 7b
 dict(say="One more case. If you work shifts, tips, gig work, or commission, your pay isn't the same two months in a row. Fifty thirty twenty doesn't even try to handle that.", v="months", stage=0),
 dict(say="Here's how the leftover split does. Look at your last six months, and pick the lowest one. That's the income you budget on. Needs still come first. The leftover from that low month splits fifty fifty, like before.", v="months", stage=1),
 dict(say="And in a better month, everything above that low number goes to the future half, until your buffer is full. Good months fund the bad ones, instead of disappearing.", v="months", stage=2),
 # BEAT 8
 dict(say="Here's why this matters going into twenty twenty-seven. When rent or groceries go up, a percentage budget breaks that same day. The leftover split just recalculates. Needs go up, the leftover shrinks, and both halves shrink together. Nothing to rebuild.", v="grow"),
 dict(say="Recheck your needs number twice a year, and every time you move or change jobs. That's the only maintenance.", v="note", text="Recheck your needs number:", sub="Every 6 months  ·  when you move  ·  when you change jobs"),
 # PAYOFF
 dict(say="So here's the whole thing on one screen. Pay needs at their real cost, using the sixty-day test. Split what's left fifty fifty, between future and life. Future never drops below fifty dollars. Future money climbs the ladder: buffer, expensive debt, then long-term. Life money goes out weekly.", v="summary"),
 dict(say="Fifty thirty twenty isn't evil. It's a shortcut for people whose needs fit in half their pay. If yours don't, this is the version that does. The formula and all three examples are in the description.", v="note", text="50/30/20 is a shortcut", sub="for people whose needs fit in half their pay."),
 # CLOSE
 dict(say="On Friday: seven bank fees you're probably paying without knowing it, and how to make each one stop. Subscribe, so it's there when it lands.", v="endcard", next=["7 Bank Fees", "You're Paying"], day="Friday"),
]
