# Market Sizing: TAM, SAM, and SOM

## When to use

Use this workflow whenever Trevor asks to calculate, estimate, or size the market for a physical Pestie product. Use it alongside the current Pestie Market Research Agent Operating Brief.

## Inputs

- **Physical product and format:** {{product}} (for example, single-use trap, reusable device, refill, or kit)
- **Product context:** {{product_context}}
- **Target customer, geography, channel, and net price:** Use the request and available evidence. If not specified, use the U.S. as the starting geography for Pestie and label other assumptions. State whether the buying unit is a household, business, or individual and distinguish buyers from units, packs, and orders. Use annual TAM and SAM and year-one SOM unless Trevor specifies another period.

## 1. Total Addressable Market (TAM)

- Define the customer problem, market boundaries, geographic scope, and who counts as a potential customer. Exclude adjacent categories unless they serve the same problem. Track retail packs, kits, and refills at the appropriate selling unit. Do not count each item in a multipack as a separate sale or assume refill purchases without evidence.
- Estimate the total eligible buyers and annual purchase opportunity. Show annual units and revenue with a bottom-up calculation: eligible buyers × annual share with a qualifying need × purchases per affected buyer × units per purchase × net price per unit. Skip any factor already included in the denominator.
- If a credible published market total is available, compare it as a sanity check and explain differences in scope, geography, or time period. Do not present a modeled estimate as measured category sales.

## 2. Serviceable Addressable Market (SAM)

- Narrow TAM to the use cases and buyers Pestie could actually serve. Filter for relevant pest and use conditions, suitable DIY use, geographic and seasonal reach, product availability, and distribution. Where applicable, flag sale or shipping restrictions for review instead of assuming nationwide availability. Compare standalone delivery with a Smart Pest Plan inclusion or add-on: carton fit, packed dimensions and weight, and whether the next box would arrive when the customer needs it.
- Show which filters were applied, why they matter, and which overlap. Report remaining buyers, annual units, and annual revenue on the same basis as TAM.

## 3. Serviceable Obtainable Market (SOM)

- Compare direct competitors and substitutes. Explain how price, availability, channel, or differentiation affects what Pestie could realistically capture.
- Estimate year-one units from reachable eligible buyers × conversion or attach rate × units per order, capped by realistic capacity. Distinguish units from orders and cap sales by feasible inventory, production, and fulfillment. Deduplicate overlapping channels. Multiply by net price to show revenue. If actual Pestie reach is unknown, model per 10,000 eligible offers and label it illustrative, not a Pestie forecast.
- Report implied market share against the matching SAM measure and explain the assumptions supporting it. If a growth timeline is useful, show how reach, conversion, distribution, or capacity would have to change in later years; do not assume share grows automatically.

## Deliverable and quality checks

- Lead with a compact TAM/SAM/SOM table. Give a low, base, and high estimate where evidence allows. Include geography, period, buyers or reached audience, units, and revenue. Make clear when the SOM row is normalized to a sample audience and cannot support an actual market-share estimate.
- Show the formulas and cite key inputs beside the calculations. Label sourced facts, assumptions, and unknowns. Recheck arithmetic, units, and denominators. Avoid double-counting and false precision.
- End with the assumption that changes the result most and the next data point Pestie should verify. A market-size estimate is not proof of demand, profitability, or launch readiness.

## Required Pestie branding for generated files

The market-sizing workflow determines the analysis. [PestieBrand](https://github.com/TrevorW9/PestieBrand) is the source of truth for how the finished file looks and reads.

1. Before designing any PDF, slide deck, document, or other market-sizing file, use the connected GitHub app to open the current [chatgpt-brand-instructions.md](https://github.com/TrevorW9/PestieBrand/blob/main/chatgpt-brand-instructions.md) on `main`. Use the `pestie-brand` skill if available. Re-read the live sources for each new file or revision rather than relying on earlier runs or copying brand rules into this template.
2. For visual work, also open the current [color and visual hierarchy guide](https://github.com/TrevorW9/PestieBrand/blob/main/color-usage-and-visual-hierarchy.md), [approved palette](https://github.com/TrevorW9/PestieBrand/blob/main/brand-guidelines/colors.json), and [typography guide](https://github.com/TrevorW9/PestieBrand/blob/main/assets:fonts:/typography.md). Read [Voice and Tone](https://github.com/TrevorW9/PestieBrand/blob/main/Pestie-Voice-and-Tone.md) and [Messaging Pillars](https://github.com/TrevorW9/PestieBrand/blob/main/Pestie-Messaging-Pillars.md) for written copy. Use the original approved artwork if a logo is needed. Do not recreate it or invent brand values.
3. Create the actual requested file and inspect the rendered output. Check typography and font weights, color and contrast, logo treatment if used, legible tables, source links, and that the design did not alter the numbers, units, assumptions, or conclusions.
4. In the handoff, link the brand files actually read and disclose font or asset substitutions. If a required source is inaccessible or the agent cannot render or inspect the output, say exactly what was not verified. An unverified file may be shared as a draft, not as brand-verified.
