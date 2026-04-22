# Design Token Schema

## Component Names

Use these exact names: accordion, anchor, audio, badge, barcodescanner, breadcrumb, btn, button-group, calendar, camera, cards, carousel, checkbox, checkboxset, chips, container, currency, datetime, dropdown-menu, fileupload, form-control, grid-layout, icon, label, left-nav, list, list-template, login, lottie, message, modal-dialog, nav, page-layout, pagination, panel, picture, popover, progress-bar, progress-circle, radioset, rating, richtext-editor, scrollbar, search, select, slider, spinner, switch, tabbar, tabs, textarea, tile, toast, toggle, video, webview, wizard

## JSON Structure

```json
{
  "<component>": {
    "appearances": {
      "<appearance-name>": {
        "mapping": {
          "<token>": { "value": "<literal-or-reference>", "type": "<type>" },
          "states": {
            "<state>": {
              "<token>": { "value": "<literal-or-reference>", "type": "<type>" }
            }
          }
        },
        "variantGroups": {
          "<groupType>": {
            "<variant>": {
              "<token>": { "value": "<literal-or-reference>", "type": "<type>" },
              "states": {
                "<state>": {
                  "<token>": { "value": "<literal-or-reference>", "type": "<type>" }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

## Token Value Format

Each leaf token is an object with `value` and `type` keys:
```json
{ "value": "#7C4DFFff", "type": "color" }
{ "value": "16px", "type": "space" }
{ "value": "{space.4.value}", "type": "space" }
{ "value": "{radius.circle.value}", "type": "radius" }
{ "value": "600", "type": "font" }
```

### Allowed `type` Values (from actual foundation source)

| `type` | Used for |
|--------|----------|
| `color` | background, color, border.color, ripple.color, icon.color |
| `space` | padding, gap, height, min-width, icon.size, skeleton.*, border.width |
| `font` | font-size, font-family, font-weight, line-height, letter-spacing |
| `radius` | radius, border.radius, opacity, box-shadow, shadow, cursor, text-transform (catch-all) |
| `border` | border.width, border.style |

**NOTE**: There is NO `shadow` or `misc` type. Shadow uses `"type": "radius"`. Border-style and border-width use `"type": "border"`. Opacity, cursor, text-transform use `"type": "radius"`.

### Foundation Token References

When a design value matches a foundation token, prefer the reference syntax `{token.path.value}`. Override tokens resolve references because the codegen includes foundation tokens via Style Dictionary.

| Reference | Resolves To | When to Use |
|-----------|-------------|-------------|
| `{space.0.value}` | 0px | No spacing |
| `{space.1.value}` | 4px | Tight gap |
| `{space.2.value}` | 8px | Small gap |
| `{space.3.value}` | 12px | Medium gap |
| `{space.4.value}` | 16px | Standard gap |
| `{space.5.value}` | 20px | Medium-large gap |
| `{space.6.value}` | 24px | Large gap |
| `{space.8.value}` | 32px | Section gap |
| `{space.12.value}` | 48px | Major gap |
| `{radius.none.value}` | 0px | Sharp corners |
| `{radius.xs.value}` | 4px | Subtle rounding |
| `{radius.sm.value}` | 8px | Cards, buttons |
| `{radius.md.value}` | 12px | Medium rounding |
| `{radius.lg.value}` | 16px | Large rounding |
| `{radius.xl.value}` | 28px | Pill-ish shapes |
| `{radius.xxl.value}` | 32px | Full pill buttons |
| `{radius.pill.value}` | 1000px | Perfect pills |
| `{radius.circle.value}` | 1000px | Perfect circles |
| `{border.style.solid.value}` | solid | Solid borders |
| `{border.style.dotted.value}` | dotted | Dotted borders |
| `{border.style.dashed.value}` | dashed | Dashed borders |
| `{border.style.base.value}` | solid | Default border style |
| `{border.width.0.value}` | 0px | No border width |
| `{border.width.1.value}` | 1px | Thin border |
| `{border.width.2.value}` | 2px | Medium border |
| `{border.width.3.value}` | 3px | Thick border |
| `{border.width.base.value}` | 1px | Default border width |
| `{elevation.shadow.none.value}` | none | No shadow |
| `{elevation.shadow.1.value}` | subtle shadow | Card shadow |
| `{elevation.shadow.2.value}` | medium shadow | Elevated |
| `{elevation.shadow.3.value}` | prominent shadow | High elevation |
| `{box-shadow.none.value}` | none | No shadow (alt) |
| `{box-shadow.1.value}` | subtle shadow (rgba) | Card shadow (alt) |
| `{box-shadow.2.value}` | medium shadow (rgba) | Elevated (alt) |
| `{icon.size.xs.value}` | 12px | Extra-small icon |
| `{icon.size.sm.value}` | 18px | Small icon |
| `{icon.size.md.value}` | 24px | Medium icon |
| `{icon.size.lg.value}` | 30px | Large icon |
| `{icon.size.2x.value}` | 36px | 2x icon |
| `{font.weight.400.value}` | 400 | Normal weight |
| `{font.weight.500.value}` | 500 | Medium weight |
| `{font.weight.600.value}` | 600 | Semi-bold weight |
| `{font.weight.700.value}` | 700 | Bold weight |
| `{body.small.font-size.value}` | 12px | Small body text |
| `{body.medium.font-size.value}` | 14px | Medium body text |
| `{body.large.font-size.value}` | 16px | Large body text |
| `{label.small.font-size.value}` | 11px | Small label text |
| `{h4.font-size.value}` | 22px | Heading 4 |
| `{h3.font-size.value}` | 24px | Heading 3 |
| `{h2.font-size.value}` | 28px | Heading 2 |
| `{h1.font-size.value}` | 32px | Heading 1 |
| `{color.primary.@.value}` | #FF7250 | Primary color |
| `{color.on-primary.@.value}` | #FFFFFF | Text on primary |
| `{color.on-surface.@.value}` | #1D1B20 | Default text |
| `{color.on-surface.variant.@.value}` | #4F556D | Muted text |
| `{color.surface.@.value}` | #FFFFFF | White surface |
| `{color.warning.@.value}` | #ffae00 | Gold/warning |
| `{color.error.@.value}` | #EF3F3F | Error/danger |
| `{color.transparent.@.value}` | transparent | Transparent |
| `{color.border.@.value}` | outline.variant | Border color |
| `{color.outline.variant.value}` | #E4E4E4 | Outline (no `@`) |

**INVALID references — these tokens do NOT exist, NEVER use them:**
- ❌ `{border.style.none.value}` — Use literal `"none"` instead
- ❌ `{border.radius.*.value}` — Use `{radius.*.value}` (no `border.` prefix)
- ❌ `{padding.*.value}` — Use `{space.*.value}` for padding values
- ❌ `{shadow.*.value}` — Use `{elevation.shadow.*.value}` or `{box-shadow.*.value}`

When the design value does NOT match any foundation token, use a literal value (e.g., `"#7C4DFFff"`, `"30px"`, `"18px"`, `"none"`). Use `ff` alpha suffix on hex colors for full opacity (e.g., `"#7C4DFFff"`).

## Per-Component Property Structure

**CRITICAL** — Property paths are NOT universal. Each component has its own structure derived from the WaveMaker foundation. Using the wrong path produces CSS variables the component doesn't read, causing silent failures.

### Property Structure Reference (from actual foundation source)

#### `btn` (button)
```json
"background": { "value": "#7C4DFFff", "type": "color" },
"color": { "value": "#FFFFFFff", "type": "color" },
"radius": { "value": "{radius.sm.value}", "type": "radius" },
"border": {
  "width": { "value": "{border.width.0.value}", "type": "border" },
  "style": { "value": "none", "type": "border" },
  "color": { "value": "{color.transparent.@.value}", "type": "color" }
},
"shadow": { "value": "none", "type": "radius" },
"padding": { "value": "{space.0.value} {space.6.value}", "type": "space" },
"height": { "value": "40px", "type": "space" },
"min-width": { "value": "40px", "type": "space" },
"font-size": { "value": "16px", "type": "font" },
"font-weight": { "value": "600", "type": "font" },
"text-transform": { "value": "none", "type": "radius" },
"icon": {
  "size": { "value": "{icon.size.md.value}", "type": "space" },
  "color": { "value": "#FFFFFFff", "type": "color" }
},
"gap": { "value": "{space.2.value}", "type": "space" }
```
- `background` is FLAT (not `background.color`)
- `radius` is a SIBLING of `border` (not `border.radius`)
- `shadow` (not `box-shadow`)
- `icon.size` and `icon.color` (nested under `icon`)

#### `container`
```json
"background": {
  "color": { "value": "#FFFFFFff", "type": "color" }
},
"border": {
  "style": { "value": "{border.style.solid.value}", "type": "border" },
  "width": { "value": "{border.width.1.value}", "type": "border" },
  "color": { "value": "#E8E8E8ff", "type": "color" },
  "radius": { "value": "{radius.pill.value}", "type": "radius" }
},
"box-shadow": { "value": "{elevation.shadow.none.value}", "type": "radius" },
"padding": { "value": "{space.4.value}", "type": "space" },
"opacity": { "value": "1", "type": "radius" }
```
- `background.color` NESTED
- `border.radius` INSIDE border
- `box-shadow` (not `shadow`)

#### `label`
```json
"color": { "value": "#1A1A1Aff", "type": "color" },
"font-size": { "value": "18px", "type": "font" },
"font-weight": { "value": "600", "type": "font" },
"font-family": { "value": "{body.medium.font-family.value}", "type": "font" },
"line-height": { "value": "22px", "type": "font" },
"letter-spacing": { "value": "{body.medium.letter-spacing.value}", "type": "font" },
"background-color": { "value": "none", "type": "color" },
"border": {
  "radius": { "value": "{border.width.0.value}", "type": "radius" },
  "width": { "value": "{border.width.0.value}", "type": "space" },
  "style": { "value": "{border.style.base.value}", "type": "radius" },
  "color": { "value": "{color.primary.@.value}", "type": "color" }
},
"padding": { "value": "{space.0.value}", "type": "space" }
```
- `background-color` FLAT KEY (not `background` or `background.color`)
- `border.radius` INSIDE border
- `padding` uses SHORTHAND (same as other components)
- `text.decoration` for underline/line-through/none (CSS variable: `--wm-label-text-decoration`)

#### `list`
```json
"background": {
  "color": { "value": "{color.transparent.@.value}", "type": "color" }
},
"border": {
  "style": { "value": "{border.style.base.value}", "type": "border" },
  "width": { "value": "{border.width.0.value}", "type": "border" },
  "color": { "value": "{color.transparent.@.value}", "type": "color" },
  "radius": { "value": "{radius.none.value}", "type": "radius" }
},
"padding": { "value": "{space.0.value}", "type": "space" }
```
- `background.color` NESTED (same as container)
- `border.radius` INSIDE border
- Row-level styling goes in a **separate `list-template` component** (NOT `listItem` sub-part)

#### `list-template`
```json
"background": {
  "color": { "value": "{color.surface.@.value}", "type": "color" }
},
"border": {
  "style": { "value": "{border.style.base.value}", "type": "border" },
  "width": { "value": "{border.width.0.value}", "type": "border" },
  "color": { "value": "{color.transparent.@.value}", "type": "color" },
  "radius": { "value": "{radius.sm.value}", "type": "radius" }
},
"box-shadow": { "value": "{elevation.shadow.1.value}", "type": "radius" },
"padding": { "value": "{space.1.value}", "type": "space" },
"min-height": { "value": "56px", "type": "space" }
```
- Separate token file: `list-template/list-template.json` (root key: `"list-template"`)
- Owns all row-level visual properties (background, padding, border-radius, shadow, min-height)
- `background.color` NESTED (same as container/list)
- `border.radius` INSIDE border
- `box-shadow` (same as container, NOT `shadow`)

#### `picture`
```json
"background": { "value": "{color.transparent.@.value}", "type": "color" },
"radius": { "value": "{radius.none.value}", "type": "radius" },
"border": {
  "color": { "value": "{color.border.@.value}", "type": "color" },
  "style": { "value": "{border.style.base.value}", "type": "border" },
  "width": { "value": "{border.width.0.value}", "type": "border" }
},
"padding": { "value": "{space.0.value}", "type": "space" }
```
- `background` is FLAT (like button)
- `radius` is a SIBLING of `border` (like button, NOT `border.radius`)

#### `icon`
```json
"color": { "value": "{color.on-background.@.value}", "type": "color" },
"font-size": { "value": "{icon.size.@.value}", "type": "font" },
"min-width": { "value": "{icon.size.@.value}", "type": "space" },
"height": { "value": "{icon.size.@.value}", "type": "space" }
```
- Icon size uses `font-size` (NOT `icon-size` or `icon.size`)
- No background property

#### `rating`
```json
"padding": { "value": "{space.2.value}", "type": "space" },
"opacity": { "value": "1", "type": "radius" },
"icon": {
  "color": { "value": "{color.on-surface.@.value}", "type": "color" },
  "size": { "value": "32px", "type": "space" }
},
"text": {
  "size": { "value": "32px", "type": "space" },
  "color": { "value": "{color.warning.@.value}", "type": "color" }
},
"states": {
  "active": {
    "icon": {
      "color": { "value": "{color.warning.@.value}", "type": "color" },
      "size": { "value": "32px", "type": "space" }
    }
  }
}
```
- **Unselected/inactive star color**: `icon.color` (default: dark `{color.on-surface.@.value}`)
- **Selected/active star color**: `states.active.icon.color` (default: gold `{color.warning.@.value}`)
- **Star size**: `icon.size` (both active and inactive)
- **Caption text color**: `text.color`
- ❌ **`activeStar.color` and `inactiveStar.color` DO NOT EXIST** — never use these
- To make inactive stars light gray (common pattern), override `icon.color`
- To change filled star color, override `states.active.icon.color`

### Quick Lookup: Which structure does each component use?

| Property | `btn` | `container` | `label` | `list` | `list-template` | `picture` | `icon` | `rating` |
|----------|-------|-------------|---------|--------|-----------------|-----------|--------|----------|
| bg color | `background` | `background.color` | `background-color` | `background.color` | `background.color` | `background` | — | — |
| radius | `radius` | `border.radius` | `border.radius` | `border.radius` | `border.radius` | `radius` | — | — |
| shadow | `shadow` | `box-shadow` | — | — | `box-shadow` | — | — | — |
| padding | shorthand | shorthand | shorthand | shorthand | shorthand | shorthand | — | shorthand |
| icon size | `icon.size` | — | — | — | — | — | `font-size` | `icon.size` |
| bg type | `color` | `color` | `color` | `color` | `color` | `color` | — | — |
| radius type | `radius` | `radius` | `radius` | `radius` | `radius` | `radius` | — | — |
| shadow type | `radius` | `radius` | — | — | `radius` | — | — | — |

### Common Properties (same across all components)

| Visual Property | Token Path | Example |
|----------------|------------|---------|
| Text / foreground color | `color` | `"color": { "value": "#1A1A1Aff", "type": "color" }` |
| Border color | `border.color` | `"border": { "color": { "value": "#E8E8E8ff", "type": "color" } }` |
| Border width | `border.width` | `"border": { "width": { "value": "{border.width.1.value}", "type": "border" } }` |
| Border style | `border.style` | `"border": { "style": { "value": "none", "type": "border" } }` |
| Font size | `font-size` | `"font-size": { "value": "16px", "type": "font" }` |
| Font weight | `font-weight` | `"font-weight": { "value": "600", "type": "font" }` |
| Font family | `font-family` | `"font-family": { "value": "Inter", "type": "font" }` |
| Line height | `line-height` | `"line-height": { "value": "24px", "type": "font" }` |
| Letter spacing | `letter-spacing` | `"letter-spacing": { "value": "0.5px", "type": "font" }` |
| Text transform | `text-transform` | `"text-transform": { "value": "none", "type": "radius" }` |
| Min width | `min-width` | `"min-width": { "value": "40px", "type": "space" }` |
| Height | `height` | `"height": { "value": "40px", "type": "space" }` |
| Gap | `gap` | `"gap": { "value": "{space.2.value}", "type": "space" }` |
| Opacity | `opacity` | `"opacity": { "value": "1", "type": "radius" }` |
| Cursor | `cursor` | `"cursor": { "value": "pointer", "type": "radius" }` |

### Key Differences from Old Format

| Old (WRONG) | New (CORRECT) | Change |
|-------------|---------------|--------|
| `{ "value": "#7C4DFF" }` (no type) | `{ "value": "#7C4DFFff", "type": "color" }` | Add `type`, add `ff` alpha |
| `"type": "shadow"` | `"type": "radius"` | Shadow uses `radius` type |
| `"type": "misc"` | `"type": "radius"` or `"type": "border"` | No `misc` type exists |
| `"border.style": { "type": "misc" }` | `"border.style": { "type": "border" }` | Border props use `border` type |
| `"16px"` (literal) | `"{space.4.value}"` (reference) | Prefer foundation refs |
| `"activeStar.color"` | `"states.active.icon.color"` | Rating uses states path |
| Universal `background` | Per-component (see table) | `btn`=flat, `container`=nested, `label`=`background-color` |
| Universal `radius` | Per-component (see table) | `btn`/`picture`=sibling, `container`/`list`/`label`=inside border |
| Universal `shadow` | Per-component (see table) | `btn`/`picture`=`shadow`, `container`=`box-shadow` |

## Nested Properties — Full Examples

### Border (groups color, width, style, and radius together)
```json
"border": {
  "style": { "value": "{border.style.solid.value}", "type": "border" },
  "width": { "value": "{border.width.1.value}", "type": "border" },
  "color": { "value": "#E8E8E8ff", "type": "color" },
  "radius": { "value": "{radius.pill.value}", "type": "radius" }
}
```

### Border (no border — full override for embedded widgets)
```json
"border": {
  "style": { "value": "none", "type": "border" },
  "width": { "value": "{border.width.0.value}", "type": "border" },
  "color": { "value": "{color.transparent.@.value}", "type": "color" },
  "radius": { "value": "{radius.none.value}", "type": "radius" }
}
```

## Shorthand Property Support

**`padding`, `margin`, `border.width`, and `border.radius` ALL support CSS shorthand values.** Use shorthand format — NEVER use longhand (per-side sub-properties like `padding.top`, `padding.left`, `border.width.top`, etc.).

Shorthand formats (same as CSS):
- **1 value** — all sides: `"16px"` or `"{space.4.value}"`
- **2 values** — vertical horizontal: `"4px 8px"` or `"{space.1.value} {space.2.value}"`
- **4 values** — top right bottom left: `"{border.width.0.value} {border.width.0.value} {border.width.1.value} {border.width.0.value}"` or `"{space.0.value} {space.0.value} {space.1.value} {space.0.value}"`

You can mix foundation token references and literal values in the same shorthand string.

### Padding — shorthand (all sides equal)
```json
"padding": { "value": "{space.4.value}", "type": "space" }
```

### Padding — shorthand (vertical/horizontal differ)
```json
"padding": { "value": "{space.1.value} {space.2.value}", "type": "space" }
```

### Padding — shorthand (all sides differ)
```json
"padding": { "value": "{space.2.value} {space.4.value} {space.2.value} {space.4.value}", "type": "space" }
```

### Border Width — shorthand (bottom-only border)
When the design shows a border on only ONE side (e.g., bottom border on a text label), use 4-value shorthand with `0px` for the sides without a border:
```json
"border": {
  "width": { "value": "{border.width.0.value} {border.width.0.value} {border.width.1.value} {border.width.0.value}", "type": "border" },
  "style": { "value": "{border.style.solid.value}", "type": "border" },
  "color": { "value": "{color.primary.@.value}", "type": "color" }
}
```
⚠️ **CRITICAL**: If the design shows a border on only one side, do NOT set `border.width` to `0` or `{border.width.0.value}`. That removes ALL borders. Use shorthand: `"{border.width.0.value} {border.width.0.value} {border.width.1.value} {border.width.0.value}"` (bottom only), `"{border.width.0.value} {border.width.0.value} {border.width.0.value} {border.width.1.value}"` (left only), `"{border.width.1.value} {border.width.0.value} {border.width.0.value} {border.width.0.value}"` (top only), `"{border.width.0.value} {border.width.1.value} {border.width.0.value} {border.width.0.value}"` (right only).

### Border Radius — shorthand (top corners only)
```json
"border": {
  "radius": { "value": "{radius.sm.value} {radius.sm.value} {radius.none.value} {radius.none.value}", "type": "radius" }
}
```

### Background (container/list — nested)
```json
"background": {
  "color": { "value": "#7C4DFFff", "type": "color" }
}
```

### Background (button/picture — flat)
```json
"background": { "value": "#7C4DFFff", "type": "color" }
```

### Background (label — unique key)
```json
"background-color": { "value": "#7C4DFFff", "type": "color" }
```

## States

Include only states visible in the design: disabled, hover, focus, pressed, active, selected, checked, error, loading.

## Variant Groups

Common groups: size (sm/md/lg), status (primary/secondary/destructive), density (compact/cozy), emphasis (subtle/strong).

## Widget Style Parts

Tokens target specific **parts** of a widget. Use dot notation for part-specific tokens:

| Widget | Parts | Token prefix examples |
|--------|-------|-----------------------|
| `btn` | root, text, icon | `background` (root), `color` (text), `icon.size` |
| `label` | root, text | `background-color`, `color`, `font-size` |
| `cards` | root, title, subheading, content, footer | `title.color`, `title.font-size`, `footer.background.color` |
| `list` | root | `background.color`, `padding`, `border.radius` |
| `list-template` | root | `background.color`, `padding`, `border.radius`, `min-height` |
| `tabs` | root, tabItem, activeTabItem | `tabItem.color`, `activeTabItem.border.color` |
| `accordion` | root, paneHeader, paneContent | `paneHeader.background.color`, `paneHeader.color` |
| `panel` | root, header, content, footer | `header.background.color`, `header.color` |
| `form-control` | root, label, input | `label.color`, `input.border.color` |
| `select` | root, text, dropdown, arrow-button, modal-content, modal-text, check | `text.color`, `arrow-button.background-color`, `modal-content.background-color` |
| `checkbox` | root, checkmark, label | `checkmark.color`, `checkmark.border.color` |
| `radioset` | root, radio, label | `radio.color`, `radio.border.color` |
| `toggle` | root, track, thumb | `track.background.color`, `thumb.background.color` |
| `rating` | root, icon (inactive stars), states.active.icon (filled stars), text (caption) | `icon.color` (inactive), `states.active.icon.color` (filled), `icon.size` |
| `search` | root, input, icon | `input.background.color`, `icon.color` |
| `chips` | root, item (chip pill), item.border, item.icon, list (chip container), states.active (selected: background-color, color, item.border.color) | `item.border.radius.@`, `item.padding`, `item.font-size`, `states.active.background-color`, `states.active.color`, `states.active.item.border.color` |
| `progress-bar` | root, track, fill | `track.background.color`, `fill.background.color` |
| `progress-circle` | root, track, fill, text | `fill.color`, `text.font-size` |
| `spinner` | root, icon | `icon.color`, `icon-size` |
| `message` | root, text, icon | `background.color`, `text.color`, `icon.color` |
| `modal-dialog` | root, header, content, actions | `header.background.color`, `content.padding` |

**Part token syntax in JSON:**
```json
{
  "title": {
    "color": { "value": "#212121ff", "type": "color" },
    "font-size": { "value": "18px", "type": "font" }
  },
  "footer": {
    "background": {
      "color": { "value": "#f5f5f5ff", "type": "color" }
    }
  }
}
```

## Complete Example — Full Appearance

```json
{
  "container": {
    "appearances": {
      "pill-row": {
        "mapping": {
          "background": {
            "color": { "value": "#FFFFFFff", "type": "color" }
          },
          "border": {
            "style": { "value": "{border.style.solid.value}", "type": "border" },
            "width": { "value": "{border.width.1.value}", "type": "border" },
            "color": { "value": "#E8E8E8ff", "type": "color" },
            "radius": { "value": "{radius.pill.value}", "type": "radius" }
          },
          "padding": { "value": "14px 20px", "type": "space" }
        }
      }
    }
  }
}
```

```json
{
  "btn": {
    "appearances": {
      "circle-accent": {
        "mapping": {
          "background": { "value": "#7C4DFFff", "type": "color" },
          "color": { "value": "#FFFFFFff", "type": "color" },
          "radius": { "value": "{radius.circle.value}", "type": "radius" },
          "border": {
            "width": { "value": "{border.width.0.value}", "type": "border" },
            "style": { "value": "none", "type": "border" },
            "color": { "value": "{color.transparent.@.value}", "type": "color" }
          },
          "height": { "value": "36px", "type": "space" },
          "min-width": { "value": "36px", "type": "space" },
          "icon": {
            "size": { "value": "14px", "type": "space" }
          },
          "padding": { "value": "{space.0.value}", "type": "space" }
        }
      }
    }
  }
}
```

## Widget Default Overrides Checklist

Many widgets have built-in visual defaults from their `*.styles.ts` files that render even without tokens. When generating tokens, you MUST explicitly override these defaults if the design differs. Failing to override them is the #1 cause of visual mismatch.

| Widget | Dangerous Default | When to Override | Override Token |
|--------|------------------|-----------------|----------------|
| `select` | **minWidth: 160px** | Inline/embedded selects that should shrink to content | `min-width: "0px"` |
| `select` | padding: 12px, borderWidth: 1px, borderRadius: 6px | Select inside a styled container (pill row, card) | Full inline select override template (see below) |
| `btn` | **textTransform: capitalize** | Design shows lowercase or UPPERCASE text | `text-transform: "none"` or `"uppercase"` |
| `btn` | padding: 12px/24px, minHeight: 40px | Icon-only buttons or compact buttons | `padding: "0px"`, `height`, `min-width` |
| `btn` | borderRadius: 32px | Square or less-rounded buttons | `radius: "Npx"` |
| `rating` | **icon.size: 32px** | Small inline star ratings | `icon.size: "16px"` |
| `rating` | active star color: gold (`{color.warning.@.value}`) | Design uses a non-gold filled star color | `states.active.icon.color: "#hexcolor"` |
| `list-template` | **boxShadow: subtle elevation** | Flat list rows without shadow | `box-shadow: "{elevation.shadow.none.value}"` (in `list-template` token) |
| `list-template` | borderRadius: 6px | Sharp-cornered list rows | `border.radius: "{radius.none.value}"` (in `list-template` token) |
| `list-template` | minHeight: 56px | Compact list rows | `min-height: "Npx"` (in `list-template` token) |
| `chips` | chip.borderRadius: 8px, chip.minWidth: 80px, chip.elevation: 1 | Custom-sized/flat chips | `item.border.radius.@`, `item.min-width`, `shadow` |
| `chips` | active bg: secondary.container, active color: on-surface.variant | Selected chip with custom colors (dark bg, white text) | `states.active.background-color`, `states.active.color`, `states.active.item.border.color` |
| `search` | borderRadius: 28px, text.minHeight: 56px | Non-pill or compact search bars | `border.radius`, `height` |
| `picture` | width: 270px | Any picture that should fill parent | Always set explicit `width` prop |
| `progress-bar` | progressBar.height: 4px | Thicker progress bars | `fill.height: "Npx"` |
| `carousel` | slide.transform: scale(0.8) | Full-size flat slides | Override slide transform tokens |
| `card` | width: 100% | Fixed-width cards | Override root width |

### CRITICAL: Inline Select Complete Override Template

When a `wm-select` is embedded inside a styled container (like a pill selector row), always generate ALL of these tokens to fully neutralize the select's defaults:

```json
{
  "min-width": { "value": "{space.0.value}", "type": "space" },
  "background": {
    "color": { "value": "{color.transparent.@.value}", "type": "color" }
  },
  "border": {
    "width": { "value": "{border.width.0.value}", "type": "border" },
    "style": { "value": "none", "type": "border" },
    "color": { "value": "{color.transparent.@.value}", "type": "color" },
    "radius": { "value": "{radius.none.value}", "type": "radius" }
  },
  "padding": { "value": "{space.0.value}", "type": "space" },
  "arrow-button": {
    "background-color": { "value": "{color.transparent.@.value}", "type": "color" },
    "padding": { "value": "{space.0.value}", "type": "space" },
    "border-width": { "value": "{border.width.0.value}", "type": "border" },
    "border-style": { "value": "none", "type": "border" },
    "border-color": { "value": "{color.transparent.@.value}", "type": "color" }
  }
}
```

## Rules

- Every leaf token has `value` AND `type` keys
- `type` must be one of: `color`, `space`, `font`, `radius`, `border` (no `shadow`, no `misc`)
- Values are either literal CSS values or foundation references (`{token.path.value}`)
- Prefer foundation token references when the value matches a foundation token
- Use 8-digit hex colors with `ff` alpha suffix for full opacity (e.g., `"#7C4DFFff"`)
- `background` and `radius` paths **depend on the component** — use the per-component table above. `btn`/`picture`: flat `background`, sibling `radius`. `container`/`list`: nested `background.color`, nested `border.radius`. `label`: `background-color`. NEVER assume one rule applies everywhere.
- `shadow` is `box-shadow` for container/list, `shadow` for btn/picture
- No meta, no selectors — only appearances
- No linear gradients
- Use px for sizes, CSS keywords where evident (none, solid, pointer)
- Appearance names should be descriptive (filled, outlined, ghost) — not "1", "2"
- Button component name is `btn`, not button
- When a design has sub-part styling (e.g., card title color differs from body), use part-prefixed tokens
- Root-level tokens (no prefix) apply to the widget's root/container part
- **Always check the Widget Default Overrides Checklist above** before writing tokens
- **Use shorthand for `padding`, `margin`, `border.width`, and `border.radius`** — NEVER use longhand sub-properties (`padding.top`, `padding.left`, etc.). Use CSS shorthand: 1 value (all sides), 2 values (vertical horizontal), or 4 values (top right bottom left). For single-side borders, use `"{border.width.0.value} {border.width.0.value} {border.width.1.value} {border.width.0.value}"` — NOT `border.width: 0`.

## Common Token Mistakes

| Wrong | Right | Why |
|-------|-------|-----|
| `{ "value": "#FF0000" }` (no type) | `{ "value": "#FF0000ff", "type": "color" }` | Need `type`; add `ff` alpha |
| `"type": "shadow"` | `"type": "radius"` | No shadow type; use radius |
| `"type": "misc"` | `"type": "radius"` or `"border"` | No misc type exists |
| `"background": { "value": "#7C4DFF" }` (for container) | `"background": { "color": { "value": "#7C4DFFff", "type": "color" } }` | Container nests under `.color` |
| `"radius": { "value": "30px" }` (for container) | `"border": { "radius": { "value": "30px", "type": "radius" } }` | Container nests radius in border |
| `"shadow": { "value": "..." }` (for container) | `"box-shadow": { "value": "...", "type": "radius" }` | Container uses `box-shadow` |
| `"activeStar.color"` | `"states": { "active": { "icon": { "color": ... } } }` | Rating uses states path |
| Root key `"button"` | Root key `"btn"` | Buttons use `btn` prefix |
| `{ "btn": { "x": { "mapping": ... } } }` | `{ "btn": { "appearances": { "x": { "mapping": ... } } } }` | Missing `appearances` level |
| `"border.color": { "value": "..." }` | `"border": { "color": { "value": "..." } }` | Must be nested object |
| `"border": { "width": { "value": "{border.width.0.value}" } }` (design has bottom-only border) | `"border": { "width": { "value": "{border.width.0.value} {border.width.0.value} {border.width.1.value} {border.width.0.value}" } }` | `0` removes ALL borders; use shorthand for single-side borders |
| `"padding": { "top": {...}, "bottom": {...}, "left": {...}, "right": {...} }` | `"padding": { "value": "14px 20px", "type": "space" }` | Longhand padding removed; use shorthand (1, 2, or 4 values) |
| `"border": { "radius": { "value": "{radius.none.value}" } }` (design has top-only rounding) | `"border": { "radius": { "value": "{radius.sm.value} {radius.sm.value} 0px 0px" } }` | Use shorthand for per-corner radius |
