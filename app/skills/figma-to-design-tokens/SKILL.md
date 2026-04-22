---
name: figma-to-design-tokens
description: >
  Generate WaveMaker design tokens (JSON) from a Figma design URL. Use this skill when the user wants
  design tokens, component tokens, style tokens, or theme tokens from a Figma URL. Trigger phrases:
  "generate tokens from Figma", "extract design tokens", "Figma to tokens", "create component tokens",
  "generate design tokens". Also trigger when the user pastes a Figma URL and mentions "tokens" or
  "theme". This skill requires the Figma MCP to be connected.
---

# Figma to WaveMaker Design Tokens

Generate per-component design token JSON files from Figma designs using the Figma MCP.

## Workflow

### Step 1: Extract Design from Figma

Parse the Figma URL to extract `fileKey` and `nodeId`, then:

1. Call `get_design_context` via `CallMcpTool` with server `user-figma`, passing `fileKey` and `nodeId`.
2. Call `get_screenshot` via `CallMcpTool` with server `user-figma`, passing `fileKey` and `nodeId`.

### Step 2: Check Foundation Tokens First

Before creating any custom tokens, read the foundation tokens reference to understand what's already provided by the WaveMaker theme:
- Read `references/foundation-tokens.md` from the `figma-to-wavemaker` skill (path: `~/.cursor/skills/figma-to-wavemaker/references/foundation-tokens.md`)
- Check if a built-in appearance already matches the design (e.g., `btn.filled` + `primary` status, `label.text` + `muted` status, `rating` default gold stars)
- Only generate custom tokens for what DIFFERS from the foundation

### Step 3: Detect Components

From the Figma data, identify every visible UI component. Use `references/token-schema.md` for the full component name list, allowed token types, and authoring rules.

For each component, determine:
- **Appearances**: Each visually distinct style (e.g., filled, outlined, ghost)
- **Variant groups**: size (sm/md/lg), status (primary/secondary/destructive), etc.
- **States**: disabled, hover, focus, pressed, selected, error — only if visually present
- **Widget parts**: Each widget has sub-parts (root, text, icon, header, content, etc.) — see `references/token-schema.md` for part mapping per widget. Generate part-prefixed tokens when Figma shows different styling on sub-parts.
- **Tokens**: background, color, border.*, font-*, gap, height, box-shadow, icon.size, opacity, etc.

### Step 4: Generate Token JSON

For each detected component, generate a JSON file following the exact schema in `references/token-schema.md`.

### Step 5: Write Output Files

Write each component's JSON to: `<output_folder>/components/<component>/<component>.json`

Default output folder: current workspace `output/` directory.

**Folder/file naming uses the full component name** (e.g., `button/button.json`, `label/label.json`, `container/container.json`). The JSON root key inside the file uses the **component prefix** (which is `btn` for buttons, and the full name for everything else).

Examples:
- `output/components/button/button.json` → root key: `"btn"`
- `output/components/label/label.json` → root key: `"label"`
- `output/components/container/container.json` → root key: `"container"`
- `output/components/select/select.json` → root key: `"select"`
- `output/components/picture/picture.json` → root key: `"picture"`
- `output/components/rating/rating.json` → root key: `"rating"`
- `output/components/list/list.json` → root key: `"list"`
- `output/components/list-template/list-template.json` → root key: `"list-template"`

Create directories as needed. One file per component. For lists, generate **two** files: `list.json` (container-level tokens) and `list-template.json` (row-level tokens like background, padding, border-radius, min-height).

## Critical Rules

### Rule 1: GLOBAL TOKENS FIRST — static values only as last resort

**EVERY value MUST use a global foundation token reference if one exists.** Static/literal values are ONLY allowed when no matching global token exists. This ensures app-wide consistency.

Before writing any value, check the lookup table in `references/token-schema.md` → "Foundation Token References". If the design value matches (or is close to) a global token, use the reference:

**Spacing** (`padding`, `gap`, `margin`, `height`, `min-width`):
`0px`→`{space.0.value}`, `4px`→`{space.1.value}`, `8px`→`{space.2.value}`, `12px`→`{space.3.value}`, `16px`→`{space.4.value}`, `20px`→`{space.5.value}`, `24px`→`{space.6.value}`, `28px`→`{space.7.value}`, `32px`→`{space.8.value}`, `36px`→`{space.9.value}`, `40px`→`{space.10.value}`, `44px`→`{space.11.value}`, `48px`→`{space.12.value}`

**Radius** (for `radius` or `border.radius` depending on component):
`0px`→`{radius.none.value}`, `2px`→`{radius.xxs.value}`, `4px`→`{radius.xs.value}`, `8px`→`{radius.sm.value}`, `12px`→`{radius.md.value}`, `16px`→`{radius.lg.value}`, `28px`→`{radius.xl.value}`, `32px`→`{radius.xxl.value}`, `1000px`/pill→`{radius.pill.value}`, circle→`{radius.circle.value}`

**IMPORTANT for radius**: If the design shows a **circular/fully-rounded element** (buttons, dots, avatars), ALWAYS use `{radius.circle.value}` — NEVER calculate `height/2` as a static px value. The circle token (1000px) guarantees a perfect circle at any size.

**Border width**: `0px`→`{border.width.0.value}`, `1px`→`{border.width.1.value}`, `2px`→`{border.width.2.value}`, `3px`→`{border.width.3.value}`

**Border style**: `solid`→`{border.style.solid.value}`, `dotted`→`{border.style.dotted.value}`, `dashed`→`{border.style.dashed.value}`. NOTE: `"none"` has NO token — use literal `"none"`.

**Shadow**: `none`→`{elevation.shadow.none.value}`, levels 1-5→`{elevation.shadow.N.value}` or `{box-shadow.N.value}`

**Icon size**: `12px`→`{icon.size.xs.value}`, `18px`→`{icon.size.sm.value}`, `24px`→`{icon.size.md.value}`, `30px`→`{icon.size.lg.value}`, `36px`→`{icon.size.2x.value}`

**Font weight**: `400`→`{font.weight.400.value}`, `500`→`{font.weight.500.value}`, `600`→`{font.weight.600.value}`, `700`→`{font.weight.700.value}` (all weights 100-900 available)

**Font size** (via typography scale): `11px`→`{label.small.font-size.value}`, `12px`→`{body.small.font-size.value}`, `14px`→`{body.medium.font-size.value}`, `16px`→`{body.large.font-size.value}`, `22px`→`{h4.font-size.value}`, `24px`→`{h3.font-size.value}`, `28px`→`{h2.font-size.value}`, `32px`→`{h1.font-size.value}`

**When to use static values**: Only when the design value has NO matching global token (e.g., custom hex colors like `"#7C4DFFff"`, non-standard sizes like `"14px"` padding, `"30px"` radius).

### Rule 2: Per-component property structure

Property paths are NOT universal — each component has its own structure. Using the wrong path produces CSS variables the component doesn't read. See `references/token-schema.md` → "Per-Component Property Structure" for the definitive reference. Key differences:

| Property | `btn`, `picture` | `container`, `list`, `list-template` | `label` | `icon` | `rating` |
|----------|-----------------|------------------------------------|---------| -------|----------|
| background | `background` (flat) | `background.color` (nested) | `background-color` | — | — |
| radius | `radius` (sibling) | `border.radius` (nested) | `border.radius` | — | — |
| shadow | `shadow` | `box-shadow` | — | — | — |
| icon size | `icon.size` | — | — | `font-size` | `icon.size` |

### Rule 3: `type` key required on every leaf token

Every leaf token MUST have both `value` and `type` keys. Allowed types (from the actual foundation source):
- `color` — all color properties (background, color, border.color, icon.color)
- `space` — spacing/dimension (padding, gap, height, min-width, icon.size, border.width)
- `font` — typography (font-size, font-weight, font-family, line-height, letter-spacing)
- `radius` — radius AND catch-all (radius, border.radius, opacity, shadow, box-shadow, cursor, text-transform, text-decoration)
- `border` — border structure (border.width, border.style)

There is NO `shadow` or `misc` type. Shadow/box-shadow use `"type": "radius"`. Border-style uses `"type": "border"`.

### Rule 4: Remaining format rules

4. **8-digit hex colors** — `"#7C4DFFff"` (with `ff` alpha suffix).
5. **Padding ALWAYS shorthand** — Use CSS shorthand: 1 value (all sides), 2 values (vertical horizontal), or 4 values (top right bottom left). NEVER use longhand sub-properties (`padding.top`, `padding.left`, etc.). Can mix refs: `"{space.1.value} {space.6.value}"`. Same applies to `border.width` and `border.radius` — use shorthand like `"{border.width.0.value} {border.width.0.value} {border.width.1.value} {border.width.0.value}"` for single-side borders.
6. **No meta or selectors** — Output only the `appearances` subtree.
7. **No linear gradients** — Never use gradient values.
8. **Component naming** — Button root key is `btn`. All others use full name. Folder always uses full name: `button/button.json`.
9. **Deduplication** — If existing tokens provided, only append new appearances.
10. **Every appearance must be referenced** — Must match a `class` in the markup.
11. **`border.style` for borderless inputs** — Use literal `"none"` (NOT `{border.style.none.value}` which doesn't exist).
12. **Complete default overrides for icon-only buttons** — Button appearances MUST include: `padding`, `height`, `min-width`, `radius`, `border.*`, `background`, `color`, `icon.size`.
13. **Complete default overrides for inline/embedded selects** — See template in `references/token-schema.md`.
14. **Bottom bar separator tokens** — When the design has a fixed bottom action bar, ALWAYS include `box-shadow` or `border` on the bar container token for visual separation.
15. **List item separator tokens** — ⚠️ **CRITICAL React Native limitation**: `item.*` (and other sub-part paths like `heading.*`, `title.*`) inside `mapping` have **NO EFFECT** in React Native. The `componentVariantsFormatter` generates CSS custom properties (e.g., `--wm-list-item-background-color`) that are silently ignored by `css-to-react-native-transform`, producing an EMPTY `variants` object. **Only ROOT-level token properties work** (background, border, padding on the component root). To override list-template background, use a SEPARATE `list-template/list-template.json` token file (it targets the component root, so it works). For flat/borderless list rows, generate `box-shadow: "{elevation.shadow.none.value}"` and `border.*` tokens in `list-template`.
16. **Extract exact colors per widget part** — Every color token MUST be the literal color visible in the design. NEVER substitute the theme accent for widget-specific colors. Star ratings are almost always gold/yellow, not theme color.
17. **Button width proportions in action bars** — Use `min-width` tokens to approximate button width proportions.
18. **Foundation-first token generation** — Only generate custom tokens for the delta from foundation defaults.
19. **No custom token for standard gold rating stars** — The foundation already provides gold stars. Only override if the design shows non-gold stars.
20. **Background colors on every colored section (CRITICAL)** — Every container/card/banner with a non-white/non-transparent background MUST get a `background.color` token. Promo banners, hero sections, colored cards, tinted action cards — these are the most commonly missed tokens and make the output look like a wireframe.
21. **⚠️ RESERVED APPEARANCE NAMES — NEVER use these as custom appearance names.** The WaveMaker foundation registers built-in styles with specific class-name selectors. If a custom appearance name collides with a reserved name, the built-in styles (background, padding, borderRadius, etc.) silently merge in, corrupting your custom styling.

    | Component prefix | Reserved names (NEVER use) | Effect if collided |
    |---|---|---|
    | `btn` | `default`, `primary`, `secondary`, `danger`, `success`, `warning`, `info`, `link`, `dark`, `light`, `only-label` | Built-in colored bg/border/text overrides |
    | `label` | `default`, `primary`, `secondary`, `success`, `warning`, `danger`, `info`, `muted` | **Badge styles**: bg-color + padding 32/16 + borderRadius 6 + fontWeight 700 |
    | `container` | `default`, `outlined`, `elevated` | Built-in container chrome |
    | `picture` | `default`, `thumbnail` | Built-in picture sizing/shape |

    Also avoid as standalone label classes: `h1`-`h6`, `p`, `media-heading`, `text-primary`, `text-secondary`, `text-success`, `text-warning`, `text-danger`, `text-info`, `text-muted`.
    **Use descriptive alternatives**: `label-subtle` not `label-muted`, `label-accent` not `label-primary`, `btn-cta` not `btn-primary`, `btn-standard` not `btn-default`.

22. **Default Override Analysis (CRITICAL)** — For EVERY widget, compare its built-in defaults against the design and generate explicit override tokens to neutralize any default that doesn't match. This is the #1 cause of visual mismatch. Key offenders:
    - **`list`**: `item.*` sub-part token overrides have **NO EFFECT** in React Native (see Rule 15). Only ROOT-level list tokens work. Use a SEPARATE `list-template/list-template.json` token with `background.color: "transparent"`.
    - **`btn`**: borderRadius is **32px** (pill-shaped!), padding is **12/24**, textTransform is **capitalize**. Override when design differs.
    - **`search`**: input background is **#dddddd (grey)**, not white. Override for white/custom search bars.
    - **`label`**: text color is **#888888 (grey)**, not black. Override for dark text.
    - **`icon`**: has **8px right padding** on icon element. Override for tight layouts.
    - **`card`**: header background is **#dddddd (grey)**. Override for white/custom headers.
    - **`chips`**: has **elevation: 1** (Android shadow). Override for flat chips.
    - **`select`**: minWidth **160px**, padding 12, border 1px solid. Use **Inline Select Override Template** for embedded selects.
    - **`carousel`**: slide.paddingHorizontal **16px** (side gaps), slide.transform **scale(0.8)** (inactive slide shrink). For full-bleed hero carousels → override `slide.padding: "0px"` and `slide.transform: "none"`.
    - **`mobile-tabbar`**: menu.backgroundColor uses theme variable (default WHITE). CANNOT be overridden per-page — use custom container tab bar for dark pages.
    - See `references/token-schema.md` Widget Default Overrides Checklist and `references/widget-defaults.md` OVERRIDE WHEN sections for full details.

## Output Verification Checklist

Before outputting any token file, verify EVERY item:

- [ ] JSON structure: `{ "<component>": { "appearances": { "<name>": { "mapping": { ... } } } } }`
- [ ] Root key: `btn` for buttons, full name for everything else
- [ ] Every leaf token has BOTH `value` AND `type` keys
- [ ] `type` is one of: `color`, `space`, `font`, `radius`, `border` — NO `shadow`, NO `misc`
- [ ] Per-component property paths: `btn`/`picture` use flat `background`/`radius`/`shadow`; `container`/`list`/`list-template` use `background.color`/`border.radius`/`box-shadow`; `label` uses `background-color`/`border.radius`/`text.decoration` (nested under `text`); `icon` uses `font-size`; `rating` uses `icon.size` and `states.active.icon.color`
- [ ] List row styling in separate `list-template` token file (NOT `listItem.*` sub-parts in `list` — `item.*` has NO EFFECT in RN)
- [ ] Foundation references used EVERYWHERE a match exists — static values ONLY for custom colors and non-standard sizes
- [ ] No invalid references: `{border.style.none.value}` does NOT exist (use literal `"none"`), `{border.radius.*}` does NOT exist (use `{radius.*}`)
- [ ] Hex colors have `ff` alpha suffix (e.g., `#7C4DFFff`)
- [ ] Every appearance name matches a `class` in the markup
- [ ] **No reserved name collisions**: appearance names do NOT match built-in selectors (see Rule 21). Verify: no `btn-primary/default/secondary/...`, no `label-muted/primary/danger/...`, no `container-default/outlined/elevated`
- [ ] Rating uses `icon.color` (inactive) and `states.active.icon.color` (filled) — NOT `activeStar`/`inactiveStar`
- [ ] **No reserved name collisions**: appearance names do NOT match built-in selectors (see Rule 21). Verify: no `btn-primary/default/secondary/...`, no `label-muted/primary/danger/...`, no `container-default/outlined/elevated`
- [ ] One file per component: `tokens/<component>/<component>.json`
- [ ] **Default overrides applied**: Every `list` appearance uses only ROOT-level tokens (no `item.*` sub-part tokens); list-template background overridden via separate `list-template/list-template.json`; button borderRadius/padding/textTransform overridden when design differs; search background overridden; label color overridden for dark text

## Common Token Mistakes

| Wrong | Right | Why |
|-------|-------|-----|
| `{ "value": "#FF0000" }` | `{ "value": "#FF0000ff", "type": "color" }` | Need `type`; add `ff` alpha |
| `"type": "shadow"` | `"type": "radius"` | No shadow type exists |
| `"type": "misc"` | `"type": "radius"` or `"border"` | No misc type exists |
| `"background": { "value": "#7C4DFF" }` (container) | `"background": { "color": { "value": "#7C4DFFff", "type": "color" } }` | Must nest under `.color` |
| `"radius": { "value": "30px" }` (container) | `"border": { "radius": { "value": "30px", "type": "radius" } }` | Must nest under `border` |
| `"shadow": { "value": "..." }` (container) | `"box-shadow": { "value": "...", "type": "radius" }` | Property is `box-shadow` |
| `"padding": { "value": "16px" }` (no type) | `"padding": { "value": "{space.4.value}", "type": "space" }` | Need `type`; prefer foundation ref |
| `"activeStar.color"` | `"states.active.icon.color"` | Rating uses states path |
| Root key `"button"` | Root key `"btn"` | Buttons use `btn` prefix |
| `{ "btn": { "x": { "mapping": ... } } }` | `{ "btn": { "appearances": { "x": { "mapping": ... } } } }` | Missing `appearances` level |
| `"border.color": { "value": "..." }` | `"border": { "color": { "value": "..." } }` | Must be nested object |
| `"#7C4DFF"` | `"#7C4DFFff"` | Always include `ff` alpha suffix |
| `"listItem.background.color"` (in list token) | `"background.color"` (in list-template token) | Row styling is a separate `list-template` component |
