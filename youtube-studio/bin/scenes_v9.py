# Video 9 — 5 savings challenges for 2027, tested on a low income (~9 min).
# Math: classic 52-week = 1+..+52 = $1,378; weeks 1-4 = $10, weeks 49-52 = $202.
# Reverse 52-week: same $1,378, first month $202, last month $10. 100 envelopes = 1+..+100 = $5,050 (~$97/week over a year).
# Half pick-a-number: $0.50..$26 → $689. Flat $20 every payday (26 paydays) = $520. $25 a week = $1,300.
STEPS_TITLE = "5 savings challenges for 2027"
STEPS = ["The 52-week challenge", "The reverse 52-week", "The 100 envelopes", "The $5 bill challenge", "Pick-a-number 52"]
SCENES = [
 # HOOK
 dict(say="Before you start a savings challenge, watch this. One asks for five thousand and fifty dollars. And challenge five is the one nobody does.",
      v="big", lines=["ONE ASKS FOR", "$5,050."], sub="5 savings challenges, tested", color="gold"),
 dict(say="Savings challenges blow up every January. Fifty-two weeks, a hundred envelopes, five dollar bills. They look simple on a chart. But most of them were never built for a tight paycheck.", v="note", text="They look simple on a chart.", sub="Most weren't built for a tight paycheck."),
 dict(say="So in this video, we run the real math on five of them. What each one adds up to, which month it hurts, and who it actually fits. Then I'll show you the version I'd pick on a low income.", v="steps", n=0),
 dict(say="These are example numbers. Your pay and your bills will be different. This is a starting point, not a rule.", v="note", text="Example numbers.\nYours will be different.", sub="A starting point, not a rule."),
 dict(say="One thing first. Every challenge here needs a separate savings account. If the money sits in checking, it gets spent. Every time.", v="toggle", title="Where challenge money lives", rows=[("A separate savings account", True), ("Your checking account", False)]),
 # 1 CLASSIC
 dict(say="Challenge one. The fifty-two week challenge. The famous one. Week one you save one dollar. Week two, two dollars. Week three, three. All the way to fifty-two dollars in the last week.", v="steps", n=1),
 dict(say="Add it all up, and that's thirteen seventy-eight in a year. That's a real number. For a lot of people, that's a full emergency fund starter.", v="math", left="$1 + $2 + … + $52", right="$1,378 a year", color="green"),
 dict(say="But look at when the money comes due. The first four weeks cost you ten dollars total. The last four weeks cost two hundred and two dollars. And the last four weeks are December.",
      v="tally", title="52-week challenge (example)", total="Last 4 weeks", rows=[("Week 49", 49), ("Week 50", 50), ("Week 51", 51), ("Week 52", 52)]),
 dict(say="So the challenge gets hardest exactly when holidays, gifts, and heating bills hit. That's why so many people quit around October. Not because they're bad with money. Because the plan is back-loaded.", v="big", lines=["HARDEST MONTH:", "DECEMBER."], sub="that's why people quit in October", color="red"),
 dict(say="Who it fits: someone with steady pay, who expects their income to grow during the year. If that's not you, keep watching.", v="note", text="Fits: steady pay, growing income.", sub="Not you? Keep watching."),
 # 2 REVERSE
 dict(say="Challenge two. The reverse fifty-two week. Same thing, flipped. Week one you save fifty-two dollars. Then fifty-one. Then fifty. And the last week is one dollar.", v="steps", n=2),
 dict(say="Same total, thirteen seventy-eight. But now the first month costs two hundred and two dollars, and December costs ten. The hard part happens in January, when motivation is highest, and the holidays are easy.", v="math", left="Same $1,378", right="Jan: $202 · Dec: $10", color="gold"),
 dict(say="This is smarter than the original for most people. But two hundred dollars in January can be brutal, especially right after the holidays. If your January is already tight, this one can break you in week three.", v="toggle", title="Reverse 52-week", rows=[("Easy December", True), ("$202 in January", False)]),
 dict(say="Who it fits: people who get a bonus or tax refund early in the year, or who just finished paying off holiday spending.", v="note", text="Fits: early bonus or tax refund.", sub="Or a January with room in it."),
 # 3 ENVELOPES
 dict(say="Challenge three. The hundred envelope challenge. You number a hundred envelopes, one to one hundred. Each day you pick one, and put that many dollars inside.", v="steps", n=3),
 dict(say="Add up one to one hundred, and you get five thousand and fifty dollars. Spread over a full year, that's about ninety-seven dollars every single week.", v="math", left="$1 + $2 + … + $100", right="$5,050 ≈ $97 a week", color="red"),
 dict(say="Ninety-seven a week is almost four hundred a month. On a two thousand dollar budget, that's a fifth of your money. For most people on a low income, this one is not a challenge. It's a setup to fail.", v="big", lines=["≈ $400", "A MONTH."], sub="on a $2,000 budget, that's 1 in 5 dollars", color="red"),
 dict(say="It does work in one case. If you cut it in half, use only fifty envelopes, one to fifty, you get twelve seventy-five. Almost the same as the fifty-two week, with more flexibility.", v="math", left="Envelopes 1 to 50 only", right="$1,275", color="green"),
 dict(say="Who it fits, in full: a higher income, or two incomes. Who it fits, cut in half: almost anyone who likes picking an envelope.", v="note", text="Full: higher or two incomes.", sub="Half: almost anyone."),
 # 4 $5 BILL
 dict(say="Challenge four. The five dollar bill challenge. Every time a five dollar bill lands in your hand, it doesn't get spent. It goes in a jar, and once a month, into savings.", v="steps", n=4),
 dict(say="It's painless, because you never decide anything. But the total depends on how much cash you use. If you pay with a card for almost everything, you might see two fives a month. That's ten dollars.", v="toggle", title="The $5 bill challenge", rows=[("No decisions, no pain", True), ("Barely works if you pay by card", False)]),
 dict(say="There's a card version. Some banks let you round up every purchase to the next dollar and move the change to savings. It's small, but it's automatic. Check if your bank has it.", v="note", text="Pay by card?", sub="Look for a round-up feature in your bank app."),
 dict(say="Who it fits: people who still use cash. Treat it as a bonus on top of a real plan, not the whole plan.", v="note", text="Fits: people who use cash.", sub="A bonus, not the whole plan."),
 # 5 PICK-A-NUMBER
 dict(say="Challenge five. The one nobody does. Pick-a-number fifty-two. Same numbers as the original, one to fifty-two. But you don't go in order.", v="steps", n=5),
 dict(say="Write the numbers one to fifty-two on a sheet of paper and put it on the fridge. Every week, you pick any number you can afford that week, save that amount, and cross it off.",
      v="checklist3", title="Pick-a-number 52", items=["Numbers 1 to 52 on one sheet", "Each week, pick one you can afford", "Save it, cross it off"]),
 dict(say="Good week? Cross off forty-eight. Tight week, car repair, school trip? Cross off three. You still did the challenge that week. You never fall behind, because there's no order to fall behind on.", v="toggle", title="Week to week", rows=[("Good week: cross off $48", True), ("Tight week: cross off $3", True)]),
 dict(say="And when all fifty-two numbers are crossed off, the total is the same thirteen seventy-eight. You just took the hard numbers when you could carry them.", v="math", left="52 numbers, any order", right="$1,378 a year", color="green"),
 # HALF VERSION
 dict(say="Still too much? Make every number half. Fifty cents up to twenty-six dollars. Same sheet, same rules. That's six hundred eighty-nine dollars by the end of the year.", v="math", left="$0.50 + $1 + … + $26", right="$689 a year", color="gold"),
 dict(say="Six eighty-nine might not sound like a lot. But if you're starting from zero, that's the difference between a car repair going on a credit card, and a car repair just getting paid.", v="big", lines=["$689 =", "ONE REPAIR, PAID."], sub="instead of on a card", color="green"),
 # COMPARE ALL
 dict(say="Here are all five, side by side. What they add up to, and what the hardest month looks like.",
      v="stmt", head="5 CHALLENGES, ONE YEAR", note="example", rows=[("", "52-week (hardest: December)", "$1,378"), ("", "Reverse 52 (hardest: January)", "$1,378"), ("", "100 envelopes (≈$400/month)", "$5,050"), ("", "$5 bills (depends on cash)", "varies"), ("", "Pick-a-number 52 (no hard month)", "$1,378")], hi=4),
 dict(say="If you want an even simpler path, there's no shame in a flat amount. Twenty dollars every payday is five hundred twenty a year. Twenty-five a week is thirteen hundred. Boring works.", v="checklist3", title="Or keep it flat (example)", items=["$20 every payday: $520 a year", "$25 every week: $1,300 a year", "Automatic, on payday"]),
 # MAKE IT STICK
 dict(say="Whichever one you pick, three things make it stick. First, save on payday, not at the end of the week. Money that waits gets spent.", v="note", text="1. Save on payday.", sub="Money that waits gets spent."),
 dict(say="Second, make it visible. A paper sheet on the fridge beats an app you never open. Crossing off a number feels good, and that feeling is what keeps you going in March.", v="note", text="2. Make it visible.", sub="A sheet on the fridge beats an app."),
 dict(say="Third, plan for the miss. You will skip a week. Everyone does. The rule is: the next week, you just do the next week. No double payment, no starting over.", v="big", lines=["MISSED A WEEK?", "DO THE NEXT ONE."], sub="no double payment, no restart", color="gold"),
 # WHERE IT FITS
 dict(say="And here's how it fits with the rest of this channel. If you did the January plan, you'll have your first two hundred by the end of the month. The challenge keeps that going all year.", v="checklist3", title="How it fits", items=["January plan: first $200", "Challenge: $689 to $1,378 a year", "Goal: one month of needs saved"]),
 dict(say="If you use a zero-based budget, give the challenge its own line, under future you. That way it's not extra money you hope to find. It's a job, like rent.", v="note", text="Zero-based budget?", sub="Give the challenge its own line."),
 dict(say="And if you have credit card debt at a high rate, keep paying more than the minimum first. A small challenge is still worth doing, for the habit. But the card costs more than the savings account pays.", v="toggle", title="High-rate card debt?", rows=[("Lock the payment, pay extra", True), ("Small challenge for the habit", True)]),
 # WHICH ONE
 dict(say="So which one should you pick? Steady pay and room in your budget, take the reverse fifty-two. Higher income, the envelopes. Uses cash, add the five dollar bills on top.", v="checklist3", title="Which one fits you?", items=["Steady + room: reverse 52-week", "Higher income: 100 envelopes", "Uses cash: add the $5 bills"]),
 dict(say="And if your income changes week to week, or one surprise bill can wreck a month, pick-a-number fifty-two. Full size if you can, half size if you can't. That's the one I'd pick.", v="big", lines=["TIGHT MONTHS?", "PICK-A-NUMBER 52."], sub="full or half size", color="green"),
 # PAYOFF
 dict(say="So here are the five. The fifty-two week. The reverse fifty-two. The hundred envelopes. The five dollar bill. And pick-a-number fifty-two, the one that bends instead of breaks.", v="steps", n=6),
 dict(say="Tonight, write the numbers one to fifty-two on one sheet of paper. Put it on the fridge. On your next payday, cross off the first one.", v="big", lines=["ONE SHEET.", "NEXT PAYDAY."], sub="cross off your first number", color="gold"),
 # CLOSE
 dict(say="Tell me in the comments which challenge you're trying in 2027, and which number you'll cross off first. And if you haven't built your budget yet, the zero-based budget video is the place to start.", v="endcard", next=["Zero-Based Budget", "for Beginners"], day="Watch next"),
]
PH = {0: "Q3", 1: "C1", 4: "B4", 6: "C2", 8: "Q8", 11: "MORNING", 13: "C4", 15: "Q3", 16: "A", 19: "B2", 21: "B3", 24: "HANDS", 26: "T2", 28: "C2", 29: "Q8", 31: "E6", 32: "B4", 34: "NIGHT", 36: "HANDS", 39: "D2", 40: "C4", 42: "C2"}
HERO = ()
