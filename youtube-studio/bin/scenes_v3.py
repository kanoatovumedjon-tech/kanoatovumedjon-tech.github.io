# Video 3 — 7 Bank Fees You're Paying Without Knowing. Source of truth for narration + visuals (photo edition).
FEES = ["Maintenance", "Overdraft", "ATM", "Foreign transaction", "Paper statement", "Inactivity", "Returned payment"]
SCENES = [
 # HOOK
 dict(say="Before you pay one more bank fee, watch this. Seven charges, some up to thirty-five dollars each, and number four is the one almost nobody checks.",
      v="big", lines=["7 BANK FEES", "UP TO $35 EACH"], sub="and #4 is the one almost nobody checks", color="red"),
 # TURN
 dict(say="Here's the plan. Open your banking app next to this video. For each fee, I'll show you what it looks like on your statement, and the one move that turns it off.", v="list7", n=0),
 dict(say="By the end you'll have a short list, and one phone call to make. These are example numbers. Your bank's fees will be different. This is a starting point, not a rule.",
      v="note", text="Example numbers.\nYour bank's fees will be different.", sub="A starting point, not a rule."),
 # FIND
 dict(say="First, a quick way to find them. Open the last three months of transactions, not just one. Some fees only show up every few weeks.", v="note", text="Look at 3 months,\nnot 1.", sub="Some fees only show up every few weeks."),
 dict(say="Then use the search bar in your app. Type fee. Then charge. Then service. Then item. Write down every line you find, with the date and the amount.", v="search"),
 dict(say="Three months matters, because one fee looks like nothing. The same fee three times in a row is a pattern, and a pattern is something you can stop.", v="big", lines=["ONE FEE = NOTHING.", "THREE = A PATTERN."], color="gold"),
 # FEE 1
 dict(say="Fee one. The monthly maintenance fee. It might say service charge, or account fee.", v="stmt", hi=1,
      rows=[("12/01", "GROCERY STORE", "-$64.20"), ("12/02", "MONTHLY SERVICE FEE", "-$12.00"), ("12/03", "GAS STATION", "-$38.15"), ("12/05", "PAYROLL DEPOSIT", "+$1,210.00")]),
 dict(say="Here's one version: twelve dollars a month. That's a hundred and forty-four dollars a year, for an account that does exactly what a free one does.", v="math", left="$12 × 12 months", right="$144 a year", color="red"),
 dict(say="How to kill it. Most of these fees have a waiver hidden in the fine print. Often it's a direct deposit, or a minimum balance. Search your bank's fee schedule for the word waive.", v="note", text="Search the fee schedule\nfor \"waive\".", sub="Direct deposit · minimum balance"),
 dict(say="If you can't meet it, ask the bank to move you to their no-fee account. Many banks have one. They just don't put it on the front page.", v="big", lines=["ASK FOR THE", "NO-FEE ACCOUNT."], color="green"),
 # FEE 2
 dict(say="Fee two. The overdraft fee. You spend four dollars more than you have, the bank pays it anyway, and charges you for the favour.", v="stmt", hi=2,
      rows=[("12/08", "BALANCE", "$21.40"), ("12/08", "PHARMACY", "-$25.40"), ("12/08", "OVERDRAFT ITEM FEE", "-$35.00"), ("12/09", "COFFEE SHOP", "-$4.75")]),
 dict(say="At some banks it's up to thirty-five dollars, and it can hit more than once on the same day.", v="math", left="$4 short", right="up to $35 fee", color="red"),
 dict(say="How to kill it. In the US, your bank needs your permission to cover everyday debit card purchases with overdraft. So check whether you said yes. If you did, opt out. Then the card is simply declined. Annoying, but free.",
      v="toggle", title="Account settings", rows=[("Overdraft coverage (debit card)", False)]),
 dict(say="And turn on a low-balance alert, say at fifty dollars, so you see it coming.",
      v="toggle", title="Account settings", rows=[("Overdraft coverage (debit card)", False), ("Alert when balance is below $50", True)], start=1),
 # FEE 3
 dict(say="Fee three. The ATM fee. And it's usually two fees. The machine's owner charges you, and your own bank charges you for using someone else's machine.", v="big", lines=["ONE WITHDRAWAL.", "TWO FEES."], color="red"),
 dict(say="Here's one version: three plus three. Six dollars to take out forty. Do that twice a month, and it's a hundred and forty-four dollars a year. Same as fee one.", v="math", left="($3 + $3) × 2 × 12", right="$144 a year", color="red"),
 dict(say="How to kill it. Use your bank's ATM map before you go. Or get cash back at the grocery checkout when you buy something. Most stores do it for free.", v="note", text="Use your bank's ATM map.", sub="Or get cash back at the grocery checkout."),
 # FEE 4
 dict(say="Fee four. The one almost nobody checks. The foreign transaction fee. You don't have to travel to pay it.", v="big", lines=["#4: THE FOREIGN", "TRANSACTION FEE"], sub="You don't have to travel to pay it.", color="gold"),
 dict(say="Buy something online from a shop that charges in another currency, and many debit cards add a percentage, often a few percent, as a separate tiny line, a day or two later.", v="stmt", hi=2,
      rows=[("12/10", "ONLINE SHOP (EUR)", "-$49.00"), ("12/11", "GROCERY STORE", "-$52.30"), ("12/12", "INTL TRANSACTION FEE", "-$1.47"), ("12/12", "PHONE BILL", "-$60.00")]),
 dict(say="It's small, so it hides. That's the point.", v="big", lines=["SMALL ON PURPOSE."], color="white"),
 dict(say="How to kill it. Search your statement for international, or foreign. If you find it, pay in US dollars when the shop gives you the choice, or use a card that doesn't charge it. Many don't.", v="note", text="Search: \"international\", \"foreign\".", sub="Pay in USD when offered · or use a no-fee card"),
 # FEE 5
 dict(say="Fee five. The paper statement fee. Some banks charge a couple of dollars a month to post you a piece of paper.", v="math", left="$2 × 12 months", right="$24 a year", color="red"),
 dict(say="How to kill it. Switch to e-statements in the app. It takes about a minute. If you like paper, download the PDF and print the one you actually need.", v="toggle", title="Statements", rows=[("Paper statements", False), ("E-statements", True)]),
 # FEE 6
 dict(say="Fee six. The inactivity fee. That old savings account you opened years ago and forgot about. Some banks charge a monthly fee when an account sits untouched. It slowly eats whatever was in it.", v="big", lines=["THE ACCOUNT", "YOU FORGOT."], sub="Inactivity fees slowly eat what's in it.", color="red"),
 dict(say="How to kill it. Make a list of every account in your name. If you still use one, move a dollar in and out now and then. If you don't, close it, and move the money somewhere it can do a job, like your buffer.", v="note", text="List every account\nin your name.", sub="Use it, or close it and move the money."),
 # FEE 7
 dict(say="Fee seven. The returned payment fee. A bill tries to come out, there isn't enough, the bank refuses it, and charges you anyway.", v="stmt", hi=1,
      rows=[("12/14", "ELECTRIC CO. (RETURNED)", "$0.00"), ("12/14", "RETURNED ITEM FEE", "-$35.00"), ("12/15", "PAYROLL DEPOSIT", "+$1,210.00"), ("12/16", "ELECTRIC CO. LATE FEE", "-$15.00")]),
 dict(say="Then the company you were paying may charge a late fee too. Two fees for one bad day.", v="big", lines=["TWO FEES FOR", "ONE BAD DAY."], color="red"),
 dict(say="How to kill it. Line up your automatic payments with your payday, not the first of the month. Most companies let you change the date. And the low-balance alert from fee two protects you here too.", v="note", text="Move bill dates\nto just after payday.", sub="Most companies let you change it."),
 # TALLY
 dict(say="Let's put the example numbers together, just to see the size of it. Maintenance, a hundred and forty-four a year. Two ATM withdrawals a month, another hundred and forty-four. Paper statements, twenty-four. One overdraft, thirty-five. One returned payment, another thirty-five.",
      v="tally", rows=[("Maintenance", 144), ("ATM, twice a month", 144), ("Paper statements", 24), ("One overdraft", 35), ("One returned payment", 35)]),
 dict(say="That's three hundred and eighty-two dollars in one year. And that's a quiet year, without the bad weeks where overdrafts stack up.", v="big", lines=["$382 A YEAR"], sub="Example numbers. A quiet year.", color="red"),
 dict(say="On two thousand a month, that's most of a week's groceries, or a real start on a one-month buffer. Your numbers will be different. Maybe you only have one of these. But one is still worth a phone call.", v="note", text="Even one fee\nis worth a phone call.", sub="Your numbers will be different."),
 # PAYOFF
 dict(say="Here's what I promised. One phone call. Call your bank, and say this.", v="big", lines=["ONE PHONE CALL."], color="gold"),
 dict(say="I'd like to remove this fee. Is there a no-fee version of my account?", v="quote", text="\"I'd like to remove this fee.\nIs there a no-fee version\nof my account?\""),
 dict(say="If the fee was recent, ask one more thing. Can you refund it, as a one-time courtesy? They don't always say yes. But asking costs you nothing.", v="quote", text="\"Can you refund it\nas a one-time courtesy?\"", sub="Asking costs nothing."),
 dict(say="If the answer is no to everything, that's your answer too. Credit unions and online banks often have accounts with none of these fees.", v="note", text="No to everything?", sub="Credit unions and online banks often charge none of these."),
 # RECAP
 dict(say="So, one more time. Maintenance. Overdraft. ATM. Foreign transaction. Paper statement. Inactivity. Returned payment. Even one of these, every month, is real money leaving a tight budget for nothing.", v="list7", n=7),
 # CLOSE
 dict(say="Once those fees are gone, you'll have a little more left over each month. If you want to know exactly where that money should go, the leftover split video is right here.", v="endcard", next=["The 50/30/20", "Rule Is Broken"], day="Watch next"),
]
PH = {0: "B1", 1: "B1", 2: "HANDS", 3: "B1", 6: "B1", 9: "TABLE", 10: "B3", 11: "B3", 12: "B3", 14: "B2", 17: "TABLE", 19: "TABLE",
      21: "HANDS", 23: "NIGHT", 25: "A", 27: "A", 28: "TABLE", 29: "NIGHT", 30: "MORNING", 31: "B4", 34: "MORNING", 35: "TABLE", 36: "B4"}
HERO = ()
