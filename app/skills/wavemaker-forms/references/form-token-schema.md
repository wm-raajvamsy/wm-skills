# Form Token Schema

Property structure reference for the two form token files, derived from the canonical WaveMaker Foundation CSS source. Follow this exactly — wrong property paths or types produce CSS variables the component never reads.

## MANDATORY: Global Token First — Static Value Last

**Every token value MUST use a global foundation token reference when one exists.** Static/literal values are the LAST RESORT, used ONLY when no matching global token exists (e.g., custom hex colors, non-standard sizes outside the scale).

**Before writing ANY value**, check these scales:
- `transparent` → `{color.transparent.@.value}` (NEVER literal `"transparent"`)
- `solid` → `{border.style.solid.value}` or `{border.style.base.value}` (NEVER literal `"solid"`)
- `none` (border style) → literal `"none"` (OK — `{border.style.none.value}` does NOT exist)
- `0px` → `{space.0.value}` or `{border.width.0.value}` depending on context
- `1px` border → `{border.width.1.value}`, `2px` → `{border.width.2.value}`
- Spacing: `4px`→`{space.1.value}`, `8px`→`{space.2.value}`, `12px`→`{space.3.value}`, `16px`→`{space.4.value}`, etc.
- Radius: `4px`→`{radius.xs.value}`, `8px`→`{radius.sm.value}`, `12px`→`{radius.md.value}`, etc.
- Colors: check `{color.primary.@.value}`, `{color.error.@.value}`, `{color.on-surface.@.value}`, `{color.outline.variant.value}`, etc.
- Font size: `12px`→`{body.small.font-size.value}`, `14px`→`{body.medium.font-size.value}`, `16px`→`{body.large.font-size.value}`
- Font weight: `{font.weight.400.value}`, `{font.weight.500.value}`, `{font.weight.600.value}`, `{font.weight.700.value}`

Use literal values ONLY when no foundation token matches (custom hex colors, non-standard sizes).

**Shorthand support**: `padding`, `border.width`, and `border.radius` support CSS shorthand values (1, 2, or 4 values). For single-side borders use `"{border.width.0.value} {border.width.0.value} {border.width.1.value} {border.width.0.value}"` (bottom only). NEVER use longhand sub-properties like `padding.top`, `padding.left`.

---

## How form-controls tokens reach every input widget

Each input widget component (`text`, `number`, `textarea`, `select`, `currency`, `datetime`, `search`) reads the `app-input` style from the theme at render time and merges it into its own styles. The `form-controls/form-controls.json` token file targets exactly this `app-input` style slot — that is what `meta.mapping.selector.mobile: ".app-input"` means in the canonical source.

**Consequence: ONE `form-controls.json` file styles ALL form input widgets simultaneously.** You never need per-widget token files (`text/text.json`, `number/number.json`, `select/select.json`) to style inputs inside a `<wm-form>`. Those per-widget files only apply to standalone widgets used outside forms.

`checkbox`, `radioset`, and `toggle` do not use the `app-input` slot — they are not text-input-chrome widgets. Their styling is handled by their own component token files if needed.

---

## `form-wrapper/form-wrapper.json` — root key `"form"`

Controls the form shell: outer container, header (title + subtitle), body (field area), footer (action area).

**Override mechanism: `appearances`.** The `<wm-form>` takes a `variant` attribute. Write only the properties that differ from defaults inside `appearances["variant-name"].mapping`. Never write `meta` — that is internal to the canonical file.

### Property structure (inside `appearances["name"].mapping`)

```json
"background": { "value": "...", "type": "color" },
"padding": { "value": "...", "type": "space" },
"border": {
  "radius": { "value": "...", "type": "radius" },
  "width":  { "value": "...", "type": "space" },
  "style":  { "value": "...", "type": "radius" },
  "color":  { "value": "...", "type": "color" }
},
"header": {
  "background": { "value": "...", "type": "color" },
  "padding": {
    "vertical":   { "value": "...", "type": "space" },
    "horizontal": { "value": "...", "type": "space" }
  },
  "border": {
    "color":  { "value": "...", "type": "color" },
    "radius": { "value": "...", "type": "radius" },
    "style":  { "value": "...", "type": "radius" },
    "width":  { "value": "...", "type": "space" }
  },
  "title": {
    "color": { "value": "...", "type": "color" },
    "font": {
      "size":   { "value": "...", "type": "font" },
      "weight": { "value": "...", "type": "font" },
      "family": { "value": "...", "type": "font" }
    },
    "margin": {
      "vertical":   { "value": "...", "type": "space" },
      "horizontal": { "value": "...", "type": "space" }
    }
  },
  "sub-title": {
    "color": { "value": "...", "type": "color" },
    "font": {
      "size":   { "value": "...", "type": "font" },
      "weight": { "value": "...", "type": "font" },
      "family": { "value": "...", "type": "font" }
    },
    "margin": {
      "vertical":   { "value": "...", "type": "space" },
      "horizontal": { "value": "...", "type": "space" }
    }
  }
},
"body": {
  "background": { "value": "...", "type": "color" },
  "padding": {
    "vertical":   { "value": "...", "type": "space" },
    "horizontal": { "value": "...", "type": "space" }
  },
  "border": {
    "color":  { "value": "...", "type": "color" },
    "radius": { "value": "...", "type": "radius" },
    "style":  { "value": "...", "type": "radius" },
    "width":  { "value": "...", "type": "space" }
  }
},
"footer": {
  "background": { "value": "...", "type": "color" },
  "padding": {
    "vertical":   { "value": "...", "type": "space" },
    "horizontal": { "value": "...", "type": "space" }
  },
  "border": {
    "color":  { "value": "...", "type": "color" },
    "radius": { "value": "...", "type": "radius" },
    "style":  { "value": "...", "type": "radius" },
    "width":  { "value": "...", "type": "space" }
  }
}
```

**Key rules:**
- `background` is a FLAT value (not `background.color`) — same for `header.background`, `body.background`, `footer.background`
- `border.radius` is INSIDE `border` (same as container)
- `border.width` uses `"type": "space"` (not `"border"`)
- `border.style` uses `"type": "radius"` (not `"border"`)
- padding inside header/body/footer splits into `vertical` / `horizontal` (never shorthand)

**Foundation defaults (only override when the design differs):**

| Property | Default |
|---|---|
| `background` | `{color.outline.variant.value}` |
| `padding` | `{space.3.value}` |
| `border.radius` | `{radius.sm.value}` |
| `border.color` | `{color.transparent.@.value}` |
| `header.background` | `{color.transparent.@.value}` |
| `header.title.color` | `{color.on-surface.@.value}` |
| `header.title.font.size` | `{h4.font-size.value}` |
| `header.title.font.weight` | `{font.weight.700.value}` |
| `header.sub-title.color` | `{color.on-surface.variant.@.value}` |
| `header.sub-title.font.size` | `{h6.font-size.value}` |
| `body.background` | `{color.transparent.@.value}` |
| `footer.background` | `{color.transparent.@.value}` |

### Complete example

```json
{
  "form": {
    "appearances": {
      "login": {
        "mapping": {
          "background": { "value": "{color.transparent.@.value}", "type": "color" },
          "padding": { "value": "{space.0.value}", "type": "space" },
          "border": {
            "width": { "value": "{border.width.0.value}", "type": "space" },
            "style": { "value": "none", "type": "radius" },
            "color": { "value": "{color.transparent.@.value}", "type": "color" },
            "radius": { "value": "{radius.none.value}", "type": "radius" }
          },
          "header": {
            "background": { "value": "{color.transparent.@.value}", "type": "color" },
            "padding": {
              "vertical":   { "value": "{space.0.value}", "type": "space" },
              "horizontal": { "value": "{space.0.value}", "type": "space" }
            }
          },
          "body": {
            "background": { "value": "{color.transparent.@.value}", "type": "color" },
            "padding": {
              "vertical":   { "value": "{space.0.value}", "type": "space" },
              "horizontal": { "value": "{space.0.value}", "type": "space" }
            }
          },
          "footer": {
            "background": { "value": "{color.transparent.@.value}", "type": "color" },
            "padding": {
              "vertical":   { "value": "{space.4.value}", "type": "space" },
              "horizontal": { "value": "{space.0.value}", "type": "space" }
            }
          }
        }
      }
    }
  }
}
```

**Matching markup:**
```xml
<wm-form name="loginForm" class="form-login" variant="login"
  captionposition="top" messagelayout="Inline"
  on-beforesubmit="onLogin($event, widget, $data)">

  <wm-form-field name="username" displayname="Username"
    widget="text" required="true" placeholder="Enter username">
  </wm-form-field>

  <wm-form-field name="password" displayname="Password"
    widget="password" required="true" placeholder="Enter password">
  </wm-form-field>

  <wm-form-action name="login_action" display-name="LOGIN"
    type="submit" update-mode="true">
  </wm-form-action>
</wm-form>
```

---

## `form-controls/form-controls.json` — root key `"form-controls"`

Controls every input widget (text, number, textarea, select, checkbox, radioset, toggle) and its label, placeholder, and focus/disabled states. Applied via the `.app-input` CSS class and its state variants.

**Override mechanism: base `mapping` + optional `appearances`.** `<wm-form-field>` takes a `variant` attribute. Uniform styling (all fields look the same) goes in the base `mapping`. When fields need distinct per-variant styling (e.g. a bordered email field vs a plain text field), add entries under `appearances["variant-name"].mapping` — the variant's mapping merges on top of the base mapping for fields carrying that variant. Never write `meta` — that is internal to the canonical file.

### Property structure (inside `mapping`)

```json
"opacity":    { "value": "...", "type": "radius" },
"min-height": { "value": "...", "type": "space" },
"min-width":  { "value": "...", "type": "space" },
"padding":    { "value": "...", "type": "space" },
"font": {
  "size":   { "value": "...", "type": "font" },
  "weight": { "value": "...", "type": "font" },
  "family": { "value": "...", "type": "font" }
},
"border": {
  "color":  { "value": "...", "type": "color" },
  "radius": { "value": "...", "type": "radius" },
  "style":  { "value": "...", "type": "style" },
  "width":  { "value": "...", "type": "space" }
},
"background": { "value": "...", "type": "color" },
"color":      { "value": "...", "type": "color" },
"placeholder": {
  "color": { "value": "...", "type": "color" }
},
"label": {
  "color":      { "value": "...", "type": "color" },
  "background": { "value": "...", "type": "color" },
  "font": {
    "size":   { "value": "...", "type": "font" },
    "weight": { "value": "...", "type": "font" },
    "family": { "value": "...", "type": "font" }
  },
  "margin": {
    "vertical":   { "value": "...", "type": "space" },
    "horizontal": { "value": "...", "type": "space" }
  }
},
"floating": {
  "color":   { "value": "...", "type": "color" },
  "font": {
    "size":   { "value": "...", "type": "font" },
    "weight": { "value": "...", "type": "font" },
    "family": { "value": "...", "type": "font" }
  },
  "top":     { "value": "...", "type": "space" },
  "left":    { "value": "...", "type": "space" },
  "padding": { "value": "...", "type": "space" }
},
"states": {
  "focused": {
    "border": {
      "color": { "value": "...", "type": "color" },
      "width": { "value": "...", "type": "space" }
    },
    "background": { "value": "...", "type": "color" },
    "color":      { "value": "...", "type": "color" },
    "floating": {
      "color": { "value": "...", "type": "color" },
      "font": {
        "size":   { "value": "...", "type": "font" },
        "weight": { "value": "...", "type": "font" },
        "family": { "value": "...", "type": "font" }
      },
      "top":     { "value": "...", "type": "space" },
      "left":    { "value": "...", "type": "space" },
      "padding": { "value": "...", "type": "space" }
    }
  },
  "disabled": {
    "border": {
      "color": { "value": "...", "type": "color" },
      "width": { "value": "...", "type": "space" }
    },
    "background": { "value": "...", "type": "color" },
    "color":      { "value": "...", "type": "color" },
    "opacity":    { "value": "...", "type": "radius" }
  },
  "error": {
    "border": {
      "color": { "value": "...", "type": "color" },
      "width": { "value": "...", "type": "space" }
    },
    "color": { "value": "...", "type": "color" }
  }
}
```

**Key rules:**
- `background` is FLAT (not `background.color`) — same for `label.background`
- `border.radius` is INSIDE `border`
- `border.width` uses `"type": "space"` (not `"border"`)
- `border.style` uses `"type": "style"` (unique to this component)
- `opacity` uses `"type": "radius"` (catch-all for non-standard CSS props)
- `label.margin` splits into `vertical` / `horizontal`
- `floating` is only relevant when `captionposition="floating"` — omit if not used
- `states.error` is NOT used in base `mapping` — error tokens always go under `appearances["error"].mapping` in `border.color` and `color`. Do NOT emit `variant="error"` on any `wm-form-field` in markup; the form skill has no explicit error state UI

**Foundation defaults (only override when the design differs):**

| Property | Default |
|---|---|
| `min-height` | `48px` |
| `min-width` | `160px` |
| `padding` | `{space.2.value}` |
| `font.size` | `{body.large.font-size.value}` |
| `border.color` | `{color.outline.@.value}` |
| `border.radius` | `{radius.sm.value}` |
| `border.width` | `{border.width.1.value}` |
| `background` | `{color.outline.variant.value}` |
| `color` | `{color.black.@.value}` |
| `placeholder.color` | `{color.on-surface.@.value}` |
| `label.color` | `{color.on-surface.@.value}` |
| `label.font.size` | `{label.large.font-size.value}` |
| `states.focused.border.color` | `{color.primary.@.value}` |
| `states.disabled.background` | `{color.surface.dim.@.value}` |
| `states.disabled.opacity` | `0.67` |

### Complete example

```json
{
  "form-controls": {
    "mapping": {
      "border": {
        "color":  { "value": "#3D1F8Cff", "type": "color" },
        "radius": { "value": "{radius.md.value}", "type": "radius" },
        "style":  { "value": "{border.style.base.value}", "type": "style" },
        "width":  { "value": "{border.width.1.value}", "type": "space" }
      },
      "background": { "value": "#FFFFFFff", "type": "color" },
      "color":      { "value": "#1A1A2Eff", "type": "color" },
      "placeholder": {
        "color": { "value": "{color.on-surface.variant.@.value}", "type": "color" }
      },
      "label": {
        "color": { "value": "#3D1F8Cff", "type": "color" }
      },
      "states": {
        "focused": {
          "border": {
            "color": { "value": "#6A3FB5ff", "type": "color" },
            "width": { "value": "{border.width.2.value}", "type": "space" }
          },
          "background": { "value": "#F9F5FFff", "type": "color" }
        }
      }
    },
    "appearances": {
      "error": {
        "mapping": {
          "border": {
            "color": { "value": "#D32F2Fff", "type": "color" }
          },
          "color": { "value": "#D32F2Fff", "type": "color" }
        }
      }
    }
  }
}
```

### Common Token Mistakes for Form Files

| Wrong | Right | Why |
|---|---|---|
| `{ "form-wrapper": { ... } }` | `{ "form": { ... } }` | Root key is `"form"`, not the filename |
| `"background": { "color": { "value": "..." } }` | `"background": { "value": "...", "type": "color" }` | `background` is flat in both form files (not nested like container) |
| `"border.width": { "type": "border" }` | `"border.width": { "type": "space" }` | Width uses `"space"` type in form files |
| `"border.style": { "type": "border" }` | `"border.style": { "type": "style" }` for form-controls, `"type": "radius"` for form-wrapper | Different across the two files |
| Putting error tokens in base `mapping.states.error` | Put them under `appearances["error"].mapping` with `border.color` and `color` | Form skill has no error state UI; error tokens are a variant, never in base mapping. Never add `variant="error"` to markup. |
| Including `meta` in output | Omit `meta` entirely | Meta is internal to the canonical foundation file |
| `"padding": { "top": ..., "left": ... }` in header/body/footer | `"padding": { "vertical": ..., "horizontal": ... }` | Form uses vertical/horizontal split, not TRBL |
