import json, sys
d = json.load(open(sys.argv[1]))
ch = [(0, "Why 50/30/20 never fits"), (4, "Where the rule breaks (real numbers)"), (11, "The leftover split"),
      (16, "The 60-day needs test"), (22, "Running it on 3 paychecks"), (28, "Do yours"), (31, "The bad month + $50 floor"),
      (35, "Where the future half goes"), (40, "Weekly life money"), (41, "If your pay changes every month"),
      (44, "Why it holds up in 2027"), (46, "The whole thing on one screen")]
def ts(s): s = int(s); return f"{s//60}:{s%60:02d}"
lines = [f"{ts(sum(d[:i]))} {n}" for i, n in ch]
print("\n".join(lines))
