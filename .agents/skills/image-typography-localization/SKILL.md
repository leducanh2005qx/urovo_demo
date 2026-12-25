---
name: image-typography-localization
description: Analyze and localize text in advertising images, banners, posters, infographics, and product artwork while preserving the original layout, products, logos, and visual style.
metadata:
  short-description: Localize image typography safely
---

# Image Typography Localization

Use this skill when text is baked into an image and must be translated, replaced, or restyled without redesigning the artwork. It applies to advertising images, banners, posters, infographics, packaging, and product marketing artwork. Do not use it as a substitute for editing ordinary HTML or editable source copy.

## Non-negotiable invariants

- Keep the original file untouched. Work from a copy and preserve a recoverable original for every output.
- Preserve image dimensions, aspect ratio, product photography, logos, badges, certification marks, and non-target artwork.
- Do not use an AI-generated product or logo as a replacement for the real asset.
- Treat brand names, model names, product codes, certification names, URLs, measurements, dates, and other protected tokens as immutable unless the user explicitly asks to change them.
- Analyze first and make a treatment proposal before editing. If the user has not authorized a mutation, stop after the proposal; if they have authorized the edit, show the proposal and then proceed in the same workflow.
- Never publish an output that fails quality control. Return the flagged artifact and the reason for review instead.

## Required workflow

1. **Inventory and preserve.** Identify the source file, format, dimensions, color mode, resolution, and intended locale. Copy the source into an `original/` or equivalent protected location before editing.
2. **Analyze.** Read [references/image-analysis.md](references/image-analysis.md). Inspect the complete image, run OCR when available, and record text boxes, reading order, confidence, and semantic roles. Mark uncertain OCR rather than guessing.
3. **Classify and translate.** Separate translatable copy from logos, brand/model tokens, legal text, technical terms, numbers, and text that belongs to a product-screen screenshot. Prepare an editable translation table before rendering; read [references/translation-manifest.md](references/translation-manifest.md).
4. **Plan typography.** Read [references/typography-locales.md](references/typography-locales.md). Match the original font character, weight, color, alignment, line spacing, tracking, and hierarchy. Fit the translated text inside the original text region without shrinking it so far that the hierarchy is lost.
5. **Edit locally.** Read [references/editing-qc.md](references/editing-qc.md). Remove only the old text pixels using the least invasive suitable method, then render the approved translation with SVG or Pillow (or an equivalent deterministic renderer). Keep products, logos, and untouched pixels intact.
6. **Quality control.** Compare source and output, re-check OCR, inspect glyphs and accents, verify geometry, and inspect the repaired background at 100% and at the intended display size. Use the PASS / REVIEW / FAIL rules in the editing reference.
7. **Export.** Keep the original resolution and aspect ratio. Write the final file under a locale-specific path, preserve an editable translation manifest and QC result, and publish only after a PASS and explicit publication authorization.

## Supported locales

Support `en`, `vi`, `ja`, `zh`, `ko`, and additional locales when the required font and translation are available. Use locale-appropriate glyphs and punctuation rather than simply substituting a Latin font. For Vietnamese, verify every diacritic and combining mark. For Japanese, Chinese, and Korean, choose a font for the requested script/region and do not assume that a generic CJK fallback has the correct glyph shapes.

## Output contract

Unless the user specifies another layout, use a structure like:

```text
<project>/original/<source-file>
<project>/locales/<locale>/<source-stem>.<png|webp|jpg>
<project>/locales/<locale>/<source-stem>.translations.json
<project>/locales/<locale>/<source-stem>.qc.md
```

PNG is the safest lossless editing output. Use WebP or JPEG only with an explicit quality target, and verify that the chosen encoder has not changed the required resolution, transparency, or fine text edges. Keep intermediate masks and an edit manifest when the work may need revision.

## Reference routing

- Read `references/image-analysis.md` for OCR, region mapping, and content classification.
- Read `references/translation-manifest.md` before translating or before allowing translation review.
- Read `references/typography-locales.md` for font selection, measurement, fitting, and script-specific rules.
- Read `references/editing-qc.md` before removing pixels, rendering text, or deciding whether an output is publishable.
