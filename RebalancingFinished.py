# Simple calculator for no sell rebalancing any portfolio with 4 or less assets.

def read_float(prompt):
    while True:
        try:
            return float(input(prompt).strip().replace("$",""))
        except ValueError:
            print("Enter a number.")

voo  = read_float("VOO: $")
vxus = read_float("VXUS: $")
avuv = read_float("AVUV: $")
avdv = read_float("AVDV: $")

itotal = voo + vxus + avuv + avdv
if itotal <= 0:
    raise SystemExit("Total is $0. Get your money up.")

cent_voo  = (voo  / itotal) * 100
cent_vxus = (vxus / itotal) * 100
cent_avuv = (avuv / itotal) * 100
cent_avdv = (avdv / itotal) * 100

print(f"Current VOO allocation: {cent_voo:.2f}%")
print(f"Current VXUS allocation: {cent_vxus:.2f}%")
print(f"Current AVUV allocation: {cent_avuv:.2f}%")
print(f"Current AVDV allocation: {cent_avdv:.2f}%")

ask = input("Change ideal allocations?\n").strip().lower()
if ask == "yes":
    goal_voo  = read_float("% goal VOO: ")
    goal_vxus = read_float("% goal VXUS: ")
    goal_avuv = read_float("% goal AVUV: ")
    goal_avdv = read_float("% goal AVDV: ")
else:
    goal_voo, goal_vxus, goal_avuv, goal_avdv = 50.0, 20.0, 20.0, 10.0

goal_sum = goal_voo + goal_vxus + goal_avuv + goal_avdv
if goal_sum <= 0:
    raise SystemExit("Goal weights must add to > 0.")
if abs(goal_sum - 100.0) > 1e-6:
    print(f"(Normalizing goals from {goal_sum:.2f}% to 100%.)")
    goal_voo  = goal_voo  * 100.0 / goal_sum
    goal_vxus = goal_vxus * 100.0 / goal_sum
    goal_avuv = goal_avuv * 100.0 / goal_sum
    goal_avdv = goal_avdv * 100.0 / goal_sum

cash = read_float("How much $$$ do you want to add?\n$")

def ratio(current, goal_pct):
    if goal_pct == 0:
        return 0.0
    return current / (goal_pct / 100.0)

r_voo  = ratio(voo,  goal_voo)
r_vxus = ratio(vxus, goal_vxus)
r_avuv = ratio(avuv, goal_avuv)
r_avdv = ratio(avdv, goal_avdv)

base_ratio = max(r_voo, r_vxus, r_avuv, r_avdv)

def needed_add(current, goal_pct):
    if goal_pct == 0:
        return 0.0
    target_at_base = base_ratio * (goal_pct / 100.0)
    add = target_at_base - current
    return max(add, 0.0)

need_voo  = needed_add(voo,  goal_voo)
need_vxus = needed_add(vxus, goal_vxus)
need_avuv = needed_add(avuv, goal_avuv)
need_avdv = needed_add(avdv, goal_avdv)


total_needed = need_voo + need_vxus + need_avuv + need_avdv

if total_needed == 0:
    wsum = goal_voo + goal_vxus + goal_avuv + goal_avdv
    add_voo  = cash * goal_voo  / wsum
    add_vxus = cash * goal_vxus / wsum
    add_avuv = cash * goal_avuv / wsum
    add_avdv = cash * goal_avdv / wsum

elif cash <= total_needed + 1e-9:
    scale = cash / total_needed
    add_voo  = need_voo  * scale
    add_vxus = need_vxus * scale
    add_avuv = need_avuv * scale
    add_avdv = need_avdv * scale

else:
    whatsleft = cash - total_needed
    wsum = goal_voo + goal_vxus + goal_avuv + goal_avdv
    add_voo  = need_voo  + whatsleft * goal_voo  / wsum
    add_vxus = need_vxus + whatsleft * goal_vxus / wsum
    add_avuv = need_avuv + whatsleft * goal_avuv / wsum
    add_avdv = need_avdv + whatsleft * goal_avdv / wsum

new_voo  = voo  + add_voo
new_vxus = vxus + add_vxus
new_avuv = avuv + add_avuv
new_avdv = avdv + add_avdv
new_total = new_voo + new_vxus + new_avuv + new_avdv

def pct(x): return (x / new_total) * 100.0

print("-------------------------------------------------------")
etrade_total   = add_voo + add_vxus
fidelity_total = add_avuv + add_avdv
print(f"\033[4mEtrade:\033[0m ${etrade_total:.2f} ---------------------------------------")
print(f"add to VOO:  ${add_voo:.2f}               > gets me to: {pct(new_voo):.2f}%")
print(f"add to VXUS: ${add_vxus:.2f}               > gets me to: {pct(new_vxus):.2f}%")
print(f"\033[4mFidelity:\033[0m ${fidelity_total:.2f} -------------------------------------")
print(f"add to AVUV: ${add_avuv:.2f}               > gets me to: {pct(new_avuv):.2f}%")
print(f"add to AVDV: ${add_avdv:.2f}               > gets me to: {pct(new_avdv):.2f}%")






