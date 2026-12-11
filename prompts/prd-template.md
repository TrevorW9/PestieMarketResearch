# Pestie Product Requirements Document

Before drafting or revising, read the current [Research Standards](../research-standards.md), especially the research-to-PRD boundary and evidence handoff. Market research identifies which opportunities and why; this PRD defines what to build, how it should work, and how success will be validated. Preserve the approval and source requirements below.

Use this template for physical Pestie products, kits, hardware, consumables, and refills. Create a new PRD or a clearly identified revision; do not overwrite an approved PRD without direction.

## 1. Intake and source check

| Input | Link or value |
| --- | --- |
| Product, exact concept or variant, and current sample/build revision | {{product_and_revision}} |
| Product owner, reviewers, stage, version, and date | {{project_metadata}} |
| Decision this PRD should support | {{decision_needed}} |
| Market research for this product and format | {{market_research_url}} |
| Competitive analysis for this product and format | {{competitive_analysis_url}} |
| Existing PRD, project card, and approved decisions or scope | {{project_and_decision_links}} |
| Existing prototype/spec, test results, quotes/P&L, packaging, or regulatory records, as applicable | {{supporting_links}} |

Read the linked reports and relevant approved records before drafting. Record each source's title, date/version, link, and scope. Match the product format, geography, customer, and revision; do not substitute a related product or older build without identifying the gap. Where the user supplied a canonical product resources page rather than both links, use the explicitly identified reports there. Ask if several reports could be the intended source.

Use market research to support the customer problem and demand; use competitive research to explain alternatives and differentiation. Neither approves requirements, product claims, or launch. Use approved decisions and current controlled specs for commitments; flag conflicts rather than resolving them silently. If a required report is missing or inaccessible, list what is missing, draft only supported sections if useful, and label the PRD Draft. Never invent measurements, dates, costs, approvals, ownership, or test outcomes.


### What the PRD needs from each report

| Source | Pull these details | Use them to write |
| --- | --- | --- |
| Market research | Target buyer and use setting; purchase trigger and urgency; current workaround; strongest evidence of the problem and of willingness to pay; source date, population/denominator, and limitations; pricing or demand range if supported | Problem statement, target customer, prioritized jobs, success measures, channel and timing assumptions |
| Competitive analysis | Exact comparable products or substitutes; verified features and exclusions; total price or price on the same pack/use basis; availability; packaging, setup and upkeep; supported strengths, weaknesses and gaps | Baseline features customers expect, potential differentiators, positioning boundaries, and tradeoffs to validate |
| Both reports together | Findings that agree, conflict, or cover a different product format, customer, geography, or date | Scope recommendations, gaps to investigate, and decisions to take to the team |

If a report does not answer one of these questions, mark that field **Not established** rather than filling it from a competitor claim or a model. Market sizing can inform the opportunity but does not answer whether a feature is needed. A competitor gap is a hypothesis until there is evidence customers value it.

### Trace findings to PRD decisions

Use source IDs such as **MR-01** and **CA-01**. Each ID must link to the exact report and point to the relevant section, page, or table. Include a short evidence map in the PRD:

| Evidence ID | Finding and exact locator | What it supports | Requirement ID or open question | Decision status |
| --- | --- | --- | --- | --- |
| MR-01 / CA-01 | {{finding_and_link_to_section}} | {{problem_goal_requirement_or_positioning}} | {{requirement_id_or_open_question}} | Evidence / Inference / Needs validation |

In the requirements table, cite the evidence IDs and any separate approval record. State whether the finding supports a requirement directly, only suggests it, or is contradicted by another source. Keep unsupported requirements Proposed or TBD, with the specific evidence or decision needed to advance them. If a required source is missing or mismatched, state what is usable, request the exact missing item, and do not mark the PRD ready for review on the strength of unsupported requirements.

## 2. Problem alignment

- **Customer and use case:** Who needs this, what triggers the need, where it occurs, what they do today, and where that falls short.
- **Evidence:** Link the most relevant demand findings and competitor comparisons. Separate observed behavior, inferred opportunities, and unknowns.
- **Product thesis:** Why Pestie can serve this need, what it would do better, and when the customer still needs another solution.
- **Goals and non-goals:** Prioritized customer and business outcomes. For each success metric, state the baseline, target, measurement method, and time window when known; label proposed targets. Make the limits of v1 explicit.
- **Route to market:** Smart Pest Plan inclusion, optional add-on, standalone, or refill, as applicable. Record the rationale, what would change it, and any timing or box-fit assumption.

## 3. Solution alignment and requirements

Describe the chosen concept, what ships in the box, and the customer journey from receiving and setting up the product to use, replenishment, support, and disposal. Include common failure cases and what the customer should do next. Separate v1 from deferred ideas.

| ID | Requirement and rationale | Priority | Source or approved decision | Measurable acceptance criteria | Verification method / owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| R-01 | {{requirement_and_customer_need}} | Must / Should / Later | {{source_link}} | {{observable_pass_condition}} | {{method_and_owner}} | Proposed / Approved / TBD |

Write one requirement per row. Use measurable thresholds only when supported; otherwise flag the threshold as TBD or Proposed and identify the decision owner if known. A competitor feature is not a requirement by itself. List major constraints even if they are not yet resolved:

- **Physical product:** Form factor, dimensions/weight, fit, components, compatibility, durability, consumables, and storage or shelf-life needs as relevant. Link detailed specifications instead of duplicating them.
- **Customer use and support:** Setup, instructions, foreseeable misuse, returns, and escalation. Link approved directions; do not create or imply approved use instructions.
- **Packaging and fulfillment:** Pack contents, primary/secondary packaging, carton fit, packed size and weight, transit condition, inventory, and availability of refills or replacements. Compare standalone shipping with the scheduled box if relevant.
- **Commercial and supply:** Price, expected volume, supplier/MOQ, lead time, tooling, landed cost, storage, postage, support, and returns. Use the current P&L, label assumptions, and show the path to Pestie's 60–75% margin after all attributable costs. If costs are incomplete, do not call the margin verified.
- **Quality, safety, and regulatory:** Identify quality criteria, evidence needed, approved label or claims coverage, geography or channel restrictions, and who must review them. Do not infer exemptions, registrations, efficacy or safety claims, or release clearance. Link approved records; leave unresolved items for the responsible team.

## 4. Validation and launch plan

| Gate | Required evidence / exit criteria | Owner | Target date | Status and evidence link |
| --- | --- | --- | --- | --- |
| Prototype and customer validation | {{revision_and_results}} | TBD | TBD | Open |
| Quality, safety, and applicable regulatory or claims review | {{approvals_or_evidence}} | TBD | TBD | Open |
| Packaging, supplier, and fulfillment readiness | {{packout_and_supply_evidence}} | TBD | TBD | Open |
| Unit economics and go-to-market review | {{approved_pnl_and_channel_plan}} | TBD | TBD | Open |

Adapt or mark gates N/A with a reason. For validation, tie the proposed test to requirement IDs; state sample/build revision, metric, pass/fail condition, and decision if it fails. A proposed test, a passed test, and approval are separate statuses. Capture blockers, dependencies, and contingencies. Leave launch dates and signoffs unconfirmed unless the source establishes them.

## 5. Decisions, open questions, and handoff

- **Readiness:** Label the draft **Discovery**, **Ready for review**, or **Approved** only when supported. At the top of the delivered PRD, state the decision needed, the biggest blocker, and the next action.
- **Open questions:** For each material gap, state what is missing, the decision it blocks, the next action, the owner or role if known, and a due date only if supported.
- **Decision log and changelog:** Record dated changes or decisions, who confirmed them, and the source. Do not turn research suggestions into signoffs or edit ClickUp or source files unless requested.
- **Final checks:** Every must-have links to evidence or a decision and has an acceptance criterion or clearly flagged gap. Sources match the current product and revision; claims, dates, numbers, and units match the evidence. Remove unused examples and placeholders from the delivered PRD, preserving meaningful TBDs.

## Branding for generated files

For a finished document, deck, or PDF, use the pestie-brand skill if available and read the live [PestieBrand master instructions](https://github.com/TrevorW9/PestieBrand/blob/main/chatgpt-brand-instructions.md), [visual hierarchy](https://github.com/TrevorW9/PestieBrand/blob/main/color-usage-and-visual-hierarchy.md), [palette](https://github.com/TrevorW9/PestieBrand/blob/main/brand-guidelines/colors.json), [typography](https://github.com/TrevorW9/PestieBrand/blob/main/assets:fonts:/typography.md), [voice](https://github.com/TrevorW9/PestieBrand/blob/main/Pestie-Voice-and-Tone.md), and [messaging](https://github.com/TrevorW9/PestieBrand/blob/main/Pestie-Messaging-Pillars.md) as relevant. Inspect the rendered file and preserve requirement IDs, numbers, decisions, and source links. Disclose any missing references or substitutions and do not label an unverified file brand-verified.
