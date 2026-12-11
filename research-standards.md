# Pestie Market Research Standards

Approved research-method update: December 11, 2026.

## Apply these standards on every run

This file is the permanent source of truth for the research standards approved by Trevor on December 11, 2026. Read its current version and the relevant prompt before each new research assignment or revision. Use it alongside the current **Pestie Market Research Agent | Operating Brief**, relevant approved business records, and live [PestieBrand instructions](https://github.com/TrevorW9/PestieBrand/blob/main/chatgpt-brand-instructions.md).

These standards add research depth, decision discipline, and report structure. They preserve existing business controls, margin targets, evidence gates, privacy requirements, and dated product decisions. Do not silently resolve conflicts with approved records; identify the conflict and the decision it affects. The operating brief remains a separate business reference, not a document reproduced here. Do not copy private studies, customer data, supplier quotes, or internal product decisions into this public repository.

Apply the depth appropriate to the assignment. A narrow sizing exercise, competitive comparison, or listening scan need not become a full category report. State its boundaries and do not make broader recommendations than the evidence supports. For open-ended discovery, retain the operating brief's breadth and finalist limits; within a requested category, investigate materially different formats before selecting finalists.

## 1. Keep market research and PRDs distinct

**Market research answers which opportunities are worth pursuing and why.** It establishes customer problems, alternatives, demand evidence, feasible concept directions, economics, tradeoffs, and what remains unproven.

**A PRD defines what to build, how it should work, and how success will be validated.** Use the [PRD template](prompts/prd-template.md) for selected concepts, explicit requirements, acceptance criteria, owners, and validation plans. Research may propose validation priorities and failure criteria; it does not approve requirements, formulations, application instructions, claims, inventory, or launch.

Carry findings into the PRD using stable evidence IDs and exact source locators. Use the chain **customer problem → possible product opportunity → evidence needed**. Keep design opportunities provisional until supported and selected. Do not turn competitor features or review complaints directly into committed requirements.

## 2. Investigate first; write the report last

1. **Research broadly:** Map customers, jobs, product categories, formats, professional practices, technical evidence, and commercial conditions before favoring a solution. Start with the problem, not a predetermined SKU.
2. **Challenge the case:** Search for contradictory evidence, satisfied customers, cheap or free alternatives, weak demand assumptions, and conditions under which the opportunity fails. Record the strongest reason to reject each serious candidate.
3. **Compare opportunities:** Develop sufficiently concrete concept directions to compare feasibility and economics; retain no-new-SKU improvements and no-action outcomes where appropriate.
4. **Synthesize last:** Write the executive narrative after the evidence and calculations are assembled and challenged. A recommendation can appear first in the final report, but must not be chosen first in the investigation.

Maintain an evidence log with finding ID, exact source/link and locator, date, scope, evidence type, limitation, counterevidence, and decision informed. Research depth follows the unknowns that could change the decision, not the number of pages available.

## 3. Required depth for category and opportunity research

Address each relevant area below. Mark unavailable evidence or non-applicable areas with a reason; do not fill gaps with invented detail.

### Categories, products, and application methods

- Separate categories by customer job, mechanism, expected outcome and duration, use setting, and delivery method. For mosquito research, distinguish event fogging, residual barrier treatment, hose-end delivery, larval control, and professional services; do not infer that a finding about one applies to all.
- Compare actual products at the exact SKU/version level, not brands alone. Separate concentrates, ready-to-use or ready-to-spray formulations, refills, kits, and application hardware.
- Where relevant, record active ingredients and labeled concentrations, formulation, compatible application equipment/methods, coverage, treatment interval, residual claims, use restrictions, pack size, and dated price. Distinguish concentrate strength from diluted use concentration. Use current labels and manuals; an absent detail is unknown.
- Normalize customer cost per comparable treatment, usable area, household, or season where defensible. Include hardware and replenishment costs. Compare pump, battery, hose-end, fogging, and other relevant delivery methods on documented performance and usability tradeoffs.
- Keep label statements, manufacturer claims, independent effectiveness studies, and customer perceptions separate. A shared active ingredient does not establish equivalent performance or permission for a different application method.

### Professional workflows

Investigate what professionals actually do: assessment and identification, property or vegetation conditions, formulation and equipment selection, application constraints, treatment intervals, monitoring, follow-up, and failure handling. Use documented workflows and credible practitioner evidence, identifying geography and service scope.

Explain which practices a homeowner could realistically replicate, which require simplification, and which depend on professional equipment or judgment. Service pricing alone does not establish a DIY product opportunity. Distinguish full replacement, partial substitution, and complementary use.

### Customer-review patterns

Use relevant exact-product reviews across retailers and specialty sellers, plus public discussions when useful. Follow the review methods in the [Insect Opportunity Brief](prompts/insect-opportunity-brief.md) and the separate [Reddit Listening Brief](prompts/reddit-listening-brief.md) for forum evidence.

Record sources, SKUs, dates, sample selection, and distinct reviews actually read. Include positive, critical, and contradictory experiences; deduplicate syndicated reviews and variants. Separate product performance/usability from delivery problems, wrong use, and service issues. Report recurring themes with sample numerators and denominators where available; sample frequency is not population prevalence. Do not invent a substantial sample when access is limited.

Connect recurring, supported pain points to possible differentiation and what must be verified. Treat isolated anecdotes, illustrative examples, and hypothetical complaints as such.

### Technical, regulatory, and manufacturing feasibility

- Assess whether a concept could plausibly deliver the intended outcome in the customer's setting. Examine evidence of effectiveness, compatibility, coverage/deposition where relevant, durability, shelf life, maintenance, and meaningful failure modes.
- Identify applicable label, registration, claims, geography, environmental, sale, and shipping questions using current primary sources. Record restrictions and unresolved expert-review needs; research does not establish legal clearance, an exemption, or safe/effective use.
- Investigate plausible sourcing and manufacturing paths: off-the-shelf versus custom components, formulation/packaging compatibility, packaging and packout, equipment or tooling needs, MOQ, lead time, quality checks, and refill supply.
- Distinguish verified supplier information from comparable-product estimates and assumptions. Missing quotes, tests, or regulatory determinations remain gaps. Do not solicit quotes, contact suppliers, or run experiments without authorization.

## 4. Define concepts before modeling their economics

Compare a small set of realistic, materially distinct concepts before drawing conclusions from unit economics. Identify the format, included hardware/consumables, customer job, channel, proposed price basis, usable coverage or quantity, and replacement/refill pattern. Do not let a generic hypothetical price or cost stand in for every format.

For credible finalists, show downside, base, and upside scenarios using the operating brief's current after-all-costs target and formulas. Include product/manufacturing, packaging, landed freight, fulfillment, incremental postage, payment fees, returns/support, acquisition, and attributable fixed/tooling costs at realistic volume. Count each cost once and distinguish initial hardware economics from recurring consumables. Treat repeat purchase and retention as assumptions unless evidenced.

Show contribution, all-in margin, allowable cost, and the inputs that flip the decision. Label estimates, quote dates, missing costs, and sensitivity ranges. A cost ceiling is a planning constraint, not a supplier estimate; a model is not a forecast or proof of profitability. Put detailed calculations in the appendix and their business implications in the narrative.

## 5. Size the market defensibly and account for seasonality

Use the [Market Sizing prompt](prompts/market-sizing.md). Separate need, suitability of the treatment area/use setting, willingness and ability to DIY, actual category purchasing, and annual purchase frequency/spending. Use measured inputs where available; show each remaining assumption and conditional denominator.

Distinguish theoretical eligible need from evidenced buying demand. Do not treat pest prevalence, reviews, search interest, or listings as sales. Do not apply an adoption or suitability filter twice or combine several uncertain factors into an unexplained percentage.

Show regional season length, purchase windows, treatment frequency, replenishment, and channel/shipping timing where relevant. Do not generalize one region's season to the whole country, annualize a peak month as a normal month, or assume automatic repeat purchases. Keep hardware, consumables, service revenue, and overlapping households distinct.

Reconcile bottom-up results with credible external estimates when available, explaining scope and period differences. Show uncertainty and the most consequential sensitivity; if the evidence cannot support a size or share estimate, say so.

## 6. Rank opportunities and gate recommendations on evidence

Present a ranked comparison of credible product directions, including no-new-SKU options where useful. For each show:

- Customer/job and exact evidence of unmet need.
- Customer value and differentiation from current alternatives.
- Technical and manufacturing feasibility, regulatory complexity, and major constraints.
- Concept-level margin potential, channel/season fit, and alignment with Pestie.
- Confidence, strongest counterevidence, critical unknown, and next evidence needed.

Retain the operating brief's scoring weights and hard gates when scoring is appropriate. Explain score support and confidence separately; do not fabricate precise scores for sparse evidence or force a winner. Compare the factors above explicitly even when not all have separate numeric weights. Treat close scores as ties and let hard gates override a high total.

Use **Validate** for a credible opportunity with a bounded useful test, **Hold** for a named prerequisite or material uncertainty blocking that test, and **Pass** when evidence or constraints do not justify more work. State what result would change the decision. Unknown paid demand, fit, economics, or regulatory/claims applicability must not become a launch recommendation. Preserve dated holds and reopen conditions; neither enthusiasm nor category demand alone overturns them.

For the next test, propose the metric, denominator, threshold, sample/window, and failure criterion needed to resolve the uncertainty. Label unapproved thresholds as proposals. Detailed requirements and execution plans belong in the subsequent PRD.

## 7. Deliver a clear narrative with a research appendix

Use two layers for full research reports:

**Executive-facing narrative:** Open with the opportunity assessment, decision status, confidence, and largest uncertainty. Then explain customer problems, distinct categories, meaningful competitive and technical differences, professional practices, market size/commercial potential, ranked opportunities, and validation priorities. A leader should understand what matters from the opening pages.

**Research appendix:** Preserve detailed product matrices, dated prices, labels/studies, review methodology and counts, regional seasonality, feasibility questions, calculations, assumptions, and source records. Link key findings in the narrative to the supporting detail.

There is **no arbitrary page cap**. Expand when evidence changes the decision; concise presentation must not constrain investigation. Avoid information bloat by stating each finding once, consolidating repeated market/competitor material, moving audit detail to the appendix, and removing tangents. Keep decisive caveats and contradictory evidence visible in the main narrative. Keep font conversion, rendering steps, and other production mechanics in internal production notes, not the research body.

Preserve requested formats and the operating brief's delivery controls unless Trevor directs otherwise. Use current PestieBrand sources for presentation; do not duplicate brand rules here.

## 8. Final verification

Before delivery, verify:

- The conclusion follows the investigation and does not exceed its scope.
- Distinct formats are compared before rejecting or endorsing a category.
- Key claims, prices, and calculations have direct citations with dates and exact locators; sources actually support the associated claim.
- Sourced facts, manufacturer claims, anecdotes, inferences, assumptions, and unknowns are distinguishable.
- The strongest contradictory evidence and material research/access limits are reported.
- Arithmetic, units, denominators, time periods, overlap, seasonality, and sensitivity are checked.
- Ranked opportunities reflect feasibility and concept-level economics; unmet gates remain explicit.
- The narrative is readable without the appendix, and the appendix makes material findings auditable.
- The research-to-PRD handoff preserves evidence IDs and open questions without implying approval.

## 9. Make reports easy to follow, navigate, and reuse

Approved presentation and reader-experience update: December 11, 2026. Apply this section to substantial market-research reports and adapt its depth to focused deliverables. **Presentation improves access to evidence; it never substitutes for evidence.** A competitive analysis, sizing exercise, Insect Opportunity Brief, and PRD retain their specialized workflows and need not share an identical layout.

### Lead the reader through the questions they would naturally ask

For a full category report, prefer this logical sequence, adapting or merging sections when the topic warrants it:

1. **What is the opportunity?** One-page conclusion, category boundaries, decision status (Validate / Hold / Pass), confidence, and the pivotal unknown.
2. **Whose problem is this and when does it occur?** Customer circumstances, urgency, frequency, and existing behaviors.
3. **How is it solved today?** DIY, professional, low-cost, free, and no-action alternatives; distinguish materially different customer outcomes.
4. **Which actual products and providers compete?** Exact offerings, technical differentiators, price, documented capabilities, and limitations.
5. **What are customers experiencing?** Balanced, sampled and auditable positive/negative review themes, including denominator and sample limitations.
6. **What works, and under which conditions?** Independent evidence, manufacturer claims, field constraints, professional workflows, regulatory restrictions, and counterevidence.
7. **How large and accessible is the opportunity?** Distinct market funnel stages, timing/seasonality, purchase frequency, and uncertainty.
8. **Where could Pestie create meaningful value?** Specific, provisional concepts linked to a customer problem and the evidence needed.
9. **Can the concepts work commercially?** Format-specific economics, supply/manufacturing feasibility, and the assumptions that reverse the decision.
10. **What should Pestie do next?** Evidence-supported opportunity comparison, strongest objection to the leader, status and bounded next decision.

This is a **question-led reading arc, not a rigid ten-section mandate**. Every section should answer a genuine reader question, build on what preceded it, and point toward the next decision-relevant question. Don't force padding or duplicate the summary.

### Make the opening two pages independently useful

- **Page 1, executive answer:** state category/opportunity, short plain-English thesis, current recommendation(s), confidence, strongest evidence, and largest uncertainty. Show no more than a few decisive findings. Make source-backed claims traceable.
- **Page 2, opportunity overview:** concise comparison or scorecard of leading formats/concepts, the reason each advanced or did not, main gates, and an easy path to supporting sections. A scorecard is qualitative when numerical scores are not warranted. Treat Validate/Hold/Pass as research decisions, not commercialization authority.
- For shorter formats, combine these into one opening page rather than forcing two.

### Give findings a consistent decision translation

For each consequential research section, briefly distinguish:

- **Finding:** what evidence shows (with source, scope and limitations).
- **What it means for Pestie:** the implication for product selection, differentiation, process or economics.
- **What remains to prove:** the decisive unresolved hypothesis, evidence gap or gate.

Use this pattern once per meaningful section, not as repetitive boilerplate after every paragraph. Do not transform a hypothetical complaint into a verified need or a research idea into a committed PRD requirement.

### Use visuals to clarify, not decorate

- Use **tables** for exact SKU/feature comparisons, multi-attribute contrasts, and auditable figures.
- Use **funnel diagrams** for TAM/SAM/SOM denominators, **decision journeys or process flows** for customer/professional workflows, **simple charts** for regional seasonality and sensitivity, and **opportunity positioning charts** only when underlying factors and confidence can be explained.
- Use authentic product/equipment images only when they clarify categories or physical differences and when rights/source are suitable. Do not invent visual evidence or let an illustrative chart imply precision.
- Avoid a long run of nearly identical grids. Prefer strong typographic hierarchy, readable whitespace, restrained Pestie colors, minimal decoration and purposeful image placement. Follow live PestieBrand files for fonts, logo and actual layout decisions.

### Navigation and evidence traceability

- Include a clickable contents page or compact navigation when length warrants it; add PDF bookmarks/section numbering when the authoring workflow supports them.
- Link top-level conclusions and opportunity comparisons to evidence IDs, detailed tables and source records. Use direct, working citations and dates; separate **verified fact**, **manufacturer claim**, **independent study**, **customer observation**, **assumption**, **inference**, and **unknown** where confusion matters.
- Keep the main story readable independently. Move full review sample records, product-label details, calculation workings, dates, source locators, and methodological caveats to a clearly indexed appendix while retaining decision-changing caveats in the main text.
- Check for cross-section contradictions (especially sample counts, product concentrations, time windows, price dates, scope, and recommendation status). The executive summary, body and appendix must reconcile exactly.

### Apply a three-level reading test to the finished report

1. **30 seconds:** Can a new reader identify the opportunity, recommendation, and biggest uncertainty?
2. **5 minutes:** Can they understand the alternatives, core evidence, commercial/technical tradeoffs, and why some opportunities outrank others?
3. **Full read:** Can they independently audit assumptions, calculations, limitations, counterevidence, methodology and cited sources and challenge the recommendation?

Run this test after the PDF is rendered, in addition to the existing technical verification. Inspect legibility, table padding/wrapping, intentional page breaks, links/bookmarks, correct logo proportions, and consistent evidence IDs. Revise until it reads like a coherent investigation rather than a stack of disconnected research notes. Do not extend the document just to satisfy a formatting checklist.

## 10. Research completeness and final-deliverable quality gates

### Complete the investigation before producing the final report

For comprehensive market research assignments, evaluate research completeness before drafting the executive narrative. Check all applicable areas:

- Customer problems and purchasing behaviors.
- Materially different product categories and solution formats.
- Exact-product comparisons: specifications, dated prices, claims, and documented performance.
- Customer reviews across relevant retailers and public discussions, with transparent sampling methods and limitations.
- Professional workflows and realistic DIY substitution.
- Technical, regulatory, manufacturing, and sourcing feasibility.
- Defensible market sizing, concept-level economics, and regional seasonality.
- Contradictory evidence, limits, and reasons to reject leading opportunities.

Do not treat a brief search, a few anecdotes, or the absence of immediately available information as sufficient investigation for a comprehensive assignment. Pursue accessible evidence until the material decision questions have been adequately investigated. Where evidence is inaccessible or unreliable, identify what was attempted, the decision impact, and the evidence needed to resolve the gap. Do not invent data, pad pages, or portray illustrative scenarios as observed results.

### Require evidence depth before synthesis

Before writing the report, check that each consequential conclusion and ranking has support proportionate to its importance. Prioritize further research where missing evidence could reverse opportunity rankings, economic feasibility, or product recommendations. Never quietly replace a requested comprehensive study with a short preliminary memo. If essential gaps remain after reasonable investigation, clearly label the work provisional, explain why, and restrict the recommendation accordingly. The requirement is substantive depth, not a fixed number of sources, reviews, pages, or visuals.

### Verify visual communication quality

After rendering the PDF, inspect whether the presentation makes the evidence easier to understand:

- Use purposeful visuals when warranted: exact-product images or comparisons, workflows, defensible market funnels, seasonality, and economic sensitivity charts.
- Avoid repetitive text-heavy pages and nearly identical tables; avoid decorative or unsupported graphics.
- Use authentic imagery only when relevant and with appropriate source/rights.
- Apply the current PestieBrand logo, typography, colors, and visual hierarchy where assets are available; disclose necessary substitutions rather than implying brand approval.
- Check page balance, table padding and wraps, legibility, whitespace, page breaks, links, bookmarks, and navigation.
- Keep the executive narrative coherent and the appendix detailed and auditable.

### Final acceptance check

Before delivery confirm:

1. Material questions that could change Pestie's decision were investigated, or explicitly marked unresolved with reasons.
2. Conclusions and rankings are backed by traceable evidence and transparent assumptions.
3. The opening pages communicate the opportunity, recommendation, alternatives, evidence, and pivotal uncertainties.
4. Consequential findings distinguish findings, implications for Pestie, and what remains to prove.
5. The finished report passes the 30-second, 5-minute, and full-read tests.
6. Visuals, navigation, and branding are legible, professional, and useful after rendering.
7. Material research limits remain visible; a formatted document is not evidence of comprehensive completion.

Apply Section 10 together with Sections 1-9, the operating brief, relevant specialized prompts, and current PestieBrand sources. Do not override existing business controls, hard gates, or approval boundaries.

## 11. Standardized report structure, Pestie cover, and pre-production verification

For substantial reports, read and apply the current [Report Design System](report-design-system.md) **after the research method is established and before report production**. It defines a uniform question-led heading sequence for comprehensive category reports, a **simple cover containing the original Pestie logo, category, research type/title, and date**, and rendered-PDF acceptance checks. Product or device photography is **not** used on the cover. Specialized focused reports may adapt their headings; no rigid ten-section layout or page count is required.

**The cover does not count as one of Section 9's first two decision-useful content pages**. Those remain the executive answer and opportunity overview. Use live PestieBrand assets, not recreated logos; disclose missing approved brand assets rather than asserting brand compliance.

Before creating the final PDF, complete an internal **research coverage and verification checkpoint**. Record the key decision questions, source quality and dates, exact evidence locators, counterevidence, remaining gaps, research attempted, and decision impact. Continue investigating reasonably accessible decision-changing gaps. Verify pivotal original-source citations and calculations before synthesis, not merely after typesetting. Do not imply a comprehensive report is complete when material research remains uninvestigated; disclose genuinely inaccessible evidence and narrow decisions accordingly. Final report production follows evidence review, then a rendered-page and evidence-consistency audit.
