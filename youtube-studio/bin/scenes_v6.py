# Video 6 — Groceries on a low income: a $120 week down to about $60 (one person, example).
# Example math (illustrative prices, labelled as examples on screen):
#   basket: rice 3, beans 4, eggs 4, oats 4, chicken thighs 9, frozen veg 6, potatoes 5, fruit 5,
#           pasta+sauce 4, bread+PB 6, milk 4, onions+tuna 3  = $57
#   the $120 week = $57 planned + $42 three "quick" trips + $12 name brands + $9 thrown out = $120
#   $63/week difference ~ $270/month (63*52/12 = 273)
STEPS_TITLE = "5 steps to a $60 grocery week"
STEPS = ["Shop your kitchen first", "Plan 3 dinners, cook twice", "One list, one trip", "Store brand + unit price", "Keep the change"]
SCENES = [
 # HOOK (69)
 dict(say="Before your next grocery trip, watch this. A hundred and twenty dollar week can drop to sixty. And step three is the one nobody does.",
      v="big", lines=["$120 → $60", "ONE WEEK."], sub="same person, same store", color="gold"),
 # TURN
 dict(say="Here's what this video does. First we find where the extra money actually goes. Then five steps, and a full sixty dollar week, item by item.", v="steps", n=0),
 dict(say="These are example numbers for one person. Prices change by store and by state. This is a starting point, not a rule.", v="note", text="Example prices.\nYours will be different.", sub="A starting point, not a rule."),
 # WHERE IT GOES
 dict(say="Here's the example. Someone spends a hundred and twenty dollars a week on food. But the food they actually planned costs about fifty-seven. So where does the other sixty-three go?", v="math", left="$120 spent", right="$57 planned + $63 ?", color="red"),
 dict(say="Three quick trips during the week. Fifteen dollars, twelve, fifteen. Name brands where the store brand was right there. And food that went bad in the fridge.",
      v="tally", title="Where the extra went (example)", total="Per week", rows=[("3 “quick” trips", 42), ("Name brands", 12), ("Food thrown out", 9)]),
 dict(say="Sixty-three dollars a week is about two hundred seventy a month. Not because food is expensive. Because of how the week is set up.", v="big", lines=["$63 A WEEK", "≈ $270 A MONTH."], sub="not the food. the setup.", color="red"),
 # STEP 1
 dict(say="Step one. Shop your kitchen first. Before you write anything down, open the fridge, the freezer, and the cupboard.", v="steps", n=1),
 dict(say="Write down what needs to be eaten this week. The half bag of rice. The frozen vegetables. The eggs. Those go into your meals first, so you buy less and throw out less.",
      v="checklist3", title="Before the list, check:", items=["Fridge: what goes bad first", "Freezer: what's already there", "Cupboard: rice, pasta, cans"]),
 # STEP 2
 dict(say="Step two. Plan three dinners, and cook each one twice. Not seven different meals. Three. Every dinner makes tomorrow's lunch or dinner too.", v="steps", n=2),
 dict(say="For example. Chicken and rice with vegetables. Beans and potatoes. Pasta with tuna. Breakfast is oats or eggs. Lunch is yesterday's dinner. Simple, cheap, and you're not deciding every night.",
      v="checklist3", title="Example week", items=["Chicken, rice + frozen veg", "Bean + potato skillet", "Pasta with tuna"]),
 dict(say="Cook on one evening if you can. Make the big pot of rice, the pan of chicken, the beans. Put half in containers right away. If it's already portioned, you eat it instead of ordering food at nine at night.",
      v="note", text="Cook once. Portion right away.", sub="Ready food beats takeout at 9 p.m."),
 # STEP 3
 dict(say="Step three. The one nobody does. One list, one trip. You shop once a week, with a list, and you don't go back.", v="steps", n=3),
 dict(say="The quick trips are where the money goes. You go in for milk and come out with fifteen dollars of things that weren't on the list. In the example, that's forty-two dollars a week.", v="math", left="3 quick trips", right="$42 a week", color="red"),
 dict(say="So the rule is simple. If something runs out midweek, you make do until shopping day. Out of milk? Water in the oats, just this once. It feels small. It's the biggest number on the list.",
      v="toggle", title="Your grocery rule", rows=[("One trip a week", True), ("Quick trips midweek", False)]),
 dict(say="Two small things help here. Eat before you go, because hungry shopping adds things to the cart. And skip the checkout aisle. Those drinks and snacks by the register are placed there on purpose.",
      v="checklist3", title="On shopping day", items=["Eat before you go", "Stick to the list", "Skip the checkout aisle"]),
 dict(say="And bring a hard limit. Some people take sixty dollars in cash. Some keep a running total on their phone calculator as they shop. When you hit the number, you're done.", v="note", text="Bring a hard limit.", sub="Cash, or a running total on your phone."),
 # STEP 4
 dict(say="Step four. Store brand, and the unit price. Two habits that take ten seconds each.", v="steps", n=4),
 dict(say="Store brand rice, beans, oats, and frozen vegetables are usually the same kind of food for less. Then look at the small print on the shelf tag. The unit price. Price per ounce, or per pound. That tells you which size is really cheaper.",
      v="checklist3", title="On the shelf tag, look for:", items=["Store brand next to the name brand", "Unit price: per oz or per lb", "Lowest unit price wins"]),
 dict(say="In the example, that's twelve dollars a week. Same food, different label.", v="math", left="Store brand + unit price", right="≈ $12 a week", color="green"),
 # THE BASKET
 dict(say="So here's what a sixty dollar week can look like for one person. Rice, beans, eggs, oats. Chicken thighs. Frozen vegetables, potatoes, fruit. Pasta, bread, peanut butter, milk.",
      v="stmt", head="EXAMPLE GROCERY LIST", note="one person, one week", rows=[("", "Rice, beans, oats, pasta + sauce", "$15"), ("", "Eggs, milk, bread + peanut butter", "$14"), ("", "Chicken thighs, onions + canned tuna", "$12"), ("", "Frozen veg, potatoes, fruit", "$16"), ("", "Total", "$57")], hi=4),
 dict(say="Fifty-seven dollars. Three dollars left under the limit. Your prices will be different, but the shape is what matters. Cheap staples, a few proteins, and frozen vegetables that don't go bad.", v="big", lines=["$57.", "$3 UNDER."], sub="example prices", color="green"),
 # STEP 5
 dict(say="Step five. Keep the change. This is the part that makes it worth it.", v="steps", n=5),
 dict(say="Whatever you didn't spend this week, move it the same day. If you watched the last few videos, it goes to your two hundred dollar cushion first. Then to getting a month ahead.",
      v="toggle", title="After shopping day", rows=[("Move what's left to savings", True), ("Leave it in checking", False)]),
 # HELP
 dict(say="And one more thing. If money is really tight right now, there's help built for exactly this. SNAP, and local food pantries. Look up what you qualify for. Using it is part of a plan, not a failure.", v="note", text="Tight month? Use the help.", sub="SNAP · local food pantries"),
 # BAD WEEK
 dict(say="Some weeks you'll go over. A birthday, a sick day, a long shift. That's fine. Don't throw out the plan. Next week, one list, one trip, again.", v="note", text="Went over? That's fine.", sub="Next week: one list, one trip."),
 # PAYOFF
 dict(say="So here's the whole plan. Shop your kitchen first. Plan three dinners, cook each one twice. One list, one trip. Store brand and the unit price. And keep the change.", v="steps", n=6),
 dict(say="In the example, that's sixty-three dollars a week back. About two hundred seventy a month. And it starts with the food you already have.", v="math", left="$120 → $57 a week", right="≈ $270 a month back", color="green"),
 # CLOSE
 dict(say="Tell me in the comments what your grocery week costs right now. And if you want somewhere to put that money, the one paycheck ahead video is right here.", v="endcard", next=["How to Get One", "Paycheck Ahead"], day="Watch next"),
]
PH = {0: "E2", 3: "E2", 6: "E3", 8: "E5", 10: "TABLE", 11: "E2", 14: "E3", 16: "E5", 19: "E5", 21: "E6", 23: "NIGHT", 24: "E3", 25: "E6", 27: "E6"}
HERO = ()
