saves = [
    {"name": "Aria","hrs":14.333333,"gold":12500},
    {"name": "Borin","hrs":2.5,"gold":450},
    {"name": "Lyra","hrs":120.75,"gold":980000}
]
for s in saves:
    print(s["name"], s["hrs"], s["gold"])




print(f"{'HERO':<8}{'TIME':>6}{'GOLD':>9}")
print("-" * 23)
for s in saves:
    n = s["name"]
    h = s["hrs"]
    g = s["gold"]
    print(f"{n:<8}{h:>5.1f}h{g:>9,}")