# Video 7 — Starting 2027 with $0 saved: four weeks to $200 by January 31 (example).
# Example math (illustrative, labelled as examples on screen):
#   week 2 "find $100": cancel one subscription $15 + switch off one bank fee $12 + sell one thing $73 = $100
#   week 3 one grocery week (video 6 method): $60 less than usual
#   week 4 payday skim: $20 x 2 paydays in late January = $40
#   total by Jan 31: 100 + 60 + 40 = $200
STEPS_TITLE = "4 weeks to your first $200"
STEPS = ["Week 1: Map one month", "Week 2: Find $100", "Week 3: One grocery week", "Week 4: Automate $20", "February: Keep two habits"]
SCENES = [
 # HOOK (71)
 dict(say="Before you set a 2027 money resolution, watch this. Zero to two hundred dollars by January thirty-first. And week two is the one nobody does.",
      v="big", lines=["$0 → $200", "BY JANUARY 31."], sub="no resolution needed", color="gold"),
 # TURN
 dict(say="Here's what this video does. No big goal, no new app. One small job each week of January. By the end of the month, you have your first two hundred dollars saved.", v="steps", n=0),
 dict(say="These are example numbers. Yours will be different. This is a starting point, not a rule.", v="note", text="Example numbers.\nYours will be different.", sub="A starting point, not a rule."),
 # WHY RESOLUTIONS FAIL
 dict(say="Most money resolutions sound like this. Save a thousand dollars this year. Spend less. Finally get organized. They're big, they're vague, and by February they're gone.",
      v="checklist3", title="Resolutions that fade", items=["“Save $1,000 this year”", "“Spend less”", "“Get organized”"]),
 dict(say="The problem isn't you. A big goal with no first step feels heavy every single day. A small job with a date on it gets done. So we're doing four small jobs.", v="big", lines=["SMALL JOB.", "REAL DATE."], sub="beats a big goal", color="green"),
 # WEEK 1
 dict(say="Week one. Map one month. Open your banking app and look at the last thirty days. That's it. No budget yet.", v="steps", n=1),
 dict(say="Sort every charge into three groups. Bills, like rent, phone, and insurance. Food, meaning groceries and takeout. And everything else. Add up each group. Most people are surprised by the third one.",
      v="checklist3", title="Last 30 days, three groups", items=["Bills: rent, phone, insurance", "Food: groceries + takeout", "Everything else"]),
 dict(say="While you're in there, circle two things. Any subscription you forgot about. And any bank fee. You'll need both next week.", v="note", text="Circle two things:", sub="a forgotten subscription · a bank fee"),
 # WEEK 2
 dict(say="Week two. The one nobody does. Find one hundred dollars. Not by earning more. By finding money that's already leaking or sitting in a closet.", v="steps", n=2),
 dict(say="In the example, it comes from three places. Cancel the subscription you circled, fifteen dollars a month. Turn off the bank fee, twelve dollars. If you watched the bank fees video, you know the phone call.",
      v="toggle", title="This week", rows=[("Forgotten subscription · $15", False), ("Monthly bank fee · $12", False)]),
 dict(say="Then sell one thing you don't use. A jacket, a game console, a tool in the garage. In the example it sells for seventy-three dollars. Fifteen plus twelve plus seventy-three. One hundred dollars.", v="math", left="$15 + $12 + $73", right="$100 found", color="green"),
 dict(say="Here's why nobody does it. Selling one thing feels like a hassle, and canceling feels like losing something. But it's one afternoon. And it's the fastest hundred dollars of the whole month.", v="big", lines=["ONE AFTERNOON.", "$100."], sub="the fastest money of the month", color="gold"),
 # WEEK 3
 dict(say="Week three. One grocery week. Use the plan from the last video. Shop your kitchen first, plan three dinners and cook each one twice, and make one trip with one list.", v="steps", n=3),
 dict(say="In that example, one week dropped from a hundred twenty dollars to about sixty. Do it for just one week in January, and that's sixty dollars that stays in your account.", v="math", left="One grocery week", right="≈ $60 kept", color="green"),
 dict(say="And move it the same day. Whatever you didn't spend, send it to a separate savings account before the weekend. Money that sits in checking finds a way out.", v="toggle", title="After shopping day", rows=[("Move what's left to savings", True), ("Leave it in checking", False)]),
 # WEEK 4
 dict(say="Week four. Automate twenty dollars. This is the step that keeps going after January ends.", v="steps", n=4),
 dict(say="Set an automatic transfer of twenty dollars to savings, every payday, on payday. Not at the end of the month. If you get paid every two weeks, that's two transfers by the end of January. Forty dollars.",
      v="checklist3", title="Set it once", items=["$20 to savings", "Every payday, on payday", "Separate account, a little hard to reach"]),
 dict(say="Twenty is small on purpose. You won't miss it, so you won't turn it off. Later, when it feels easy, you raise it. That's how this becomes a habit instead of a resolution.", v="note", text="Small on purpose.", sub="Easy to keep. Raise it later."),
 # TALLY
 dict(say="So let's add up January. One hundred from week two. Sixty from the grocery week. Forty from two paydays.",
      v="tally", title="January, by the 31st (example)", total="Saved", color="green", rows=[("Subscription canceled", 15), ("Bank fee off", 12), ("Sold one thing", 73), ("One grocery week", 60), ("Payday skim x2", 40)]),
 dict(say="Two hundred dollars. From zero. In one month, without a raise. That's your starter cushion, the same two hundred dollars from the one paycheck ahead video.", v="big", lines=["$200.", "FROM ZERO."], sub="your starter cushion", color="green"),
 # STEP 5
 dict(say="February. Keep two habits. Not all four. Just two.", v="steps", n=5),
 dict(say="Keep the twenty dollar skim running. And keep one list, one trip for groceries. Those two keep working every month without any extra effort. The subscription and the fee stay off for good.",
      v="toggle", title="Keep running in February", rows=[("$20 every payday", True), ("One list, one trip", True)]),
 # BAD WEEK
 dict(say="If you miss a week, don't restart the month. Just do the next job. If January gets away from you completely, start on February first. The plan works in any month.", v="note", text="Missed a week? Do the next job.", sub="This works in any month."),
 # PAYOFF
 dict(say="So here's the whole plan. Week one, map one month. Week two, find a hundred dollars. Week three, one grocery week. Week four, automate twenty. And in February, keep two habits.", v="steps", n=6),
 dict(say="In the example, that's zero to two hundred dollars by January thirty-first. And it starts with thirty days of your own bank app.", v="math", left="Four small jobs", right="$0 → $200", color="green"),
 # CLOSE
 dict(say="Tell me in the comments which week will be hardest for you. And when you have your two hundred dollars, this video shows what to do next.", v="endcard", next=["How to Get One", "Paycheck Ahead"], day="Watch next"),
]
PH = {0: "C1", 3: "HANDS", 5: "C1", 8: "C3", 9: "B4", 10: "C3", 12: "E5", 14: "E6", 15: "MORNING", 16: "C2", 18: "C2", 20: "C4", 22: "NIGHT", 23: "C2", 25: "E6"}
HERO = ()
