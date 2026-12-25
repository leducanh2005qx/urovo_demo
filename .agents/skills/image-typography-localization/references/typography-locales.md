# Typography and multilingual layout

The replacement should look like it belongs to the original design. Match the visual role of the old text, not just its nominal font name.

## Inspect the original style

Estimate or measure:

- font family or closest available family;
- weight, italic/oblique treatment, capitalization, and case;
- font size and line height relative to the source image;
- fill color, opacity, outline, shadow, glow, and contrast;
- horizontal/vertical alignment, baseline, tracking, and word spacing;
- maximum line width, number of lines, and distance to nearby artwork.

Use the original text box as the first constraint. Do not move a headline just because the translation is longer. Prefer, in order: a natural line break, a modest tracking adjustment, a modest size adjustment, or a carefully reviewed shorter translation. Never squash text horizontally or vertically unless the original design already uses that treatment.

## Font selection

Inspect the fonts available in the execution environment before rendering. Use a font with complete glyph coverage and a weight close to the source:

- Vietnamese: prefer a family with Vietnamese Latin extensions, such as an installed Noto Sans/Serif or another verified Vietnamese-capable family. Check all `ă â ê ô ơ ư đ` forms and tone marks.
- Japanese: use a verified Japanese CJK family and Japanese punctuation/glyph forms for the requested locale.
- Simplified Chinese: use a font with Simplified Chinese glyph coverage; do not assume Japanese glyph shapes are acceptable.
- Traditional Chinese: use a Traditional Chinese family and locale-appropriate glyphs.
- Korean: use a Korean-capable CJK family and check syllable blocks at the target size.
- Latin locales: use the closest available original family, preserving brand typography where it is protected.

Do not silently fall back to a font that creates tofu boxes, missing accents, incorrect CJK glyph variants, or a visibly different visual hierarchy. If the required font is unavailable, flag the output for review.

## Measuring and fitting

Render using SVG text or a text engine with reliable font metrics. Pillow is acceptable when the font, anchor, stroke, and line metrics are controlled. Measure the actual target string, including diacritics and punctuation, rather than estimating from character count.

For each text group:

1. Normalize the target text and preserve protected tokens.
2. Try the original alignment and the original number of lines.
3. Apply language-appropriate line breaking; do not split a model code, URL, number, or protected token.
4. Verify that glyph bounds, not only advance width, remain inside the render box.
5. Check collision against neighboring text, product edges, logos, and safe margins.
6. If it does not fit, produce a controlled alternative and flag the choice in the manifest.

The fit algorithm must fail visibly rather than silently clipping text. A line that overflows, a missing glyph, or a collision is `REVIEW` at minimum and `FAIL` when it affects the delivered artwork.

## Visual hierarchy

Preserve the original hierarchy between brand, model, headline, body, feature list, and legal text. A translated sentence may need more lines, but it should not become the largest element or cover the product. Keep contrast and effects consistent with the source; do not add a generic white panel merely to make translation easier.
