# Pestie Cover — Reusable Master

**Status: repeatability test passed with user-supplied official fonts on December 11, 2026.** Future output still requires per-file font verification and authorized font access.

The editable layout specification is [cover-template.html](cover-template.html). The **tested PDF production renderer** is [render-cover.py](render-cover.py), which uses WeasyPrint to embed CFF/OpenType Tiempos and TrueType Neue Haas fonts, and checks the resulting PDF with pdffonts. The layout preserves the reviewed, clean, white, letter-size cover: official vector Pestie logo at the upper left; small uppercase category; large dark-green report title; research type below; thin divider and date near the bottom. No photographs or decorative imagery.

## Required variable fields
- `PEST_CATEGORY` — e.g. Outdoor Flies, Rodents.
- `REPORT_TITLE` — short category/product investigation name.
- `RESEARCH_TYPE` — e.g. Market Opportunity Assessment.
- `PUBLICATION_DATE` — full date.

## Immutable layout and brand controls
- Use the **actual** current Pestie logo SVG from `TrevorW9/PestieBrand/assets:logo:/Pestie Logo (1).svg`; retain its original geometry, fills, and aspect ratio. Fetch live, or use a byte-identical approved local copy.
- Read current `TrevorW9/PestieBrand/chatgpt-brand-instructions.md` and `assets:fonts:/typography.md`.
- Use **Tiempos Headline Black** (900) for the display title and **Neue Haas Unica Pro** Regular (400) / Bold (700) for supporting text. Fonts must be available under valid license and embedded in the final PDF. Font names in CSS alone are *not* embedding proof.
- Never upload licensed font files into this research repository; resolve them from authorized asset storage at render time.
- Do not silently substitute Times, Helvetica, synthetic 600-weight, or a recreated logo.
- Color values around the logo follow current brand palette; do not recolor the logo.
- Cover is unnumbered and precedes the two decision-useful opening content pages.

## Rendering and QA
1. Replace only the four data fields plus the local approved logo/font resource locations. Escape user-provided text.
2. Render at US Letter with no browser print headers/footers; inspect full-size output and longer-title wrapping.
3. Run `pdffonts <output.pdf>` (or equivalent) and verify actual embedded Tiempos Headline Black and Neue Haas Unica Pro. Inspect the source logo's aspect ratio and rendered proportions.
4. Repeat using **Outdoor Fly Control** and **Rodent Control** to verify visual consistency.
5. If licensed fonts cannot be accessed/embedded, **stop final brand approval** and label any fallback-font PDF `PROVISIONAL — typography not verified`. Do not replace an approved reference with a substitute-font preview.

## References
- [Report Design System](../report-design-system.md)
- [Research Standards](../research-standards.md)
- [Live PestieBrand instructions](https://github.com/TrevorW9/PestieBrand/blob/main/chatgpt-brand-instructions.md)

This template is a repeatable design specification, not permission to publish reports without the research completeness gates.

## Verified December 11, 2026

Two one-page covers (Outdoor Fly Control and Rodent Control) rendered successfully with the official original SVG and user-provided Tiempos Headline Black, Neue Haas Unica Pro Regular, and Neue Haas Unica Pro Bold. PDF font inspection confirmed three embedded subsets. The PDF subset metadata displayed `Tiempos-Heavy` and `Unica` variants, which is why the original source font identity must also be checked. Licensed full font files remain outside this public repository. Do not copy font files or embed a reference PDF in the public repo without authorization for redistribution.
