# Translation manifest

Keep translations separate from the renderer so a user can edit and approve wording before the output image is produced. Store one manifest next to each localized output, or use one manifest for a clearly related set of image variants.

## Recommended record

```json
{
  "source": "original/banner.png",
  "source_sha256": "...",
  "locale": "vi-VN",
  "output": "locales/vi-VN/banner.webp",
  "image_size": [1920, 780],
  "items": [
    {
      "id": "headline-01",
      "source_text": "One platform. Two designs.",
      "target_text": "Một nền tảng. Hai thiết kế.",
      "status": "approved",
      "role": "marketing_copy",
      "protected_tokens": ["DT610"],
      "ocr_box": [180, 210, 610, 62],
      "render_box": [180, 210, 610, 80],
      "font_family": "Noto Sans",
      "font_weight": 700,
      "font_size_px": 42,
      "fill": "#111111",
      "align": "left"
    }
  ]
}
```

## Status rules

- `draft`: machine or first-pass translation; do not render for delivery.
- `needs_review`: OCR, terminology, legal meaning, or layout is uncertain.
- `approved`: wording and protected-token handling have been reviewed for rendering.
- `rejected`: do not use this item.

The renderer must refuse to export a delivery image if a translatable item is not `approved`, unless the user explicitly requests a draft preview and the output is clearly labeled as a draft.

## Translation rules

- Preserve model names, brand names, product codes, URLs, units, numbers, and official certification names by default.
- Keep terminology consistent across variants of the same campaign.
- Do not translate text inside a product-screen screenshot unless it is explicitly in scope; list it as a separate manual-edit item when the source UI cannot be edited safely.
- Keep the source text, target text, and any translator note so revisions do not require re-running OCR.
- Normalize text for the target script, then verify the actual rendered glyphs. Unicode normalization does not prove that a font supports every character.
