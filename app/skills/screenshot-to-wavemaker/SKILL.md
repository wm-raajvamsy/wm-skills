---
name: screenshot-to-wavemaker
description: >
  Generate WaveMaker markup, design tokens, and variable JSON from a screenshot or image.
  This is the all-in-one skill for converting any UI screenshot into a complete WaveMaker page.
  No Figma MCP required — works directly from images pasted or attached in the conversation.
  Trigger when the user pastes/attaches a screenshot and says "generate WaveMaker", "convert to WM",
  "create WaveMaker page from this image", "generate markup and tokens from this screenshot",
  "screenshot to WaveMaker", "image to WM", or any variation involving a screenshot/image and
  WaveMaker/WM output. Also trigger when the user attaches an image and asks to "generate markup",
  "create tokens", "generate components". This skill does NOT require Figma MCP.
---

# Screenshot to WaveMaker — All-in-One Generator

Convert a screenshot or UI image into a complete WaveMaker page: **markup + design tokens + variables**, all in one pass.

## Workflow

### Phase 1: Analyze Screenshot

Visually parse the screenshot image. NO Figma MCP calls — the image IS the design source.

Identify:
- **Layout**: column/row structure, nesting, spacing between sections
- **Spacing intent**: For EVERY row with 2+ children — fixed gap (grouped) or edge-to-edge (space-between)? Use Container Layout Algorithm Step 2. **Edge-to-edge test**: if two children together visually span ≥80% of the container width, they are at opposite ends → `gap="auto"`. Do NOT measure the pixel space between them and use it as a numeric gap.
- **Typography**: font sizes, weights, colors for each text element
- **Colors**: backgrounds, borders, accent colors, text colors — extract exact hex values
- **Dimensions**: Use Visual Size Estimation below (375px viewport reference)
- **Icons**: icon type (heart, chevron, plus, star, etc.) → `fa fa-*` or confirmed `wi wi-*`
- **Widgets**: map to correct WM widget (see widget mapping table)
- **Data patterns**: lists, repeated items, selects, ratings → variables needed
- **Small details**: dots, badges, shadows, separators, indicator circles
- **Backgrounds**: non-white sections MUST get `background.color` tokens. Frequently missed on promo banners, colored cards.
- **Overlay text**: text ON TOP of images → relative/absolute container pattern (see `container-system.md` Pattern 13)
- **Full-bleed**: edge-to-edge hero → `wm-page-content padding="0px"` + per-section padding
- **Dark pages**: dark background → custom container tab bar (NOT `wm-mobile-tabbar`)

#### ⚠️ Form Pattern Detection (MANDATORY — Run Before Widget Mapping)

Before mapping individual widgets, scan the ENTIRE screen for form patterns. **This check runs FIRST — before you decompose anything into containers.**

**A form exists when:**
- 1 or more input fields (text, select, date, toggle, number, phone, email, password) appear on screen
- AND a submit-like button follows: Continue, Save, Submit, Sign in, Log in, Send, Apply, Next, Pay, Done, Register, Sign up, Create account, Update, Confirm

**If detected → READ the `wavemaker-forms` skill (`~/.claude/skills/wavemaker-forms/SKILL.md`) IMMEDIATELY, then use `wm-form` + `wm-form-field` + `wm-form-action`. NEVER decompose form inputs into loose containers + bare input widgets.**

**Common form patterns the AI often MISSES:**

| Screen Pattern | Why It's a Form |
|---|---|
| Login: phone/email field + "Continue" / "Sign in" button | Input + submit = form, even with just 1 field |
| Registration: name, email, password + "Sign up" button | Multiple inputs + submit = form |
| Phone entry: country selector + phone number + "Continue" | Select + text + submit = form |
| Settings: toggles, selects, inputs + "Save" button | Input widgets + save = form |
| Checkout: payment fields + "Pay" / "Place order" button | Input + submit = form |
| Search filters: multiple filters + "Apply" button | Input widgets + apply = form |
| Profile edit: inputs + "Update" / "Save" button | Input + submit = form |
| Invite/code entry: single text field + "Submit" / "Next" | Even 1 field + submit = form |

**Decision rule**: ≥1 input widget + ≥1 submit-like button = `wm-form`. Period.

**Hybrid screens (form + non-form siblings):** Many screens mix a form with non-form elements (social login buttons, "or" dividers, promotional content). The `wm-form` wraps ONLY the input fields + submit button. Everything else goes OUTSIDE the form as sibling containers within the page layout.

#### Visual Size Estimation

Assume **375px viewport**, **343px content area** (16px padding each side). Estimate sizes as proportions of content width. When uncertain, **choose the smaller token**.

| Element | Typical Size | Token |
|---|---|---|
| Toolbar icon button | 32px | `{space.8.value}` |
| Icon inside button | 18-20px | `{icon.size.sm.value}` |
| Compact action button (+/-) | 28-32px | `{space.7-8.value}` |
| Card/tile padding | 12-16px | `{space.3-4.value}` |
| Section gap | 16-20px | `gap="16"` or `gap="20"` |
| Related items gap | 4-8px | `gap="4"` or `gap="8"` |
| Bottom bar height | 48-52px | `{space.12.value}` |
| Star rating icon (inline) | 12-16px | `{icon.size.xs.value}` |

### Phase 2: Generate Markup

Map each visual element to the correct WaveMaker widget. Read ONLY the references relevant to the design:
- `references/foundation-tokens.md` — **Global tokens, built-in appearances** (READ THIS ALWAYS)
- `references/container-system.md` — Container auto-layout (7 mandatory + optional attributes, all 9 alignments, fill/hug behavior, scrollable/wrapping patterns)
- `references/widget-templates.md` — Widget property templates (all current props including toggle icons, chips selectionmode, search showclear, popover draghandle, picture aspectratio)
- `references/widget-defaults.md` — **Widget defaults, quirks, children** (READ THIS ALWAYS) — includes list direction=row/column with gap, carousel interval in seconds, bottomsheet ratio 0.3, toggle animation, label markdown
- `references/styling-system.md` — **NO inline styles, tokens only** (READ THIS ALWAYS)
- `references/components-list.md` — Full component list by category
- `references/layout-rules.md` — Layout rules, icon classes
- `references/markup-examples.md` — Real-world page examples
- `references/interaction-patterns.md` — Events, data binding, lists
- `references/advanced-widgets.md` — Dialogs, tabs, accordion, navbar, card, carousel

#### Widget Mapping Table

| Visual Element | WM Widget | NOT this |
|---|---|---|
| **ANY input widget(s) + a submit/action button** (Continue, Save, Submit, Sign in, Log in, Send, Next, Pay, Apply — even just 1 field!) | `wm-form` + `wm-form-field` + `wm-form-action` | **NEVER** place input widgets (`wm-text`, `wm-select`, `wm-number`, `wm-date`, `wm-toggle`) as loose elements outside a form when a submit button exists nearby. A "Continue" or "Sign in" button IS a submit button. **READ `wavemaker-forms` skill.** Non-form elements (social buttons, "or" dividers) go OUTSIDE the form as siblings. |
| Horizontal text pills / filters / categories | `wm-chips` | Not `wm-list` + `wm-button` |
| Repeated items / scrollable list / horizontal thumbnails / any repeated visual pattern (3+ similar elements) | `wm-list` + `wm-listtemplate` | **NEVER manually repeat containers, pictures, or buttons for similar items.** ANY row of similar items (thumbnails, avatars, cards, images, story circles) MUST use `wm-list` with a variable. Use `direction="row"` for horizontal, `direction="column"` for vertical. |
| Card with image/title/actions | `wm-card` + `wm-card-content` + `wm-card-footer` | Not a styled container |
| Tab navigation / tabbed content | `wm-tabs` + `wm-tabpane` | Not buttons styled as tabs |
| Collapsible sections / FAQ | `wm-accordion` + `wm-accordionpane` | Not containers with show/hide |
| Multi-step form / wizard | `wm-wizard` + `wm-wizardstep` | Not manual step containers |
| Dropdown / selector (any style) | `wm-select` | Use `wm-select` for all dropdown/selector patterns — style via design tokens |
| Text + chevron (location, filter, sort) | `wm-select` | Any label with a down-chevron/arrow = selector. NEVER use label+icon decomposition |
| Search bar | `wm-search` | Not a text input with icon |
| Star rating | `wm-rating` | Not icons styled as stars |
| Toggle / switch | `wm-toggle` or `wm-switch` | Not a styled checkbox |
| Date picker | `wm-date` | Not a text input |
| Slider / range | `wm-slider` | Not a progress bar |
| Progress bar | `wm-progress-bar` | Not a colored container |
| Circular progress | `wm-progress-circle` | Not an icon/svg |
| Alert / notification banner | `wm-message` | Not a styled label |
| Bottom sheet | `wm-bottomsheet` | Not a positioned container |
| Modal / popup dialog | `wm-dialog` + content + actions | Not a container overlay |
| App header / top bar | `wm-mobile-navbar` | Not a container row |
| Bottom tab bar (light-themed page) | `wm-mobile-tabbar` (placed outside `<wm-content>`, inside `<wm-page>`) | Not a plain container without fixed positioning |
| Bottom tab bar (dark-themed page) | Custom `wm-container` tab bar (inside `wm-page-content` with `position="fixed" positionvalue="auto auto 0px auto"`) styled via dark tokens | **NEVER use `wm-mobile-tabbar` on dark pages** — its colors come from theme variables that default to light and CANNOT be overridden via per-page design tokens |
| Dropdown menu / more actions | `wm-menu` or `wm-popover` | Not a hidden container |
| Image carousel (simple slides) | `wm-carousel` + `wm-carousel-template` | Not manual slides |
| Hero carousel (image with overlay text) | `wm-carousel` + `wm-carousel-template` with overlay pattern: relative container wrapping image + absolute-positioned text container | NEVER stack text below the image — use position="absolute" overlay (see Pattern 13 in `container-system.md`) |
| Image with text overlay (hero banner, media card) | `wm-container` (position="relative") wrapping `wm-picture` + `wm-container` (position="absolute") with text | NEVER stack text in a separate container below the image |
| Number input (standalone field) | `wm-number` | Use `wm-number` for standalone numeric fields — style via design tokens. For custom +/- stepper UI, use Pattern E (containers + buttons + label) instead |
| Grid/column layout | `wm-container` `direction="row"` + child widths | **NEVER** `wm-layoutgrid` |
| FAB / floating action button | `wm-container` with `position="fixed"` + `positionvalue` wrapping a `wm-button` | Not a plain `wm-button` without fixed container — WM buttons don't have position props |
| Any fixed-position element (floating badge, sticky header overlay, floating CTA) | `wm-container` with `position="fixed"` + `positionvalue="top right bottom left"` | Not a container without position props — it will scroll away with content |

#### Class + Variant Convention

Every styled widget needs BOTH attributes:
- `class="<prefix>-<appearance>"` — CSS class for token overrides
- `variant="<appearance>"` — appearance name from token JSON

| Widget | Prefix | Example |
|---|---|---|
| `wm-button` | `btn` | `class="btn-circle-accent" variant="circle-accent"` |
| `wm-label` | `label` | `class="label-product-name" variant="product-name"` |
| `wm-container` | `container` | `class="container-pill-row" variant="pill-row"` |
| `wm-picture` | `picture` | `class="picture-avatar" variant="avatar"` |
| `wm-rating` | `rating` | `class="rating-inline-sm" variant="inline-sm"` |
| `wm-list` | `list` | `class="list-flat" variant="flat"` |
| `wm-listtemplate` | `list-template` | `class="list-template-item" variant="item"` |
| `wm-icon` | `icon` | `class="icon-chevron" variant="chevron"` |

#### ⚠️ RESERVED APPEARANCE NAMES — Never use these as custom appearance names

WaveMaker's foundation registers built-in styles with specific class names. If a custom appearance name collides with one of these, the built-in styles (background, padding, borderRadius, etc.) silently merge in, causing unwanted visual chrome on plain widgets.

| Widget prefix | Reserved names (NEVER use as `<appearance>` in `class="<prefix>-<name>"`) | What happens if used |
|---|---|---|
| `btn` | `default`, `primary`, `secondary`, `danger`, `success`, `warning`, `info`, `link`, `dark`, `light`, `only-label` | Built-in colored button styles override your token (bg, border, text color) |
| `label` | `default`, `primary`, `secondary`, `success`, `warning`, `danger`, `info`, `muted` | **Badge styles applied**: background-color + padding 32/16px + borderRadius 6 + fontWeight 700 |
| `container` | `default`, `outlined`, `elevated` | Built-in container chrome (border or shadow) applied |
| `picture` | `default`, `thumbnail` | Built-in picture sizing/shape applied |
| `list` | `flat` | Foundation flat list styles (intentional — DO use `flat` for flat lists) |
| `list-template` | `flat` | Foundation flat template styles (intentional — DO use for flat lists) |

**Also avoid these standalone class names on labels** (they match built-in heading/text styles):
- Heading classes: `h1`, `h2`, `h3`, `h4`, `h5`, `h6`, `p`, `media-heading`
- Text-status classes: `text-primary`, `text-secondary`, `text-success`, `text-warning`, `text-danger`, `text-info`, `text-muted`

**Use descriptive alternatives instead:**
- ❌ `label-muted` → ✅ `label-subtle`, `label-quiet`, `label-secondary-text`
- ❌ `label-primary` → ✅ `label-accent`, `label-brand`, `label-highlight`
- ❌ `btn-primary` → ✅ `btn-main-action`, `btn-cta`, `btn-accent`
- ❌ `btn-default` → ✅ `btn-standard`, `btn-base`, `btn-neutral`
- ❌ `label-info` → ✅ `label-detail`, `label-note`, `label-helper`
- ❌ `label-danger` → ✅ `label-error-text`, `label-alert`, `label-negative`
- ❌ `label-success` → ✅ `label-positive`, `label-confirmed`, `label-done`
- ❌ `btn-warning` → ✅ `btn-caution`, `btn-alert`, `btn-notice`

#### ⚠️ PAGE STRUCTURE — Copy this template FIRST, then fill in sections

**Before writing ANY containers, start from one of these two templates:**

Template A (`wm-mobile-tabbar` — standard bottom nav):
```xml
<wm-page name="PageName">
  <wm-content name="content1" borderwidth="0px" padding="0px">
    <wm-page-content columnwidth="12" name="page_content1" padding="16px">
      <wm-container name="main_content" class="" direction="column" gap="16" alignment="top-left" width="fill" height="fill">
        <!-- ALL page sections go here -->
      </wm-container>
    </wm-page-content>
  </wm-content>
  <!-- ⚠️ OUTSIDE wm-content, INSIDE wm-page -->
  <wm-mobile-tabbar name="bottom_tabs" dataset="bind:Variables.tabItems.dataSet" itemlabel="label" itemicon="icon" itemlink="link"></wm-mobile-tabbar>
</wm-page>
```

Template B (custom container tab bar — dark pages or custom styling):
```xml
<wm-page name="PageName">
  <wm-content name="content1" borderwidth="0px" padding="0px">
    <wm-page-content columnwidth="12" name="page_content1" padding="16px">
      <wm-container name="main_content" class="" direction="column" gap="16" alignment="top-left" width="fill" height="fill">
        <!-- ALL page sections go here -->
      </wm-container>
    </wm-page-content>
  </wm-content>
</wm-page>
```
(Custom tab bar goes as last child of main_content with `position="fixed" positionvalue="auto auto 0px auto"`)

---

#### ⚠️ FORM DETECTION (MANDATORY — Run Before Container Layout)

If Phase 1 identified a form pattern (input fields + submit button), apply these rules NOW — before writing any containers:

1. **READ the `wavemaker-forms` skill** (`~/.claude/skills/wavemaker-forms/SKILL.md`) for the complete form system
2. **Wrap ALL related inputs in `wm-form`** — set `title` if the design shows a form heading
3. **Each labeled input → `wm-form-field`** — set `name`, `displayname`, `widget` type, `required`, `placeholder`
4. **Submit/Save/Cancel/Continue buttons → `wm-form-action`** — NOT standalone `wm-button`. Set `type="submit"` for save/continue, `type="reset"` for clear, `type="cancel"` for cancel. Set `update-mode="true"` for edit-mode buttons.
5. **Match `widget` to the visual**: text box → `text`, dropdown → `select`, toggle → `toggle`, calendar → `date`, star rating → `rating`, checkbox → `checkbox`, slider → `slider`, phone input → `text`
6. **Floating labels** (label inside the input) → `captionposition="floating"` on the `wm-form`
7. **Horizontal labels** (label to the left of input) → `layoutposition="horizontal"`
8. **Multi-column form** → `itemsperrow="xs-1 sm-2 md-2 lg-2"`
9. **Required fields** (asterisks or "required" text) → `required="true"` on the form-field
10. **Form tokens** go in `form-wrapper/form-wrapper.json` (header, body, footer styling)
11. Do NOT manually write `wm-form-body` or `wm-form-footer` — codegen auto-creates them

##### Hybrid Form Pattern (Form + Non-Form Siblings)

Many screens mix a form section with non-form elements (social login buttons, OAuth options, "or" dividers, promotional banners). Structure these as siblings at the same level:

```xml
<wm-container name="main_content" class="" direction="column" gap="24" alignment="top-left" width="fill" height="fill">
  <!-- Non-form: header / close button / title -->
  <wm-container name="header_row" class="" direction="row" gap="auto" alignment="center" width="fill" height="hug">
    <wm-button name="close_btn" iconclass="wi wi-close" class="btn-icon-close" variant="icon-close" type="button"></wm-button>
    <wm-label name="page_title" caption="Log in or sign up" class="label-page-title" variant="page-title"></wm-label>
    <wm-container name="spacer" class="" direction="column" gap="0" alignment="top-left" width="32px" height="hug"></wm-container>
  </wm-container>

  <!-- FORM: wraps ONLY the input fields + submit button -->
  <wm-form name="login_form" captionposition="top">
    <wm-form-field name="country" displayname="Country/Region" widget="select"
      dataset="bind:Variables.countryOptions.dataSet" datafield="dataValue" displayfield="dataValue"
      defaultvalue="United States (+1)"></wm-form-field>
    <wm-form-field name="phone" displayname="Phone number" widget="text"
      placeholder="Phone number" required="true"></wm-form-field>
    <wm-form-action name="continue_action" display-name="Continue" type="submit"
      class="btn-cta" update-mode="true"></wm-form-action>
  </wm-form>

  <!-- Non-form: helper text -->
  <wm-label name="helper_text" caption="We'll call or text..." class="label-helper" variant="helper"></wm-label>

  <!-- Non-form: "or" divider -->
  <wm-container name="or_divider" class="" direction="row" gap="16" alignment="middle-center" width="fill" height="hug">
    <wm-container name="line_l" class="container-divider" variant="divider" direction="row" gap="0" alignment="top-left" width="fill" height="1px"></wm-container>
    <wm-label name="or_label" caption="or" class="label-or" variant="or"></wm-label>
    <wm-container name="line_r" class="container-divider" variant="divider" direction="row" gap="0" alignment="top-left" width="fill" height="1px"></wm-container>
  </wm-container>

  <!-- Non-form: social login buttons -->
  <wm-list name="social_list" dataset="bind:Variables.socialLogins.dataSet" direction="column" gap="16" navigation="None" pagesize="4">
    <wm-listtemplate name="social_tmpl" class="list-template-social" variant="social" direction="row" gap="auto" alignment="center" width="fill" height="hug" padding="14">
      <wm-icon name="social_icon" iconclass="bind:Variables.socialLogins.dataSet[$i].icon"></wm-icon>
      <wm-label name="social_label" caption="bind:Variables.socialLogins.dataSet[$i].label"></wm-label>
      <wm-container name="spacer" class="" direction="column" gap="0" alignment="top-left" width="24px" height="hug"></wm-container>
    </wm-listtemplate>
  </wm-list>
</wm-container>
```

The form boundary wraps ONLY the inputs + submit. Social logins, dividers, headers, and helper text are sibling containers — NOT inside the form.

---

#### ⚠️ CONTAINER LAYOUT ALGORITHM — Execute for EVERY container and listtemplate

**Run these 5 steps IN ORDER before writing each container/listtemplate. Do not skip any step.**

**Step 1 — DIRECTION**: Is this element's content arranged horizontally or vertically?
→ Horizontal = `direction="row"` | Vertical = `direction="column"`

**Step 2 — GAP**: For `direction="row"`, answer these questions IN ORDER:

  **Q1: Do the children span the full row width (left edge to right edge)?**
  → YES = `gap="auto"`. Examples: two action buttons filling the row ("Transfer Funds" + "Fund Account"), header title + icon, price label + CTA button, any 2 elements at opposite ends.
  → NO = continue to Q2.

  **Q2: Are ALL children clustered together on ONE side with empty space on the opposite side?**
  → YES = numeric gap (`8`, `12`, `16`). Examples: a chip/tag row, 3+ small icon buttons grouped in one corner of a toolbar, a label + small badge sitting together on the left.
  → NO = `gap="auto"` (default; safer choice when uncertain).

  ⚠️ Two buttons filling a row are NOT a "group" — they are edge-to-edge.
  ⚠️ NEVER estimate a pixel gap from the design and use it directly. The space between two edge-to-edge children is a RESULT of auto spacing, not a fixed value.

  Common mistake — two action buttons:
  ❌ `gap="16"` → buttons cluster left, dead space on right
  ✅ `gap="auto"` → buttons pushed to opposite edges (space-between)

  For `direction="column"`, always use a numeric gap matching the visual spacing between sections.

**Step 3 — ALIGNMENT**: Pick based on gap type:
- `gap="auto"` → choose from `start` | `center` | `end` (NEVER use 9-value names like `top-left` with auto)
- `gap="N"` (numeric) → choose from `top-left` | `top-center` | `top-right` | `middle-left` | `middle-center` | `middle-right` | `bottom-left` | `bottom-center` | `bottom-right` (NEVER use `center`/`start`/`end` with numeric)
- For row containers: if children have DIFFERENT heights → use `middle-*` (numeric) or `center` (auto) for vertical centering
- Default for most rows: `center` (auto gap) or `middle-left` (numeric gap)

**Step 4 — PADDING**: Check the design — does this element have visible space between its edge and its children? If YES → add `padding="N"` or `paddingtop`/`paddingright`/`paddingbottom`/`paddingleft`. Cards, list items, section wrappers, nav bars almost ALWAYS need padding.

**Step 5 — WIDTH + HEIGHT**: Container → `fill` | `hug` | `Npx` | `N%`. Widgets (button, label, etc.) → `Npx` | `N%` only (NEVER `fill` or `hug` on widgets).

---

#### Markup Rules (ALL mandatory)

1. **NO inline styles** — NEVER use `backgroundcolor`, `color`, `fontsize`, `fontweight`, `borderradius`, `margin`, `bordercolor`, `opacity` as markup attributes. **Exception: `padding` is a valid direct prop on containers/listtemplates.**
2. **Paired tags only** — NEVER self-closing `<wm-x />`. Always `<wm-x></wm-x>`.
3. **Every container and `wm-listtemplate` needs these attributes** — `name`, `class`, `direction`, `gap`, `alignment`, `width`, `height`, plus `padding` when the design shows inner spacing. Use the Container Layout Algorithm above for gap/alignment/padding decisions.
4. **Static captions for visible text** — Use literal text, NOT `bind:`. Exception: inside `wm-listtemplate` where `bind:Variables.x.dataSet[$i].field` is required.
5. **Prefer Font Awesome icons** — Use `fa fa-*` by default. Only use `wi wi-*` for confirmed icons: `wi wi-back`, `wi wi-arrow-back`, `wi wi-chevron-down`, `wi wi-chevron-up`, `wi wi-chevron-left`, `wi wi-chevron-right`, `wi wi-close`, `wi wi-check`, `wi wi-user`, `wi wi-lock`, `wi wi-event`, `wi wi-star`, `wi wi-star-border`.
6. **Distinct Pexels images** — Different photo IDs for each `wm-picture`. `picturesource="https://images.pexels.com/photos/{id}/pexels-photo-{id}.jpeg"`
7. **`wm-rating`** — Set `showcaptions="false"` when no captions shown. Set `readonly="true"` for display-only.
8. **`wm-list`** — Must have `wm-listtemplate` child, `direction="column"` (NOT "vertical"), `gap` (NOT "spacing"), `navigation="None"`, `pagesize` >= visible items. For horizontal lists use `direction="row"`.
8c. **Horizontal lists MUST hide scrollbar** — ALWAYS set `hidehorizontalscrollbar="true"` on any `wm-list` with `direction="row"`. Without this, a visible scrollbar/scroll indicator appears at the bottom of horizontal lists, which almost never matches the design.
8b. **MANDATORY: Use `wm-list` for ALL repeated patterns** — If 3 or more visually similar elements appear (horizontal thumbnail rows, story circles, card grids, avatar lists, image galleries, transaction rows), they MUST use `wm-list` + `wm-listtemplate` bound to a variable. NEVER manually repeat `wm-picture`, `wm-container`, or `wm-button` elements for similar items. Create a variable with the data and use `bind:` inside the list template. This applies to BOTH vertical lists AND horizontal scrollable rows.
8d. **`wm-listtemplate` IS an auto-layout container** — `wm-listtemplate` supports ALL container auto-layout props: `direction`, `gap`, `alignment`, `width`, `height`, `padding`, `paddingtop`/`paddingright`/`paddingbottom`/`paddingleft`. It acts as the direct layout container for list item content. **NEVER wrap the entire listtemplate content in a `wm-container` just for layout/alignment.** Place auto-layout props (`direction`, `gap`, `alignment`, `padding`, etc.) directly on the `wm-listtemplate` element and put child widgets directly inside it. Only use inner containers when you need NESTED sub-layouts (e.g., a column group inside a row template). The `class`/`variant` on `wm-listtemplate` maps to `list-template` component tokens, which handle both the background override AND visual styling (border, radius, padding via tokens). Example:
    ```xml
    <!-- CORRECT: listtemplate as direct layout container -->
    <wm-listtemplate name="tmpl" class="list-template-item" variant="item" direction="row" gap="12" alignment="middle-left" width="fill" height="hug" padding="12">
      <wm-picture name="avatar" ... width="40px" height="40px"></wm-picture>
      <wm-container name="details" class="" direction="column" gap="4" alignment="top-left" width="fill" height="hug">
        <wm-label name="title" caption="bind:..." ...></wm-label>
        <wm-label name="subtitle" caption="bind:..." ...></wm-label>
      </wm-container>
    </wm-listtemplate>

    <!-- WRONG: unnecessary wrapper container -->
    <wm-listtemplate name="tmpl" class="list-template-flat" variant="flat">
      <wm-container name="wrapper" direction="row" gap="12" alignment="middle-left" width="fill" height="hug" padding="12">
        <wm-picture name="avatar" ...></wm-picture>
        ...
      </wm-container>
    </wm-listtemplate>
    ```
9. **Page structure + tab bar** — Use the Page Structure template above. `wm-mobile-tabbar` goes OUTSIDE `<wm-content>`. Custom tab bar goes inside with `position="fixed"`.
10. **Fixed-position elements** — FAB, floating buttons, sticky headers MUST be wrapped in `wm-container` with `position="fixed" positionvalue="top right bottom left"`. Only `wm-container` supports position props. Common: FAB `positionvalue="auto 16px 16px auto"`, bottom bar `positionvalue="auto auto 0px auto"`.
11. **NEVER use grid components** — `wm-layoutgrid`, `wm-gridrow`, `wm-gridcolumn` are BANNED.
12. **Use semantic widgets** — Always use the proper semantic widget (`wm-select`, `wm-number`, etc.) and style via design tokens. Never decompose into primitives to match a design — functional correctness over pixel-perfect UI.
13. **Check foundation first** — Read `references/foundation-tokens.md`. Only create custom tokens for what differs.
14. **`datavalue` on selects/inputs** — Pre-select the value shown in the design.
15. **`datafield` on ALL dataset-bound widgets (CRITICAL)** — For `wm-chips`, `wm-select`, `wm-checkboxset`, `wm-radioset`, `wm-switch`: ALWAYS set `datafield` to match the field name in the variable's dataSet objects (e.g., `datafield="dataValue"`). Also set `displayfield` to the field name for the visible text. Missing `datafield` causes **silent rendering failure** — the widget appears empty with no error. For `wm-list`, set `itemlabel`, `itemicon`, etc. to bind to fields. For `wm-mobile-tabbar`, set `itemlabel`, `itemicon`, `itemlink`.
16. **Visual detail scan** — After mapping widgets, scan for small details: dots, badges, shadows, separators.
17. **Background scan** — Every non-white section MUST get `background.color` tokens. Missing backgrounds = wireframe look.
18. **Full-bleed hero** — Edge-to-edge hero → `wm-page-content padding="0px"` + per-section `paddingleft`/`paddingright`.
19. **Dark pages** — NEVER `wm-mobile-tabbar` (unoverridable light theme vars). Use custom container tab bar with `position="fixed"`.
20. **Overlay text** — Text ON image → `position="relative"` wrapper + `position="absolute" positionvalue="0px 0px 0px 0px"` overlay. NEVER stack text below.
21. **Full-bleed carousel** — Override `slide.padding: "0px"` + `slide.transform: "none"`. Use `controls="indicators"` for dots only.

### Phase 3: Generate Design Tokens

#### Phase 3.0: Default Override Analysis (MANDATORY)

Before writing any tokens, run this analysis for EVERY widget used in the generated markup. WaveMaker components ship with built-in visual defaults (shadows, borders, backgrounds, padding, min-heights) from their `*.styles.ts` files. These defaults render even without tokens. If the design doesn't show them, you MUST generate explicit override tokens to neutralize them.

**For each widget in the markup, ask these 6 questions against the design:**

| Question | If design says NO → generate override |
|----------|--------------------------------------|
| Does the design show a **shadow/elevation** on this widget? | `box-shadow: "{elevation.shadow.none.value}"` (container/list) or `shadow: "{elevation.shadow.none.value}"` (btn/picture) |
| Does the design show a **border** on this widget? | `border.width: "{border.width.0.value}"`, `border.style: "none"`, `border.color: "transparent"` |
| Does the design show a **background color** on this widget? | `background.color: "transparent"` (container/list) or `background: "transparent"` (btn/picture) |
| Does the design show **inner padding** on this widget's items? | `padding: "{space.0.value}"` or individual padding sides |
| Does the design show **rounded corners** on this widget? | `border.radius: "{radius.none.value}"` |
| Does the design need a **smaller min-height** than the default? | `min-height: "0px"` or `height: "Npx"` |

See `references/widget-defaults.md` for the full per-widget defaults table. Key points:
- **List `item.*` tokens DO NOT WORK in RN** — only ROOT-level list tokens (`background.color`, `border.*`, `padding`) work. Use `list-template` token with `background.color: "transparent"` for flat lists.
- **label default color is `#888888` (grey)** — override with `color` token for dark text.
- **btn defaults**: borderRadius 32px, padding 12/24px, textTransform capitalize — override all when design differs.
- **search defaults**: grey bg, 28px radius, 56px height — override for compact/custom search bars.

#### Phase 3.1: Token Value Resolution

**MANDATORY**: Before writing ANY token value, run through the **Token Value Resolution Process** in `references/token-schema.md`. Every value MUST be checked against global tokens first. Static values are LAST RESORT only.

For every `class`/`variant` pair in the markup, generate a token JSON file. Read `references/token-schema.md` for the full schema.

#### Token Format

```json
{
  "<component>": {
    "appearances": {
      "<appearance-name>": {
        "mapping": {
          "property": { "value": "...", "type": "color" }
        }
      }
    }
  }
}
```

#### CRITICAL: Global Tokens MANDATORY — Static Values LAST RESORT

**Every value MUST use a global token if one exists.** See `references/token-schema.md` for the complete lookup. Quick reference:

- **Space** (padding/gap/height/min-width): `4px`→`{space.1}`, `8px`→`{space.2}`, `12px`→`{space.3}`, `16px`→`{space.4}`, `20px`→`{space.5}`, `24px`→`{space.6}`, `28px`→`{space.7}`, `32px`→`{space.8}`, `36px`→`{space.9}`, `40px`→`{space.10}`, `48px`→`{space.12}` (append `.value`)
- **Radius**: `4px`→`{radius.xs}`, `8px`→`{radius.sm}`, `12px`→`{radius.md}`, `16px`→`{radius.lg}`, `28px`→`{radius.xl}`, pill→`{radius.pill}`, circle→`{radius.circle}` (append `.value`) — ALWAYS use `{radius.circle.value}` for circular elements, never `height/2`
- **Border width**: `1px`→`{border.width.1.value}`, `2px`→`{border.width.2.value}`; border.style `"none"` = literal `"none"` (no token)
- **Icon size**: `12px`→`{icon.size.xs}`, `18px`→`{icon.size.sm}`, `24px`→`{icon.size.md}`, `30px`→`{icon.size.lg}` (append `.value`)
- **Font size**: `12px`→`{body.small.font-size}`, `14px`→`{body.medium.font-size}`, `16px`→`{body.large.font-size}`, `22px`→`{h4.font-size}`, `24px`→`{h3.font-size}` (append `.value`)
- **Font weight**: `{font.weight.400.value}` / `.500` / `.600` / `.700`
- **Shadow**: `{elevation.shadow.none.value}` or `{elevation.shadow.N.value}` (N=1-5)

**Per-component property paths** (see `references/token-schema.md` for full detail):
- `btn`/`picture`: `background` (flat), `radius` (sibling), `shadow`
- `container`/`list`: `background.color` (nested), `border.radius` (nested), `box-shadow`
- `label`: `background-color` (flat key), `border.radius`, `text.decoration` (nested under `text`, values: `none`/`underline`/`line-through`)
- `icon`: `font-size` for size; `rating`: `icon.size`, `icon.color`, `states.active.icon.color`

#### Token Rules (ALL mandatory)

1. **Every leaf token needs `value` AND `type`** — `{ "value": "...", "type": "color" }`. Type must be one of: `color`, `space`, `font`, `radius`, `border`.
2. **8-digit hex colors** — `"#7C4DFFff"` (with `ff` alpha).
3. **Button root key = `btn`**, all others = full component name.
4. **Every appearance in markup must have a token**; no orphaned appearances.
5. **Icon-only buttons** — MUST override: `padding`, `height`, `min-width`, `radius`, `border.*`, `background`, `icon.size`.
6. **Rating** — use `icon.color` (inactive) + `states.active.icon.color` (active). NOT `activeStar`/`inactiveStar`.
7. **Bottom bar** — include `box-shadow` or top `border` for visual separation.
8. **Extract exact colors** — never substitute theme accent for widget-specific colors.

### Phase 4: Generate Variables

For data-bound widgets (lists, selects, ratings, toggles), generate variable JSON. Read `references/variable-schema.md` for the full schema.

#### Variable Identification

| Design Element | Variable type | isList |
|---|---|---|
| List of items | `entry` | `true` |
| Dropdown options | `string` | `true` |
| Radio/checkbox options | `string` | `true` |
| Card data | `entry` | `false`/`true` |
| Toggle state | `boolean` | `false` |
| Rating value | `number` | `false` |
| Carousel slides | `entry` | `true` |

#### Variable Rules

1. **Every data widget needs a variable** — Lists, selects, radiosets, carousels, charts.
2. **`entry` type for objects** — When dataSet has multiple fields.
3. **`isList: true` for arrays**.
4. **Populate realistic data** — Match content visible in the design.
5. **Unique `_id`** — Format: `wm-{name}-wm.Variable-{13-digit}`.
6. **Diversify entries** — Different names, images, ratings, dates per item. NEVER copy-paste.
7. **Minimum 15 entries for list variables** — Generate at least 15 diverse entries for model variables that back lists, carousels, and other data widgets. This ensures the preview looks realistic and populated. For select/dropdown options, generate as many as the design requires (at minimum the visible count).
8. **Select defaults match design** — `datavalue` in markup must match variable data.
9. **`datafield`/`displayfield` must match variable shape (CRITICAL)** — When a dataset widget (`wm-select`, `wm-chips`, `wm-checkboxset`, `wm-radioset`, `wm-switch`) binds to a variable, its `datafield` and `displayfield` props MUST match the field names inside the variable's `dataSet` objects. For `string`-list variables (dataSet: `[{dataValue: "X"}, ...]`), use `datafield="dataValue" displayfield="dataValue"`. For `entry`-list variables, use the appropriate fields (e.g., `datafield="id" displayfield="name"`). Mismatched field names cause silent empty rendering. **Go back to the markup and verify every dataset widget has these props set correctly after generating variables.**

### Phase 5: Write Output Files

Write all files to `components/<PageName>/`:

```
components/<PageName>/
├── <PageName>.markup.xml
├── tokens/
│   ├── button/button.json
│   ├── label/label.json
│   ├── container/container.json
│   ├── icon/icon.json
│   ├── picture/picture.json
│   ├── rating/rating.json
│   ├── list/list.json
│   ├── list-template/list-template.json  ← REQUIRED when any list uses flat/clean styling
│   ├── carousel/carousel.json  ← REQUIRED when carousel needs slide/dot overrides
│   ├── mobile-tabbar/mobile-tabbar.json  ← Only for light-themed pages with tabbar
│   └── search/search.json
├── variables.json
```

One token file per component. Only create files for components that have custom appearances.
**IMPORTANT**: When any `wm-list` uses flat/clean styling (no card-like items), you MUST create BOTH `list/list.json` (for item wrapper overrides) AND `list-template/list-template.json` (for template root background override). See `references/token-schema.md` Flat List Override Template.

## Verification Checklist

### Markup
- [ ] Page structure matches Template A or B from above
- [ ] Every container/listtemplate passes the 5-step Container Layout Algorithm (direction → gap → alignment → padding → size)
- [ ] Every styled widget: both `class="<prefix>-<name>"` and `variant="<name>"`
- [ ] Static captions for visible text (NOT `bind:`) — except inside `wm-listtemplate`
- [ ] Icons: `fa fa-*` or confirmed `wi wi-*` only; paired tags; no inline styles
- [ ] `wm-list`: `wm-listtemplate` child + `navigation="None"` + `pagesize`; horizontal lists have `hidehorizontalscrollbar="true"`
- [ ] `wm-listtemplate` IS the layout container — no unnecessary wrapper `wm-container` inside
- [ ] 3+ similar items → `wm-list` + variable (NEVER manually repeated widgets)
- [ ] Every dataset widget (`wm-chips`, `wm-select`, etc.) has `datafield` and `displayfield` set
- [ ] Distinct Pexels photo IDs; background scan for non-white sections; overlay text uses relative/absolute pattern
- [ ] Full-bleed hero → `wm-page-content padding="0px"` + per-section padding; dark page → custom tab bar (not `wm-mobile-tabbar`)

### Tokens
- [ ] Structure: `{ "<component>": { "appearances": { "<name>": { "mapping": { ... } } } } }`
- [ ] Every leaf: `{ "value": "...", "type": "color|space|font|radius|border" }` — 8-digit hex with `ff` alpha
- [ ] Root key: `btn` for buttons, full name for all others
- [ ] Global tokens over static values; `{radius.circle.value}` for circular elements
- [ ] Flat lists: ROOT-level list tokens only (NO `item.*`) + `list-template` token with `background.color: "transparent"`
- [ ] Every appearance in tokens ↔ `class`/`variant` in markup (no orphans)

### Variables
- [ ] Every data widget has a variable; `entry` + `isList: true` for arrays; minimum 15 diverse entries

## Common Mistakes (quick reference)

| Wrong | Right |
|-------|-------|
| `"background": { "value": "..." }` on container | `"background": { "color": { "value": "...", "type": "color" } }` — nested `.color` |
| `"radius"` on container | `"border": { "radius": { "value": "...", "type": "radius" } }` — nested under `border` |
| `"shadow"` on container | `"box-shadow"` |
| Root key `"button"` | Root key `"btn"` |
| `"activeStar"` for rating | `"states": { "active": { "icon": { "color": ... } } }` |
| `{ "value": "#FF0000" }` | `{ "value": "#FF0000ff", "type": "color" }` — 8-digit hex + type |
| `item.*` tokens in list mapping | ROOT-level list tokens only — `item.*` has NO EFFECT in RN |
| `alignment="center"` with numeric gap | `alignment="middle-center"` — `"center"` only works with `gap="auto"` |
