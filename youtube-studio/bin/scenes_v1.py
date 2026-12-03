# Video 1 — Living on $2,000 a Month. Source of truth for narration + visuals.
# Each scene = one narration chunk (voiced separately) + one visual.

ROWS = [
    # label, amount, source, note, colour
    ("Buffer savings",      "$100", "Paycheck 1 · day 1", "automatic",        "green"),
    ("Rent + utilities",    "$900", "$450 + $450",        "set aside",        "white"),
    ("Groceries",           "$300", "$150 + $150",        "a ceiling",        "white"),
    ("Transport",           "$200", "Paycheck 2",         "gas · transit · insurance", "white"),
    ("Phone + internet",    "$80",  "Paycheck 2",         "",                 "white"),
    ("Debt minimums",       "$100", "$80 + $20",          "by due date",      "white"),
    ("Irregular costs",     "$120", "Paycheck 1",         "own account",      "white"),
    ("Personal / fun",      "$200", "$50 every week",     "",                 "gold"),
]

SCENES = [
 # HOOK
 dict(say="Stop budgeting two thousand dollars a month the way everyone told you.", v="drain"),
 dict(say="You'll go broke by week three. Here's the order that actually works.", v="big", lines=["BROKE BY WEEK 3?"], sub="Here's the order that works.", color="red"),
 # TURN
 dict(say="In the next few minutes we're going to fill in this table. Eight lines. Every dollar of a two-thousand-dollar month gets a job before the month starts.", v="table", n=0),
 dict(say="And we're not just picking the amounts. We're picking the order. Because on a tight income, the order you pay things in matters more than the amounts.", v="big", lines=["THE ORDER", "> THE AMOUNTS"], color="gold"),
 dict(say="One thing first. These are example numbers. Your rent will be different. Treat this as a starting point, not a rule.", v="note", text="Example numbers.\nYour rent will be different.", sub="A starting point, not a rule."),
 # BEAT 1
 dict(say="You've heard of fifty thirty twenty. Half your money on needs, thirty percent on wants, twenty percent on savings.", v="pie", stage=0),
 dict(say="On two thousand a month, that's a thousand dollars for needs. Six hundred for wants. Four hundred into savings.", v="pie", stage=1),
 dict(say="Now put a nine-hundred-dollar rent into that thousand. You have a hundred dollars left for groceries, power, your phone, and getting to work.", v="pie", stage=2),
 dict(say="It doesn't fit. And it was never going to.", v="big", lines=["IT DOESN'T FIT."], color="red"),
 dict(say="The rule isn't wrong. It was built for bigger incomes. At two thousand, needs eat more than half, and the wants bucket is where the plan quietly falls apart.", v="note", text="The rule isn't wrong.\nIt's built for bigger incomes.", sub=""),
 dict(say="So we're throwing out percentages, and building from the bottom up.", v="big", lines=["BOTTOM UP."], color="white"),
 # BEAT 2
 dict(say="Most people on this income are paid every two weeks. So the month isn't really two thousand dollars. It's two piles of roughly a thousand.", v="paychecks", stage=0),
 dict(say="Here's the trap. Rent comes out of the first paycheck and takes almost all of it.", v="paychecks", stage=1),
 dict(say="The second one feels like free money. You spend it.", v="paychecks", stage=2),
 dict(say="Then the phone bill, the car insurance, the card minimum, all land in the same week, and there's nothing there.", v="bills"),
 dict(say="That's the week-three crash. It's not a spending problem. It's a timing problem.", v="big", lines=["NOT SPENDING.", "TIMING."], color="gold"),
 dict(say="So the rule for this whole budget: every bill gets assigned to a paycheck before the month starts. Let's fill the table, in order.", v="note", text="Every bill gets a paycheck\nBEFORE the month starts.", sub="The rule."),
 # LINE 1
 dict(say="Line one is savings, and it goes first. A hundred dollars. On payday, automatically, into a separate account you don't see on your banking app's home screen.", v="table", n=1, new=0),
 dict(say="Why first, when money is tight? Because anything you save at the end of the month doesn't exist. There is no end of the month on two thousand dollars. There's only the next bill.", v="big", lines=["\"END OF THE MONTH\"", "DOESN'T EXIST."], color="white"),
 dict(say="A hundred a month is twelve hundred a year. That's not wealth. It's the car repair that doesn't go on a credit card. That's the whole job of this line.", v="jar"),
 # LINE 2
 dict(say="Line two: rent and utilities together. Nine hundred dollars in this example. But here's the first fix. Not nine hundred out of paycheck one.", v="table", n=2, new=1),
 dict(say="Four hundred and fifty from each paycheck, moved into the account the rent comes out of. Now paycheck one isn't wiped out on day one, and paycheck two already has a job.", v="paychecks", stage=3),
 dict(say="Put utilities in the same line as rent. They're both the roof, and keeping them together stops the power bill from surprising you.", v="note", text="Rent + utilities = \"the roof\"", sub="One line. No surprises."),
 dict(say="And if your housing is over a thousand on a two-thousand income, the rest of this table gets very hard. Stay with me. I'll come back to that at the end, because it's the most important part.", v="big", lines=["RENT > $1,000?"], sub="Stay to the end.", color="red"),
 # LINE 3
 dict(say="Line three: groceries. Three hundred dollars, split in half. A hundred and fifty from each paycheck.", v="table", n=3, new=2),
 dict(say="Splitting it is the point. If all three hundred sits in one paycheck, the first two weeks eat like kings, and the last week eats rice.", v="big", lines=["WEEKS 1-2: KINGS", "WEEK 4: RICE"], color="white"),
 dict(say="Check the number on the fifteenth. If you're over, the second half of the month gets tighter, not the savings line. Savings already left on day one. That's why it went first.", v="checkpoint"),
 # LINE 4
 dict(say="Line four: transport. Gas, transit pass, car insurance. Two hundred dollars, from paycheck two.", v="table", n=4, new=3),
 dict(say="Notice we keep loading paycheck two on purpose, so it stops feeling like free money. It already has jobs.", v="note", text="Paycheck 2 isn't free money.", sub="It already has jobs."),
 # LINE 5
 dict(say="Line five: phone and internet. Eighty dollars, paycheck two.", v="table", n=5, new=4),
 dict(say="This is the easiest line to cut, and almost nobody does. If yours is over eighty, a prepaid plan on the same network is often the fastest money you'll ever save. Ten minutes, once.", v="note", text="Over $80?", sub="Check a prepaid plan. Ten minutes, once."),
 # LINE 6
 dict(say="Line six: minimum payments on any debt. A hundred dollars in this example.", v="table", n=6, new=5),
 dict(say="Two rules here. Pay every minimum, every month, no exceptions, because a missed payment costs more than the payment.", v="note", text="Rule 1: never miss a minimum.", sub="A missed payment costs more than the payment."),
 dict(say="And if you can, call and ask to move the due date so it lands right after a paycheck. Many lenders will let you. It costs nothing to ask.", v="note", text="Rule 2: move the due date.", sub="Right after a paycheck. It costs nothing to ask."),
 # LINE 7
 dict(say="Line seven is the one that saves the whole budget. Irregular costs. A hundred and twenty a month.", v="table", n=7, new=6),
 dict(say="These are the things that aren't monthly but always happen. Birthdays. A tire. A doctor's copay. That yearly subscription you forgot about.", v="irregular"),
 dict(say="Write down every one of those from last year. Add them up. Divide by twelve. That's your number.", v="formula"),
 dict(say="Put it in its own account every month. When the tire goes, it's not an emergency. It's just a bill you already paid for.", v="big", lines=["NOT AN EMERGENCY.", "A BILL YOU ALREADY PAID."], color="green"),
 # LINE 8
 dict(say="Line eight: everything else. Takeout, a drink with friends, the things that make life worth it. Two hundred dollars.", v="table", n=8, new=7),
 dict(say="But don't give yourself two hundred a month. Give yourself fifty a week. Same money.", v="split4"),
 dict(say="Two hundred on the first of the month feels like a lot, and it's gone by the tenth. Fifty on Monday is a number your brain can actually track. When it's gone, the week's done. Next Monday you get fifty more.", v="note", text="$50 every Monday.", sub="When it's gone, the week's done."),
 # ADJUST
 dict(say="Now, maybe you don't earn exactly two thousand. Here's how to bend the table without breaking it.", v="columns"),
 dict(say="If you earn less, say eighteen hundred, don't cut the buffer to zero. Shrink it to fifty, and take the rest from the weekly money and from groceries. It hurts. But the buffer is what stops one bad month from turning into a year of card debt.", v="note", text="$1,800? Keep the buffer alive.", sub="$100 → $50. Never $0."),
 dict(say="If you earn more, say twenty-four hundred, here's the mistake almost everyone makes. The extra four hundred spreads across every line, and disappears.", v="note", text="$2,400? Don't let +$400 disappear.", sub=""),
 dict(say="Give it a job before it arrives. Half to the buffer, until you have one month of expenses saved. The other half to your smallest debt, until it's gone.", v="split2"),
 dict(say="The table isn't the point. The point is that no dollar is ever left over. Left-over money is just money that hasn't been spent yet.", v="big", lines=["NO DOLLAR IS", "\"LEFT OVER\"."], color="gold"),
 # PAYOFF
 dict(say="So that's the budget. Here it is in one piece.", v="table", n=8, mode="full"),
 dict(say="Buffer, a hundred, first. Rent and utilities, nine hundred, half from each paycheck. Groceries, three hundred, split in half. Transport, two hundred. Phone, eighty. Debt minimums, a hundred. Irregular costs, a hundred and twenty. And fifty dollars a week for you.", v="table", n=8, mode="sweep"),
 dict(say="Two thousand dollars. Every dollar has a job before the month starts, and every bill knows which paycheck it comes from. The full table is in the description, so you can copy it and put in your own numbers.", v="table", n=8, mode="total"),
 dict(say="And the promise I made. If your housing is over a thousand, no table will save you. That's not a budgeting problem. It's a housing problem, and it's the one change that moves every other line.", v="big", lines=["RENT > $1,000"], sub="is a housing problem, not a budgeting problem.", color="red"),
 dict(say="A roommate, a cheaper place at the next lease, or more income. That's the honest answer.", v="note", text="Roommate · Cheaper lease · More income", sub="The honest answer."),
 # CLOSE
 dict(say="On Wednesday: why fifty thirty twenty is broken for most people, and the split that replaces it. Subscribe, so it's waiting for you.", v="endcard"),
]
