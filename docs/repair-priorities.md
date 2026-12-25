# Repair priorities, rough costs and whether it is worth it

Written 25 Dec 2026. **The costs below are web estimates, not quotes.** They come from UK cost-guide pages of mixed quality, and none of those authors have seen your car. A welder who looks at it will give the real number. Use these only to judge what is plausible.

## Priority order

| # | Area | Why | Do now | Possible welder cost |
|---|---|---|---|---|
| 1 | Front driver's sill end and arch | Perforated, daylight showing, delaminating seam, load-bearing metal | Clear the mud and moss, keep water out, do not load the point | Sill repair one side £180-600, inner wing or arch £200-800 |
| 2 | Rear driver's box section, rail and arch | Split seams and cracks beside a large bolt, likely in the MOT 30cm area | Probe, measure to the bolt, keep it clean | Rear chassis leg or rail £300-900. If the bolt is a subframe mount, subframe repair £400-1,200 |
| 3 | Rear passenger rail end and slit | Split seam at the rail end, rusty patch. Earlier-stage version of 2 | Probe, then treat and wax | Same range as 2 if it fails the probe |
| 4 | Front passenger sill seam and sill end | Cracked seam, no hole seen | Clean, probe, wax, replace bungs | Sill repair one side £180-600 if it fails the probe |
| 5 | Rear passenger subframe and mounts | Surface rust | Wire brush, treat, wax, monitor | None unless it fails the probe |
| 6 | Exhaust flexi and silencer | MOT advisory two years running, cracked silencer seam | Locate the leak, buy parts after | Parts and fitting only; see `docs/exhaust-parts.md` |

Sources for the ranges: [sill welding costs (getcostidea)](https://getcostidea.com/how-much-does-sill-welding-cost/) and [MOT body corrosion costs (motcost)](https://motcost.pages.dev/mot-body-corrosion-failure-cost). Both are cost-guide sites, not trade price lists.

## What it could add up to

- **Driver's side only (areas 1 and 2):** roughly **£700 to £3,500**. The gap is wide because nobody has looked at the metal yet and the bolt in area 2 might be a subframe mount.
- **Plus the passenger side, if it fails probing:** another **£500 to £1,500**.
- **Doing the treatments yourself (wax, converter, primer, bungs):** probably **£100 to £250** in materials, spread over the year.
- A forum owner's estimate for sorting subframe rust with a wire brush, converter and wax oil was **£300-£400** and "2-3 years" of protection. That is one person's opinion and not a verified figure.

## Asking for a partial repair

If the full quote is more than you want to spend, ask whether the welder can fix **only the worst structural spots**, such as the front sill end and the rear box section corner, and leave the sound metal alone. A partial repair on a load-bearing area still has to be continuously seam welded to pass an MOT. Do not agree to glue, rivets or filler on structural areas.

## Is it worth it?

- **Value check:** I found one asking price: a 2006 A3 2.0 TFSI S line Sportback DSG with **118,000 miles at £2,450** on the [AA site](https://www.theaa.com/used-cars/cardetailsforprint/190175967). Your car has about 194k miles and rust, so it will be worth considerably less. That is a single asking price and not a valuation. Check recent listings and sold prices on AutoTrader or Parkers for similar mileage before deciding.
- **Rule of thumb:** one cost guide says that if repairs cost more than roughly half to 60% of the car's value once repaired, scrapping or replacing usually wins. That's a heuristic from the same site as the cost ranges, so treat it loosely.
- **Your position:** the engine has about 104k miles, the car passed its MOT in November 2026 and runs until 24 Nov 2027, and you want 3-5 years. If the driver's side comes in under about £1,200 for both areas, repairing looks reasonable. Above about £2,500 you should seriously compare it with replacing the car.
- **Repeat problem:** a cost guide warns that once the sills go, the subframe often follows within 18-24 months. Rust on one area is a sign to check the rest.

## Decision (task T025 in feature 005)

1. Probe everything (tasks T004-T011).
2. Ask a welder to look at the car and quote. No written request is needed. Ask them to say what is continuously seam welded to MOT standard.
3. Compare the total with the car's value.
4. Choose full repair, partial repair or another plan.
