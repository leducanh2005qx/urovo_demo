# Local editing and quality control

## Non-destructive editing

Use a separate working copy and keep the original source. Prefer a lossless intermediate. Keep the mask, repair method, renderer settings, font files or font identifiers, translation manifest, and QC result with the localized output when the work may be revised.

### Removing old text

Choose the smallest method that restores the background:

1. **Clean source layer or background patch** when an approved text-free asset exists.
2. **Texture-aware inpainting** for simple texture, gradients, or repeated background patterns.
3. **Local reconstruction** with sampled colors, gradients, cloned texture, or vector shapes when inpainting would smear edges.
4. **Manual review** when text overlaps a product, shadow, logo, person, fine pattern, or reflective surface.

Feather a mask only enough to avoid a hard seam. Do not blur a whole banner to hide old words. Do not paint over a product, a logo, or a protected badge. When a mask intersects a protected region, split it or stop for review.

### Rendering new text

Render text separately where possible, preferably as SVG or a high-resolution transparent layer, then composite it at the original pixel coordinates. Pillow is suitable for deterministic raster rendering when the font and metrics are explicit. Preserve alpha, color profile, and resolution during compositing.

Keep the final output dimensions exactly equal to the source unless the user explicitly requests a resize. Do not replace real product photography or branding with generated artwork.

## QC checklist

Run these checks on every output:

- **Geometry:** width, height, aspect ratio, orientation, and intended crop match the source.
- **Text:** every approved translation appears once, is readable, and is not clipped, wrapped unexpectedly, or outside its render box.
- **Glyphs:** no tofu boxes, missing accents, broken combining marks, wrong CJK glyph variant, or unexpected fallback font.
- **Protected content:** product shape, screen, shadow, logo, badge, certification mark, model code, number, and legal text are unchanged unless explicitly approved.
- **Old copy:** re-run OCR or inspect the mask at 100% to ensure old translatable text is gone; allowlisted brand/model/technical terms may remain.
- **Background repair:** inspect repaired regions at 100% and at the intended display size for halos, seams, repeated texture, color shifts, blur, and inpainting artifacts.
- **Difference map:** compare source and output with a visual diff. Differences should be contained in the planned text/repair regions plus the expected new text edges.
- **Export:** open the encoded PNG/WebP/JPEG again and verify it is not corrupted, its color mode is correct, and its resolution is unchanged.

## Decision state

Record one result:

- `PASS`: all checks pass, protected content is intact, and the translation is approved.
- `REVIEW`: wording, OCR, font availability, background repair, or a minor layout choice needs human inspection. Do not publish automatically.
- `FAIL`: text is clipped or missing, old copy remains, the product/logo changed, dimensions changed unexpectedly, or the repair is visibly damaged. Do not publish.

Use a report that names the exact image, locale, regions checked, unresolved issues, and output path. A pixel-difference score is evidence, not the only decision rule: a small change to a logo can be more serious than a larger change inside a planned text mask.
