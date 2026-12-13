"""Rough estimate of the project-grant money a law change could unlock for 14- to 17-year-olds, per state.
Every parameter except population is an assumption; see docs/unlock.json "method"."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
POP = {  # Census Bureau, SCPRC-EST2024-18+POP, July 1, 2024: total, 18 and over
"Alabama":(5157699,4022842),"Alaska":(740133,565186),"Arizona":(7582384,5994209),"Arkansas":(3088354,2386510),"California":(39431263,31012711),"Colorado":(5957493,4744328),"Connecticut":(3675069,2947242),"Delaware":(1051917,838204),"District of Columbia":(702250,572419),"Florida":(23372215,18872523),"Georgia":(11180878,8640127),"Hawaii":(1446146,1152797),"Idaho":(2001619,1533172),"Illinois":(12710158,10012697),"Indiana":(6924275,5338189),"Iowa":(3241488,2510913),"Kansas":(2970606,2278027),"Kentucky":(4588372,3562700),"Louisiana":(4597740,3531346),"Maine":(1405012,1157930),"Maryland":(6263220,4891983),"Massachusetts":(7136171,5780452),"Michigan":(10140459,8031116),"Minnesota":(5793151,4494094),"Mississippi":(2943045,2268423),"Missouri":(6245466,4873374),"Montana":(1137233,904578),"Nebraska":(2005465,1521153),"Nevada":(3267467,2579031),"New Hampshire":(1409032,1159668),"New Jersey":(9500851,7455868),"New Mexico":(2130256,1682353),"New York":(19867248,15884969),"North Carolina":(11046024,8685722),"North Dakota":(796568,611305),"Ohio":(11883304,9308934),"Oklahoma":(4095393,3129179),"Oregon":(4272371,3446156),"Pennsylvania":(13078751,10448930),"Rhode Island":(1112308,907717),"South Carolina":(5478831,4326760),"South Dakota":(924669,703963),"Tennessee":(7227750,5645233),"Texas":(31290831,23625608),"Utah":(3503613,2569984),"Vermont":(648493,535519),"Virginia":(8811195,6927764),"Washington":(7958180,6303143),"West Virginia":(1769979,1421615),"Wisconsin":(5960975,4719976),"Wyoming":(587618,459626)}
SCEN = {  # share doing a fundable project, share funded, average grant, share of the gap due to state law
 "low":(0.005,0.05,500,0.10), "central":(0.01,0.10,1500,0.25), "high":(0.02,0.20,3000,0.50)}
COURT = {"IN","KS","MS","OK","TN","CA"}   # a court can approve an agreement below 16 (CA from 14)
STATUTE = {"GA","LA"}                      # a business statute already binds minors at any age
rows = json.load(open(os.path.join(HERE, "..", "docs", "data.json")))
out = {}
for d in rows:
    tot, adult = POP[d["s"]]
    youth = (tot - adult) * 4 / 18                       # 14- to 17-year-olds, assuming an even spread of ages under 18
    gap = 0.25 if d["a"] in STATUTE else 0.5 if d["a"] in COURT else 1.0
    est = {k: round(youth * p * f * g * a * gap) for k, (p, f, g, a) in SCEN.items()}
    out[d["a"]] = {"youth_14_17": round(youth), "gap": gap, **est}
tot = {k: sum(v[k] for v in out.values()) for k in SCEN}
json.dump({"scenarios": {k: dict(zip(["share_with_project","share_funded","average_grant","share_due_to_law"], v)) for k, v in SCEN.items()},
           "national": tot, "states": out}, open(os.path.join(HERE, "..", "docs", "unlock.json"), "w"), indent=1)
print(tot)
