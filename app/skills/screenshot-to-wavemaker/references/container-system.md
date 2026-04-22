# WaveMaker Container Auto-Layout System (v8)

## 7 Mandatory Attributes

Every `<wm-container>` MUST have ALL 7 attributes:

| Attribute | Values | Purpose |
|-----------|--------|---------|
| `name` | Unique identifier | Element identification |
| `class` | CSS class string | Styling (use `""` if none) |
| `direction` | `row` or `column` | Layout axis (default: `row`) |
| `gap` | `auto` or numeric (`8`, `16`) | Spacing between children (default: `4`) |
| `alignment` | 9 fixed + 3 auto values | Child positioning (default: `top-left`) |
| `width` | `fill`, `hug`, `Npx`, or `N%` | Container width |
| `height` | `fill`, `hug`, `Npx`, or `N%` | Container height |

## Optional Attributes

| Attribute | Values | Purpose |
|-----------|--------|---------|
| `padding` | numeric (e.g., `"16"`, `"12"`) | Shorthand padding all sides |
| `paddingtop` | numeric | Top padding (overrides shorthand) |
| `paddingright` | numeric | Right padding (overrides shorthand) |
| `paddingbottom` | numeric | Bottom padding (overrides shorthand) |
| `paddingleft` | numeric | Left padding (overrides shorthand) |
| `overflow` | `"No scrolling"` (default) or `"Scroll"` | Enables ScrollView wrapping |
| `wrap` | `true` or `false` (default) | Enables flex wrapping (row direction only) |
| `columngap` | `auto` or numeric | Gap between wrapped rows (only with `wrap="true"`) |
| `position` | `relative`, `sticky`, `absolute`, `fixed` | CSS-like positioning |
| `zindex` | number | Z-index for layering |
| `clipcontent` | `true` or `false` | Clips overflow (sets `overflow: hidden`) |
| `positionvalue` | `"top right bottom left"` (CSS shorthand) | Position offsets for absolute/fixed |

### Padding on Containers (IMPORTANT)

Container padding is a **direct markup prop** — NOT an inline style violation. Use it to add inner spacing between the container's edge and its children, matching the design's inner padding:

```xml
<!-- Card-like container with 16px inner padding -->
<wm-container name="card_body" class="container-card" variant="card" direction="column" gap="8" alignment="top-left" width="fill" height="hug" padding="16"></wm-container>

<!-- Container with asymmetric padding -->
<wm-container name="header_row" class="container-header" variant="header" direction="row" gap="8" alignment="middle-left" width="fill" height="hug" paddingtop="12" paddingbottom="12" paddingleft="16" paddingright="16"></wm-container>
```

**When to use padding props vs design tokens:**
- **Use `padding` prop** when the padding is structural (same across appearances of this container)
- **Use design tokens** when padding varies per appearance/variant (e.g., compact vs spacious card)
- Both work. Direct props override token values. For close design fidelity, prefer direct props.

## Container vs Widget Property Restrictions

| Property | Container Values | Widget Values |
|----------|-----------------|---------------|
| `width` | `"fill"`, `"hug"`, `"Npx"`, `"N%"` | `"Npx"`, `"N%"` ONLY |
| `height` | `"fill"`, `"hug"`, `"Npx"`, `"N%"` | `"Npx"`, `"N%"` ONLY |

Container-only properties (NEVER on widgets): `direction`, `gap`, `alignment`, `overflow`, `wrap`, `columngap`

## Alignment Values

ALL 9 fixed alignments work for **BOTH** `direction="row"` and `direction="column"`. The naming convention is `{vertical}-{horizontal}`:

### Fixed Alignments (9 values — used with numeric `gap`)

| Value | Row: Main (horiz) | Row: Cross (vert) | Column: Main (vert) | Column: Cross (horiz) |
|---|---|---|---|---|
| `top-left` | flex-start | flex-start | flex-start | flex-start |
| `top-center` | center | flex-start | flex-start | center |
| `top-right` | flex-end | flex-start | flex-start | flex-end |
| `middle-left` | flex-start | center | center | flex-start |
| `middle-center` | center | center | center | center |
| `middle-right` | flex-end | center | center | flex-end |
| `bottom-left` | flex-start | flex-end | flex-end | flex-start |
| `bottom-center` | center | flex-end | flex-end | center |
| `bottom-right` | flex-end | flex-end | flex-end | flex-end |

### Auto Alignments (3 values — used with `gap="auto"`)

| Value | Behavior |
|---|---|
| `start` | space-between + cross-axis flex-start |
| `center` | space-between + cross-axis center |
| `end` | space-between + cross-axis flex-end |

**When `gap="auto"`**, use `start`/`center`/`end` (NOT the 9-value names). These distribute children with space-between on the main axis.

### ⚠️ CRITICAL: `alignment="center"` vs `alignment="middle-center"`

The WaveMaker runtime has TWO separate alignment lookup tables:
- **`alignmentMatrixFixed`** (used when `gap` is a NUMBER like `0`, `8`, `16`): recognizes ONLY the 9 values above (`top-left`, `top-center`, ..., `bottom-right`).
- **`alignmentMatrixAuto`** (used when `gap="auto"`): recognizes ONLY `start`, `center`, `end`.

**If you use `alignment="center"` with a numeric gap (e.g., `gap="0"`, `gap="8"`), it FALLS BACK to `top-left`** because `"center"` is NOT in `alignmentMatrixFixed`. This causes elements to appear LEFT-aligned instead of centered.

| Gap value | Want centered? | Correct alignment |
|-----------|---------------|-------------------|
| `gap="auto"` | Yes | `alignment="center"` ✅ |
| `gap="0"` or any number | Yes | `alignment="middle-center"` ✅ |
| `gap="0"` or any number | Centered + top-aligned | `alignment="top-center"` ✅ |
| `gap="auto"` | Left items | `alignment="start"` ✅ |

**Common bug:** `alignment="center"` with `gap="0"` on a FAB wrapper or fixed container → renders `top-left` instead of centered. Fix: use `alignment="middle-center"`.

## Gap Values

```
gap="auto" (2 children):           gap="auto" (3 children):
┌──────────────────────┐           ┌──────────────────────┐
│ [A] ──────────── [B] │           │ [A] ──── [B] ──── [C]│
└──────────────────────┘           └──────────────────────┘

gap="8" (fixed):                   gap="16" (fixed):
┌──────────────────────┐           ┌──────────────────────┐
│ [A] [B] [C] [D]      │           │ [A]  [B]  [C]        │
└──────────────────────┘           └──────────────────────┘
```

- `gap="auto"` — Space-between. Items pushed to edges. Use when design shows elements at opposite ends of a row. **If two children together span ≥80% of the row width, that is edge-to-edge → `gap="auto"`.** Two action buttons filling a row (e.g., "Transfer Funds" + "Fund Account") are edge-to-edge, NOT a "button group."
- `gap="N"` — Fixed px gap. Use ONLY when all children are clustered on one side. Scale: 4=tight, 8=small, 12=medium, 16=standard, 24=large. NEVER estimate a pixel gap from a screenshot for an edge-to-edge row.

## Alignment Quick Reference

| Layout Pattern | `direction` | `alignment` | `gap` |
|---|---|---|---|
| Header row (title left, icon right) | `row` | `center` | `auto` |
| Header with grouped left + right sections | `row` | `center` | `auto` |
| Button pair (left-flush + right-flush) | `row` | `center` | `auto` |
| Action bar (price left, CTA right) | `row` | `center` | `auto` |
| Key-value rows (label left, value right) | `row` | `center` | `auto` |
| Title row (heading left, action icon right) | `row` | `center` | `auto` |
| Filter/chip row (left-aligned, top) | `row` | `top-left` | `8` |
| Row items vertically centered | `row` | `middle-left` | `8`–`12` |
| List item row (image + details, top-aligned) | `row` | `top-left` | `12` |
| Left-aligned stacked text | `column` | `top-left` | `4`–`8` |
| Centered hero / empty state | `column` | `top-center` | `12`–`16` |
| Icon + label stacked (tab) | `column` | `top-center` | `4` |
| Statistics row (value+label per stat) | `column` | `top-center` | `4` |
| Grid row (multi-column) | `row` | `top-left` | `8` |
| Centered modal / dialog | `column` | `middle-center` | `16` |
| Bottom-anchored content | `column` | `bottom-left` | `8` |
| Horizontally scrollable row | `row` | `middle-left` | `12` |
| Wrapping tag/chip grid | `row` (+ `wrap`) | `top-left` | `8` |

**Alignment naming convention**: `{vertical}-{horizontal}` — e.g., `top-left` = top-aligned vertically + left-aligned horizontally. Works the same for both row and column directions; the system swaps justifyContent/alignItems internally.

**Auto gap note**: When using `gap="auto"`, use `start`/`center`/`end` — these apply space-between on the main axis and position children on the cross axis.

## Width/Height Values

| Value | Behavior | Use Case |
|-------|----------|----------|
| `fill` | Expands to fill parent | Full-width/height sections |
| `hug` | Wraps content | Icon columns, nested details, cards |
| `Npx` | Fixed size | Specific dimensions |
| `N%` | Percentage of parent | Multi-column layouts |

**`fill` behavior depends on parent direction:**
- In row parent: `flexGrow=1, flexShrink=1, minWidth=0` (shares space with siblings)
- In column parent: `alignSelf='stretch'` (stretches to full cross-axis width)
- No parent: `width/height: 100%`

**`hug` behavior depends on parent direction:**
- In row parent: `flexGrow=0, flexBasis='auto', flexShrink=0` (takes only content width, doesn't shrink)
- In column parent: `alignSelf='flex-start'` (takes only content width)

Common patterns:
- `width="fill" height="hug"` — Full-width section (most rows)
- `width="hug" height="hug"` — Compact group (nav tabs, icon columns)
- `width="fill" height="fill"` — Full width and height sections

## Scrollable Containers

Use `overflow="Scroll"` to make a container scrollable:
- Row direction → horizontal scrolling
- Column direction → vertical scrolling

```xml
<wm-container name="scroll_row" class="" direction="row" gap="12" alignment="middle-left" overflow="Scroll" width="fill" height="hug">
  <!-- Horizontally scrollable children -->
</wm-container>
```

## Wrapping Row Layouts

Use `wrap="true"` on row containers to allow children to flow to the next line. Combine with `columngap` to control the vertical gap between wrapped rows:

```xml
<wm-container name="tag_grid" class="" direction="row" gap="8" columngap="8" wrap="true" alignment="top-left" width="fill" height="hug">
  <!-- Children wrap to next line when they exceed container width -->
</wm-container>
```

- `columngap="auto"` — Uses space-between for vertical distribution
- `columngap="N"` — Fixed px gap between rows, content aligns to flex-start
- No `columngap` — Rows align to flex-start (prevents RN Web stretch default)

## Layout Patterns

### Pattern 1: Full-Width Row (Edge-to-Edge)
Use for: Headers, toolbars, navigation bars, action bars

```xml
<wm-container name="header" class="" direction="row" gap="auto" alignment="center" width="fill" height="hug">
  <wm-label name="title" caption="Title" class="label-title" variant="title"></wm-label>
  <wm-button name="action" caption="Save"></wm-button>
</wm-container>
```

### Pattern 1b: Two-Element Row (Edge-to-Edge Detection)
Use for: Any row with exactly 2 children positioned at opposite ends — button pairs, label + action, price + CTA, title + icon. On narrow screens (375px), the visual gap may look like 12-16px, but if the children are flush against opposite edges of a `width="fill"` row, the intent is `gap="auto"` (space-between), not a fixed pixel gap.

**How to detect**: If the combined natural width of both children is significantly less than the container width and neither child has a percentage/fill width, the row is edge-to-edge.

```xml
<!-- CORRECT: children at opposite ends of the row -->
<wm-container name="actions_row" class="" direction="row" gap="auto" alignment="center" width="fill" height="hug">
  <wm-button name="left_action" caption="Action A" class="btn-left" variant="left"></wm-button>
  <wm-button name="right_action" caption="Action B" class="btn-right" variant="right"></wm-button>
</wm-container>

<!-- WRONG: fixed gap pushes both children to the left, leaving dead space on the right -->
<!-- <wm-container name="actions_row" class="" direction="row" gap="12" alignment="top-left" width="fill" height="hug"> -->
```

### Pattern 2: Compact Content Group
Use for: Centered content, dialogs, empty states, button groups

```xml
<wm-container name="group" class="" direction="column" gap="8" alignment="top-center" width="hug" height="hug">
  <wm-label name="title" caption="Title" class="label-group-title" variant="group-title"></wm-label>
  <wm-label name="desc" caption="Description" class="label-group-desc" variant="group-desc"></wm-label>
  <wm-button name="action" caption="Action"></wm-button>
</wm-container>
```

### Pattern 3: Icon + Label Column
Use for: Navigation tabs, action buttons with stacked icon/text

```xml
<wm-container name="tab" class="" direction="column" gap="4" alignment="top-center" width="hug" height="hug">
  <wm-icon name="icon" iconclass="fa fa-home"></wm-icon>
  <wm-label name="label" caption="Home" class="label-tab-label" variant="tab-label"></wm-label>
</wm-container>
```

### Pattern 4: List Item Row
Use for: Product lists, transaction rows, contact lists, chat messages

```xml
<wm-container name="list_item" class="" direction="row" gap="12" alignment="middle-left" width="fill" height="hug">
  <wm-picture name="avatar" width="48px" height="48px" shape="circle"></wm-picture>
  <wm-container name="details" class="" direction="column" gap="4" alignment="top-left" width="hug" height="hug">
    <wm-label name="title" caption="Title" class="label-item-title" variant="item-title"></wm-label>
    <wm-label name="subtitle" caption="Subtitle" class="label-item-subtitle" variant="item-subtitle"></wm-label>
  </wm-container>
  <wm-button name="action" caption="Action" class="btn-sm" variant="sm"></wm-button>
</wm-container>
```

### Pattern 5: Nested Detail Columns
Use for: Multi-line text in list items, metadata, stacked labels

```xml
<wm-container name="details" class="" direction="column" gap="4" alignment="top-left" width="hug" height="hug">
  <wm-label name="primary" caption="Primary Text" class="label-primary" variant="primary"></wm-label>
  <wm-label name="secondary" caption="Secondary Text" class="label-secondary" variant="secondary"></wm-label>
</wm-container>
```

### Pattern 6: Card Container
Use for: Product cards, content cards, dashboard widgets

```xml
<wm-container name="card" class="container-card" variant="card" direction="column" gap="12" alignment="top-left" width="hug" height="hug">
  <wm-picture name="image" width="200px" height="200px" resizemode="cover"></wm-picture>
  <wm-label name="title" caption="Title" class="label-card-title" variant="card-title"></wm-label>
  <wm-label name="desc" caption="Description" class="label-card-desc" variant="card-desc"></wm-label>
  <wm-button name="action" caption="Action" class="btn-primary"></wm-button>
</wm-container>
```

### Pattern 7: Toolbar with Grouped Actions
Use for: Toolbars with left content and right-grouped buttons

```xml
<wm-container name="toolbar" class="" direction="row" gap="auto" alignment="center" width="fill" height="hug">
  <wm-button name="back" caption="Back"></wm-button>
  <wm-container name="right_actions" class="" direction="row" gap="8" alignment="middle-center" width="hug" height="hug">
    <wm-button name="share" caption="Share"></wm-button>
    <wm-button name="delete" caption="Delete"></wm-button>
  </wm-container>
</wm-container>
```

### Pattern 9: Multi-Column Grid (NEVER use wm-layoutgrid)
Use for: Product grids, image galleries, settings rows, any 2- or 3-column layout

**Rule**: Columns use percentage widths. `gap` sets pixel spacing between children.

**2-column (equal)** — each child `width="48%"`, `gap="8"`:
```xml
<wm-container name="grid_row" class="" direction="row" gap="8" alignment="top-left" width="fill" height="hug">
  <wm-container name="col_1" class="container-product-card" variant="product-card" direction="column" gap="8" alignment="top-left" width="48%" height="hug">
    <wm-picture name="img_1" width="100%" height="160px" resizemode="cover"></wm-picture>
    <wm-label name="name_1" caption="Product Name" class="label-card-title" variant="card-title"></wm-label>
    <wm-label name="price_1" caption="$49" class="label-card-price" variant="card-price"></wm-label>
  </wm-container>
  <wm-container name="col_2" class="container-product-card" variant="product-card" direction="column" gap="8" alignment="top-left" width="48%" height="hug">
    <wm-picture name="img_2" width="100%" height="160px" resizemode="cover"></wm-picture>
    <wm-label name="name_2" caption="Product Name" class="label-card-title" variant="card-title"></wm-label>
    <wm-label name="price_2" caption="$79" class="label-card-price" variant="card-price"></wm-label>
  </wm-container>
</wm-container>
```

**3-column** — each `width="32%"`, `gap="4"`:
```xml
<wm-container name="grid_row" class="" direction="row" gap="4" alignment="top-left" width="fill" height="hug">
  <wm-container name="col_1" class="" direction="column" gap="4" alignment="top-left" width="32%" height="hug"><!-- content --></wm-container>
  <wm-container name="col_2" class="" direction="column" gap="4" alignment="top-left" width="32%" height="hug"><!-- content --></wm-container>
  <wm-container name="col_3" class="" direction="column" gap="4" alignment="top-left" width="32%" height="hug"><!-- content --></wm-container>
</wm-container>
```

**Asymmetric** (label 40% + value 60%):
```xml
<wm-container name="info_row" class="" direction="row" gap="8" alignment="middle-left" width="fill" height="hug">
  <wm-label name="key" caption="Category" class="label-info-key" variant="info-key" width="40%"></wm-label>
  <wm-label name="val" caption="Outerwear" class="label-info-val" variant="info-val" width="60%"></wm-label>
</wm-container>
```

### Pattern 8: Bottom Navigation Bar
See SKILL.md Page Structure template for placement rules. Two options:
- **`wm-mobile-tabbar`**: outside `<wm-content>`, inside `<wm-page>`
- **Custom container**: `position="fixed" positionvalue="auto auto 0px auto"`, `gap="auto" alignment="center"`

### Pattern 10: Horizontally Scrollable Row
Use for: Category tabs, image galleries, horizontal product lists

```xml
<wm-container name="category_scroll" class="" direction="row" gap="12" alignment="middle-left" overflow="Scroll" width="fill" height="hug">
  <wm-button name="cat_1" caption="All" class="btn-pill-active" variant="pill-active"></wm-button>
  <wm-button name="cat_2" caption="Shoes" class="btn-pill" variant="pill"></wm-button>
  <wm-button name="cat_3" caption="Bags" class="btn-pill" variant="pill"></wm-button>
</wm-container>
```

### Pattern 11: Wrapping Tag Grid
Use for: Tag selections, filter chips, skill badges

```xml
<wm-container name="tag_grid" class="" direction="row" gap="8" columngap="8" wrap="true" alignment="top-left" width="fill" height="hug">
  <wm-button name="tag_1" caption="React" class="btn-tag" variant="tag"></wm-button>
  <wm-button name="tag_2" caption="TypeScript" class="btn-tag" variant="tag"></wm-button>
  <wm-button name="tag_3" caption="Node.js" class="btn-tag" variant="tag"></wm-button>
  <wm-button name="tag_4" caption="GraphQL" class="btn-tag" variant="tag"></wm-button>
</wm-container>
```

### Pattern 12: Fixed-Position Elements (FAB, Floating Buttons, Overlays)
Only `wm-container` supports `position="fixed"` + `positionvalue`. Wrap any fixed element in a container.

```xml
<wm-container name="fab_wrapper" class="container-fab" variant="fab" direction="row" gap="0" alignment="middle-center" width="56px" height="56px" position="fixed" positionvalue="auto 16px 16px auto">
  <wm-button name="fab_btn" iconclass="fa fa-plus" class="btn-fab" variant="fab"></wm-button>
</wm-container>
```

| Position | `positionvalue` |
|----------|----------------|
| Bottom-right (FAB) | `"auto 16px 16px auto"` |
| Bottom-right (above tab bar) | `"auto 16px 72px auto"` |
| Bottom-center (full width) | `"auto auto 0px auto"` |
| Top-right | `"16px 16px auto auto"` |
| Top-center (full width) | `"0px auto auto auto"` |

### Pattern 13: Image with Text Overlay (Absolute Positioning)
Use for: Hero banners, media cards — text rendered ON TOP of an image (not stacked below).

Parent: `position="relative" clipcontent="true"`. Overlay: `position="absolute"`.

```xml
<wm-container name="hero_wrapper" class="" direction="column" gap="0" alignment="top-left" width="fill" height="hug" position="relative" clipcontent="true">
  <wm-picture name="hero_image" picturesource="..." width="100%" height="360px" resizemode="cover"></wm-picture>
  <wm-container name="hero_overlay" class="container-overlay-gradient" variant="overlay-gradient" direction="column" gap="8" alignment="bottom-left" width="fill" height="fill" position="absolute" positionvalue="0px 0px 0px 0px" paddingleft="16" paddingright="16" paddingbottom="20">
    <wm-label name="hero_title" caption="Title" class="label-overlay-title" variant="overlay-title"></wm-label>
    <wm-button name="hero_cta" caption="Action" class="btn-overlay-cta" variant="overlay-cta"></wm-button>
  </wm-container>
</wm-container>
```

**Rules**: bottom-anchored = `positionvalue="0px 0px 0px 0px"` + `alignment="bottom-left"`; top-anchored = `positionvalue="0px 0px auto 0px"`; overlay bg = `rgba(0,0,0,0.4-0.6)` for readability; text labels use white/light token colors.
