# Video 5 — The minimum payment trap. Source of truth for narration + visuals (photo edition, render4).
# Example math (computed, see videos/05-minimum-payment/script.md):
#   $3,000 at 24% APR, minimum = 1% of balance + that month's interest (first minimum $90, floor $25)
#   minimums only: 183 months, $7,887 paid ($4,887 interest)
#   fixed $90:      56 months, $4,993 paid ($1,993 interest)
#   fixed $140:     29 months, $3,957 paid ($957 interest)
#   fixed $140 at 18%: 27 months, $3,646 paid ($646 interest)
STEPS_TITLE = "5 steps out of the minimum trap"
STEPS = ["Read the warning box", "Lock the payment", "Add $50 from the skim", "Ask for a lower rate", "Stop the refill"]
SCENES = [
 # HOOK (A, 70)
 dict(say="Before you pay one more credit card minimum, watch this. In this example, three thousand dollars takes fifteen years to pay off. And step two is the one nobody tells you.",
      v="big", lines=["$3,000.", "15 YEARS."], sub="paying only the minimum", color="red"),
 # TURN
 dict(say="Here's what this video does. We look at why the minimum is built to stay small. Then five steps get the same card paid off in under two and a half years.", v="steps", n=0),
 dict(say="These are example numbers. Your card's rate and minimum will be different. This is a starting point, not a rule.", v="note", text="Example numbers.\nYour card will be different.", sub="A starting point, not a rule."),
 # THE TRAP
 dict(say="Here's the example card. Three thousand dollars, at twenty-four percent interest. In this example, the minimum is one percent of the balance, plus that month's interest. That's a common way to set it, but check your own card's terms.",
      v="stmt", rows=[("", "New balance", "$3,000.00"), ("", "Interest rate (APR)", "24%"), ("", "Minimum payment due", "$90.00")], hi=2),
 dict(say="So the first minimum is ninety dollars. Sixty of that is interest. Only thirty dollars actually pays down what you owe.", v="math", left="$90 minimum", right="$60 interest + $30", color="red"),
 dict(say="And here's the trap. As the balance drops, the minimum drops with it. Next month it's a little less. Then a little less again. It feels like progress. It's the reason it takes so long.", v="big", lines=["THE MINIMUM", "SHRINKS."], sub="so the debt barely moves", color="gold"),
 dict(say="Pay only the minimum, every month, and in this example it takes one hundred eighty-three months. That's over fifteen years. You pay about seventy-nine hundred dollars for a three thousand dollar balance.", v="math", left="Minimums only", right="15 years · $7,887", color="red"),
 dict(say="Nearly forty-nine hundred of that is interest. More than the card balance itself. Not because you did something wrong. Because the minimum is designed to keep you paying.", v="note", text="$4,887 in interest.", sub="More than the balance itself."),
 # STEP 1
 dict(say="Step one. Read the warning box. In the US, card statements have to show a minimum payment warning: how long it takes, and what it costs, if you only pay the minimum.", v="steps", n=1),
 dict(say="Find it on your statement or in your app. Look for the words minimum payment warning. Write down two numbers: how many years, and the total you'd pay. That's the number we're about to shrink.",
      v="checklist3", title="On your statement, find:", items=["“Minimum Payment Warning”", "How many years it takes", "The total you would pay"]),
 # STEP 2
 dict(say="Step two. The one nobody tells you. Lock the payment. Whatever this month's minimum is, pay that same amount every month, even when the card asks for less.", v="steps", n=2),
 dict(say="In the example, that's ninety dollars. Every month. When the bill says eighty-seven, you still pay ninety. When it says sixty, you still pay ninety.", v="toggle", title="Your payment rule", rows=[("Pay $90 every month", True), ("Even when it asks for less", True)]),
 dict(say="That's not a cent more than you're paying today. But it changes everything. Fifty-six months instead of a hundred eighty-three. Under five years instead of fifteen.", v="compare",
      rows=[("Minimums only", 183, "$4,887 interest"), ("Lock at $90", 56, "$1,993 interest")]),
 dict(say="And you save about twenty-nine hundred dollars in interest. Same payment as today. You just stop letting it shrink.", v="math", left="Same $90, locked", right="≈ $2,900 saved", color="green"),
 # STEP 3
 dict(say="Step three. Add fifty dollars. If you watched the last video, this is where the payday skim goes once you're a month ahead. If you're not there yet, build the two hundred dollar cushion first, then add this.", v="steps", n=3),
 dict(say="Ninety plus fifty is a hundred forty a month. In the example, the card is gone in twenty-nine months. A little under two and a half years. And the interest drops to about nine hundred fifty dollars.", v="compare",
      rows=[("Minimums only", 183, "$4,887 interest"), ("Lock at $90", 56, "$1,993 interest"), ("Lock at $140", 29, "$957 interest")]),
 dict(say="Can't find fifty? Start with twenty. Every extra dollar goes straight to the balance, not to interest. The amount matters less than locking it.", v="note", text="Can't find $50? Start at $20.", sub="Every extra dollar hits the balance."),
 # STEP 4
 dict(say="Step four. Ask for a lower rate. It takes one phone call, and the worst answer is no.", v="steps", n=4),
 dict(say="Call the number on the back of the card. Say: I've been paying on time, and I'd like a lower interest rate. What can you offer? If they say no, ask if there's a hardship program. Some cards have one, and they don't advertise it.",
      v="quote", text="“I've been paying on time.\nI'd like a lower interest rate.\nWhat can you offer?”", sub="If no: ask about a hardship program."),
 dict(say="It doesn't always work. But say they drop you from twenty-four to eighteen percent. At a hundred forty a month, the interest falls to about six hundred fifty dollars.", v="math", left="$140 at 18% instead of 24%", right="≈ $646 interest", color="green"),
 # STEP 5
 dict(say="Step five. Stop the refill. None of this works if the card keeps filling back up.", v="steps", n=5),
 dict(say="Take the card out of your phone wallet and your online shopping accounts. Don't close it, just stop using it. Keep the two hundred dollar cushion from the last video, so the next flat tire doesn't go on the card.",
      v="checklist3", title="Stop the refill", items=["Remove it from phone wallet + shopping sites", "Don't close it, just stop using it", "Emergencies come from the $200 cushion"]),
 dict(say="Then set the locked payment on autopay, for the day after payday. Not the minimum. The fixed amount. Many card apps let you choose a fixed payment amount.", v="toggle", title="Card autopay", rows=[("Pay minimum", False), ("Pay fixed amount: $140", True)], start=0),
 # MORE THAN ONE CARD
 dict(say="What if you have more than one card? Lock the payment on every card. Then send the extra fifty to the one with the highest rate. When it's gone, roll its whole payment into the next one.", v="note", text="More than one card?", sub="Lock all. Extra goes to the highest rate."),
 dict(say="That's the same order as the leftover split video. Debt above about ten percent gets the extra, after your buffer is in place.", v="note", text="Buffer first.", sub="Then debt above ~10%, highest rate first."),
 # BAD MONTH
 dict(say="And if one month you can only pay the minimum, pay the minimum. Never miss it. A missed payment costs a fee and can raise your rate. Next month, go back to the locked amount.", v="note", text="Bad month? Pay the minimum.", sub="Never miss it. Lock again next month."),
 # PAYOFF
 dict(say="So here's the whole plan on one screen. Read the warning box. Lock the payment so it never shrinks. Add fifty from the skim. Ask for a lower rate. And stop the card from filling back up.", v="steps", n=6),
 dict(say="In the example, that turns fifteen years into about two and a half. And it starts with the payment you're already making.", v="compare",
      rows=[("Minimums only", 183, "$4,887 interest"), ("Lock at $140", 29, "$957 interest")]),
 # CLOSE
 dict(say="Tell me in the comments what your warning box says: how many years. And if you're not one month ahead yet, that video is right here.", v="endcard", next=["How to Get One", "Paycheck Ahead"], day="Watch next"),
]
PH = {0: "D1", 2: "HANDS", 3: "B1", 5: "NIGHT", 7: "D1", 8: "B1", 10: "TABLE", 14: "C2", 16: "MORNING", 17: "D2", 19: "D2", 20: "B3",
      23: "NIGHT", 24: "TABLE", 25: "MORNING", 26: "C1", 28: "MORNING", 29: "MORNING"}
HERO = ()
