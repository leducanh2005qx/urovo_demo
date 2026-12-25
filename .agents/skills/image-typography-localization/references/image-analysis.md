# Image analysis and region map

The goal of analysis is to create a reliable map of what may change and what must not change. Do not start inpainting or rendering until the map is complete enough to protect the product and logo regions.

## 1. Record the source

Record:

- filename and source path;
- pixel width and height, aspect ratio, orientation, DPI if available;
- format, color mode, alpha channel, and embedded color profile;
- intended output locale(s) and display context;
- a checksum or another identifier for the untouched source.

Never overwrite the source. If the source is already inside a project, create a locale-specific output directory rather than replacing it in place.

## 2. Build an OCR inventory

Run OCR over the full image and, when possible, over likely text regions at a scale that preserves small characters. For each result record:

```text
id, raw_text, normalized_text, language, confidence,
x, y, width, height, rotation, reading_order, region_role
```

Coordinates should be in source pixels. A normalized version `(x / image_width, y / image_height, width / image_width, height / image_height)` is useful for responsive variants. Keep the raw OCR text and the corrected transcription separate; OCR corrections must be reviewable.

If OCR is unavailable or confidence is low, inspect the image manually and mark the transcription as `needs_review`. Never invent unreadable words from context.

## 3. Classify every visible text region

Assign one role to each region:

- `marketing_copy`: slogan, headline, body copy, feature text, call to action;
- `brand`: company, partner, or product brand logo/text;
- `model_or_code`: model name, SKU, serial-like code, or product identifier;
- `technical_or_certification`: standards, radio bands, operating-system names, certification badges, or protocol names;
- `numeric_or_fact`: dimensions, weights, speed, dates, counts, percentages, ratings, or prices;
- `legal_or_required`: copyright, trademark, safety, or regulatory text;
- `product_screen_ui`: text visible inside a device or software screenshot;
- `decorative_or_uncertain`: text that needs a human decision before editing.

Only `marketing_copy` is translated by default. Translate other roles only when the user explicitly includes them and the change is legally and technically appropriate. Preserve official capitalization, punctuation, and token spelling for protected text.

## 4. Map visual regions, not just OCR boxes

OCR boxes can be too tight or fragmented. For each text group, define a `text_region` that includes the full visual area needed to remove the old copy and a `render_region` that defines the safe area for the replacement. Also mark protected regions for:

- the product and its shadow/reflection;
- logos, icons, badges, seals, and certification marks;
- people, hands, props, and important background objects;
- gradients, patterns, and texture that should be sampled during repair.

If a text region overlaps a product or logo, split the repair into smaller masks or require manual review. Do not use a large rectangle that crosses protected content.

## 5. Proposed analysis report

Before editing, summarize:

1. source dimensions and aspect ratio;
2. every text group and its classification;
3. the proposed translation and protected tokens;
4. font/style observations and fitting risks;
5. the planned mask and rendering method for each group;
6. unresolved OCR or translation questions;
7. expected output paths and QC checks.

The proposal should make it possible for a user to correct the translation or region map before any pixels are changed.
