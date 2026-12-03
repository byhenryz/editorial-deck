# Narrative Patterns & Editorial Thinking

Great slides come from clear thinking first and styling second. Never force a single rigid outline onto every topic — pick the narrative arc that matches how the audience actually makes decisions.

---

## 1. The Outline-First Gate (Always Run Before Coding)

Before writing a single line of slide code, align with the user on 5 questions:
1. **Who is in the room?** (Professors/judges, investors/clients, engineering peers, or leadership?)
2. **What is the ONE takeaway you want them to repeat after leaving?**
3. **Time & page budget**: Default to **12–16 main slides** (~8–12 min talk, ~30–45 sec/slide). Anything dense (derivations, full 15-row audit tables, log sensitivity curves, methodology proofs) goes into a **separate Appendix Deck** (`appendix.pptx` / `.pdf`).
4. **How many speakers?** If 2 speakers share the stage, place a clean **Section Divider slide** right at the midpoint handoff.
5. **What is our sharpest piece of evidence — AND our biggest honest limitation?**

---

## 2. Four Topic-Agnostic Narrative Archetypes

### Archetype A — Research & Roadshow (Finance / Quant / Investment / Thesis Defense)
Best when you need to prove rigor, explain a mechanism intuitively, and show real-world feasibility.
1. **Hook Cover**: Open with a relatable question or stark contrast + 4 headline metrics.
2. **Team / Scope** (15s fast pass): Who owns which link in the chain (Data → Method → Validation → Delivery).
3. **Section 01 — Method & Discovery** *(Oat divider)*
4. **Pain Point & Counter-Example**: Show what fails first (e.g., baseline drawdown + a real failed experiment) → derive 3 concrete design goals.
5. **Core Mechanism**: Explain the method in plain language (inputs + key rule/knob + immediate observable result).
6. **Evidence & Debugging Climax**: Main performance chart + **highlight your sharpest investigation / root-cause discovery** (e.g., a controlled ablation or data bug that changed everything) + why you chose this final design over a slightly higher-scoring alternative.
7. **Risk & Guardrails**: Visually distinguish *what actually happened historically* from *proposed guardrails not yet in the backtest*.
8. **Section 02 — Real-World Delivery / Product** *(Oat divider — ideal 2nd speaker handoff)*
9. **Generalization / Cross-Domain Proof**: Same rule tested on a second pool/dataset/market.
10. **Concentration / Structural Risk**: Actively reveal hidden concentration or failure modes.
11. **Mechanism Positioning**: Compare against 3 real-world alternatives purely on *how they work* (never boastful rankings).
12. **Capacity / Scale / Cost Stress Test**: Answer one concrete operational question with giant scenario numbers.
13. **Net Economics (After Costs/Fees)**: Show gross-to-net bridge clearly (`Gross → Net`) + options table.
14. **Live Proof & 3 Honest Boundaries**: Real-world trace/screenshot + enlarged external callout + 3 candid limitations & next steps.
15. **Memorable Close**: One repeatable research takeaway sentence above the thank-you block.

### Archetype B — Strategy & Product Pitch (Consulting / Startup / Competitive Review)
Best for executive decisions, market positioning, or investment memos (Pyramid Principle).
1. **Thesis Cover**: Bold conclusion headline + 3–4 sizing/traction numbers.
2. **Executive Summary**: The 3 reasons this matters now.
3. **Market Tension / User Pain**: Quantified contrast (current cost/friction vs desired state).
4. **Section 01 — Solution & Edge** *(Oat divider)*
5. **How It Works**: Clean 3-step or 4-pillar horizontal mechanism.
6. **Why We Win (Mechanism Comparison)**: Full-width 3-line table comparing 3 real competitors across concrete operational dimensions.
7. **Proof / Case Study**: Single focused chart + highlighted customer/experiment outcome.
8. **Section 02 — Economics & Execution** *(Oat divider)*
9. **Unit Economics / Scale Bounds**: Clear bridge from top-line to net margin + bottlenecks.
10. **Roadmap & Milestones**: Horizontal magazine list (Q1–Q4 or Phase 1–3).
11. **Risks & Mitigations**: Honest tradeoffs (what we consciously give up to win our niche).
12. **Ask & Closing Takeaway**.

### Archetype C — Academic / Technical Architecture Talk
Best for paper talks, engineering RFCs, or system design reviews.
1. **Title & Core Contribution**: Problem statement + 3 headline quantitative gains.
2. **Motivation & Failure Mode of Prior Work**: Concrete counter-example showing why existing approaches break.
3. **Section 01 — Architecture / Algorithm** *(Oat divider)*
4. **System / Method Overview**: Clean diagram + 3–4 design invariants.
5. **Key Technical Insight / Debugging Discovery**: Controlled experiment isolating *why* it works.
6. **Section 02 — Evaluation & Boundaries** *(Oat divider)*
7. **Main Benchmarks**: Primary chart (highlight our method + strongest baseline; mute minor ablations).
8. **Ablation & Stress Tests**: Latency/memory/scale trade-offs.
9. **Limitations & Open Questions**: Explicit threats to validity and next steps.
10. **Summary Takeaway & Links**.

### Archetype D — Work Review & Retrospective
Best for quarterly reviews, project postmortems, or team showcases.
1. **Headline Snapshot**: Period + 4 top-line KPIs.
2. **What Changed**: Before vs After contrast + 3 core initiatives.
3. **Deep Dive 1 (Biggest Win)**: Metric curve + key driver.
4. **Deep Dive 2 (Biggest Pitfall & Root Cause)**: What broke, how we caught it, quantified recovery.
5. **Reusable Playbook**: 3 durable practices/assets left behind.
6. **Next Cycle Priorities & Boundaries**.

---

## 3. Editorial Copywriting Rules (De-AI-ifying Slide Text)

1. **Action Headlines Over Topic Labels**:
   - Bad: `回测业绩展示` / `Results`
   - Good: `同一组规则放进两个股票池：收益接近，承载容量分化` / `Same Rule, Two Markets: Similar Return, 3× Capacity Gap`
2. **One Slide, One Main Argument**: If a slide tries to show a bar chart, a log sensitivity curve, AND a 5-row table, split the secondary chart into the Appendix Deck.
3. **Kill AI Clichés**:
   - Avoid *"不是 X，而是 Y"* ("not X, but Y") parallel contrasts;
   - Avoid empty triads (*"更高效、更智能、更安全"*);
   - Avoid inflated claims (*"零调参"* → *"四项各占 25%，跨池沿用同一组权重"*; *"守住本金"* → *"最大回撤较指数浅 8.92 个百分点"*);
   - Avoid generic slogans on the closing slide — end with a **concrete, repeatable empirical sentence**.
4. **Active Honesty Builds Authority**: Never hide caveats in tiny footnotes. Dedicate clear space to sample boundaries, cost drags, concentration risks, and what was *not* tested yet.
5. **Separate Main Deck from Q&A Prep**: Keep speaker scripts, rapid-fire Q&A cheat sheets, and deep technical proofs outside the main slides so the projection stays spacious and readable from the back row.
