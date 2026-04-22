# Widget Defaults & Quirks

## Format Rules
- **ALL widgets use paired tags** — never self-closing `<wm-x />`
- **Widgets without children**: no space between tags → `<wm-button></wm-button>`
- **Widgets with children**: content between tags

## Legend
- **C** = Accepts children | **NC** = No children
- **Defaults** = Built-in styles that may need token overrides
- **Quirks** = Props that MUST be set to avoid unwanted UI

---

## Basic Widgets

### wm-button (NC)
- **Defaults**: padding **12px top/bottom, 24px left/right**, minHeight 40px, borderRadius **32px** (pill-shaped!), text.textTransform: **capitalize**, text.fontSize: 14, text.fontWeight: 500, icon.text.fontSize: 16
- **Built-in appearances**: `filled` (with status: default/primary/secondary/tertiary/success/info/warning/danger), `outlined`, `text`, `standard`, `icon` (40x40 no padding), `elevated` (with shadow), `fab` (56x56 rounded)
- **OVERRIDE WHEN**:
  - Design shows **non-pill buttons** → override `radius` (default is 32px, much rounder than most designs)
  - Design shows **lowercase or UPPERCASE text** → override `text-transform: "none"` or `"uppercase"` (default is `capitalize`)
  - Design shows **icon-only buttons** → override ALL padding to 0, set explicit `height`/`min-width` (default padding is 12/24 which pushes icons off-center)
  - Design shows **compact buttons** → override `padding`, `height`/`min-height` (default minHeight is 40px)
- **⚠️ CLASS NAME COLLISION**: The runtime registers built-in styles for `btn-default`, `btn-primary`, `btn-secondary`, `btn-danger`, `btn-success`, `btn-warning`, `btn-info`, `btn-link`, `btn-dark`, `btn-light`, `btn-only-label`. **NEVER use these status names as custom button appearance names.** Use descriptive alternatives: `btn-cta` instead of `btn-primary`, `btn-standard` instead of `btn-default`, etc.
- **Quirks**:
  - Icon-only button → set `padding.*: 0px` in tokens to align icon. Always needs `caption` or `iconclass`.
  - The default borderRadius of 32px makes ALL buttons pill-shaped. Most designs use smaller radii (4-12px). Always check.
- **Props**: caption, iconclass, iconposition(left|right|top), badgevalue, type(button|submit|reset)

### wm-label (NC)
- **Defaults**: fontSize 16px (body.large), **text.color: #888888 (grey!)**, alignSelf flex-start, wrap true, **text.textAlign: left**, fontWeight: 400 (body.medium)
- **Built-in appearances**: `default` (with size variants: h1, h2, h3, h4, h5, h6, p, media-heading), `text` (with status color variants: primary, secondary, success, warning, danger, info, muted), `label` (badge style with colored bg + padding)
- **⚠️ CRITICAL — CLASS NAME COLLISION**: The foundation defines a `label` appearance group (badge style) with status variants that register selectors: `.label-primary`, `.label-secondary`, `.label-success`, `.label-warning`, `.label-danger`, `.label-info`, `.label-muted`. If you generate a custom appearance with `class="label-muted"`, the runtime matches it to the built-in `.label-muted` selector and applies **badge styles: backgroundColor + padding 32/16px + borderRadius 6 + fontWeight 700**. This creates an unwanted badge/chip look on plain text labels. **NEVER use these status names as custom appearance names for labels**: `default`, `primary`, `secondary`, `success`, `warning`, `danger`, `info`, `muted`. Use descriptive alternatives: `label-subtle` instead of `label-muted`, `label-accent` instead of `label-primary`, etc.
- **OVERRIDE WHEN**:
  - Design shows **dark/black text** → override `color` (default is #888888 grey, NOT black)
  - Design shows **different font size** → override `font-size` (default is 16px)
  - Heading styles (h1-h6) add `margin: 4px` which may cause unexpected spacing → override if needed
- **Quirks**: Required field → shows red asterisk. Supports markdown: `**bold**` and `[link text](url)`. Use built-in size variants (h1-h6) instead of custom font-size tokens when the design text matches the typography scale. Supports word-by-word fade-in animation via `textanimation="fadeIn"` with `animationspeed` (ms per word).
- **Props**: caption, nooflines, required, textalign, wrap(true), textanimation, animationspeed

### wm-icon (NC)
- **Defaults**: size 24px (icon.size.md), iconclass "wm-sl-l sl-user", **icon.paddingRight: 8px**, **text.paddingLeft: 8px**
- **Built-in**: Foundation icon sizes: xs=12, sm=18, md=24, lg=30, 2x=36, 3x=42
- **OVERRIDE WHEN**:
  - Icon used **standalone without caption** in tight layouts → override `icon.padding: "0px"` to remove the default 8px right padding on the icon element
  - Icon used **with caption** but spacing looks too wide → override `text.padding` and/or `icon.padding`
- **Quirks**: Can be used as a standalone indicator or decorative element. The hidden 8px right padding on the icon element can cause alignment issues in custom container layouts.
- **Props**: iconclass, iconsize, caption, captionposition(left|right)

### wm-picture (NC)
- **Defaults**: width 270px, resizemode stretch, **overflow: hidden**
- **Quirks**: The default width of 270px means pictures without an explicit `width` prop will render at 270px wide, NOT fill their parent. Always set `width` explicitly on `wm-picture`. The `overflow: hidden` default clips content to the picture bounds which is useful for rounded corners.
- **Props**: picturesource, resizemode(cover|contain|stretch), shape(circle|square), aspectratio, pictureplaceholder, fastload(false)

### wm-anchor (NC)
- **Defaults**: caption "Link", target "_blank"
- **Props**: caption, hyperlink, iconclass, badgevalue, encodeurl

### wm-spinner (NC)
- **Props**: caption, iconclass, iconsize

### wm-message (NC)
- **Defaults**: type "success", variant "dark", hideclose false, animation "fadeIn"
- **Quirks**: Auto-assigns icon per type (success→`wm-sl-l sl-check`, error→`fa fa-times-circle`, warning→`wm-sl-l sl-alarm-bell`, info→`wi wi-info`, loading→`fa fa-spinner fa-spin`). Auto-assigns title per type (Success, Warning, Error, Info, Processing). Custom icon via `messageiconclass`, custom close icon via `closeiconclass`.
- **Props**: caption, title, type(success|warning|error|info|loading), hideclose, variant(dark|light), messageiconclass, closeiconclass

### wm-progress-bar (NC)
- **Defaults**: datavalue 30, min 0, max 100, **progressBar.height: 4px**
- **Quirks**: The progress fill bar is only 4px tall by default. If the design shows a thicker bar, override `height` in the progress-bar token's `fill` part.
- **Props**: datavalue, minvalue, maxvalue, type(default|success|info|warning|danger)

### wm-progress-circle (NC)
- **Defaults**: datavalue 30, min 0, max 100
- **Props**: datavalue, minvalue, maxvalue, title, subtitle, captionplacement(inside)

### wm-search (NC)
- **Defaults**: placeholder "Search", showSearchIcon true, **root.borderRadius: 28px**, **text.minHeight: 56px**, text.padding: 8/24/8/14, **text.backgroundColor: #dddddd (grey!)**, text.borderWidth: 1, text.borderColor: #dddddd, searchButton.height: 56, searchButton.borderRadius: 28
- **OVERRIDE WHEN**:
  - Design shows **white or light search background** → override `text.background` (default is #dddddd grey, NOT white!)
  - Design shows **non-pill search** → override `border.radius` (default is 28px pill-shaped)
  - Design shows **compact search** → override `height` (default minHeight is 56px — quite tall)
  - Design shows **no border** on search → override `text.border.width: "0px"`
- **Quirks**: The search bar is pill-shaped by default (borderRadius 28). The input area has a grey background (#dddddd) by default, not white — this catches many people off guard. Override text background color for white/custom search bars.
- **Props**: placeholder, dataset, searchkey, type(search|autocomplete), minchars, limit, iconclass(wm-sl-l sl-search), showclear(false), debouncetime(0), searchon(typing|onsearchiconclick)

### wm-skeleton (C)
- Children shown as skeleton placeholders

---

## Input Widgets

### wm-text (NC)
- **Defaults**: minHeight 42px, padding 8px/16px, autocapitalize "none"
- **Props**: placeholder, datavalue, floatinglabel, maxchars, readonly, required, type(text|email|password)

### wm-textarea (NC)
- **Defaults**: multiline true, numberOfLines 4, placeholder "Place your text"
- **Props**: placeholder, datavalue, maxchars, floatinglabel

### wm-number (NC)
- **Defaults**: keyboardType numeric, same sizing as wm-text
- **Props**: placeholder, datavalue, minvalue, maxvalue, step

### wm-currency (NC)
- **Props**: placeholder, datavalue, currency, minvalue, maxvalue, step

### wm-select (NC)
- **Defaults**: **minWidth: 160px**, padding: 12px, borderWidth: 1px, borderStyle: solid, borderRadius: 6px, backgroundColor: #ffffff, text.fontSize: 16px, popoverwidth: 240px
- **Built-in appearances**: `filled`, `outlined` (default)
- **OVERRIDE WHEN**:
  - Select is **inside a styled container** (pill row, card toolbar) → use the **Inline Select Override Template** from `token-schema.md` to neutralize ALL chrome: min-width, padding, border, background, radius, **and `arrow-button`** (background-color, padding, border-width, border-style, border-color). Missing arrow-button overrides leaves the dropdown chevron area with its own default background/border even when the rest of the select is transparent.
  - Select should **shrink to content** → override `min-width: "0px"` (default is 160px!)
  - Select is **borderless** → override `border.style: "none"`, `border.width: "0px"`
  - Select has **custom background** → override `background.color`
- **Quirks**:
  - **CRITICAL: `minWidth: 160px`** — The select ALWAYS renders at least 160px wide. For inline/embedded selects inside pill containers, you MUST override `min-width: "0px"` in the select token, or the select will blow out the container width.
  - The select has its own border (1px solid) and padding (12px) by default. When embedding a select inside a styled container (like a pill row), use the complete inline select override template.
  - The select always takes up `minWidth` space even if its content is shorter.
- **⚠️ MANDATORY: `datafield` prop**: When dataset items are objects (e.g., `{dataValue: "Option A"}`), `datafield` is REQUIRED. Without it, no options render. Set `datafield="dataValue" displayfield="dataValue"` for simple string-list variables.
- **Props**: dataset, datavalue, **datafield (REQUIRED)**, displayfield, placeholder

### wm-checkbox (NC)
- **Defaults**: icon 20x20, borderWidth 2, borderRadius 4, text marginLeft 8
- **Props**: caption, datavalue, checkedvalue, uncheckedvalue

### wm-checkboxset (NC)
- **Props**: dataset, datavalue, datafield, displayfield, itemsperrow

### wm-radioset (NC)
- **Defaults**: radiosetscroll true
- **Props**: dataset, datavalue, datafield, displayfield, itemsperrow, groupby

### wm-toggle (NC)
- **Defaults**: width 52px, height 32px, borderRadius 18px, bounceduration 300ms, slideduration 300ms, handlesizeon 1.5, handlesizeoff 1, handlesizebounce 1.6
- **Quirks**: Supports animated handle with scale and bounce. `toggleIcon="true"` shows check/close icons inside the handle. `showCheckIcon="true"` shows only check icon when ON. Handle scale animates between `handlesizeoff` (1x) and `handlesizeon` (1.5x) with a bounce to `handlesizebounce` (1.6x).
- **Props**: datavalue, checkedvalue(true), uncheckedvalue(false), toggleIcon(false), showCheckIcon(false)

### wm-switch (NC)
- **Quirks**: Renders as button group, NOT a toggle. Uses dataset for options.
- **Props**: dataset, datavalue, datafield

### wm-slider (NC)
- **Defaults**: min 0, max 100, step 1, range false
- **Props**: datavalue, minvalue, maxvalue, step

### wm-rating (NC)
- **Defaults**: maxvalue 5, padding `{space.2.value}` (8px), **showcaptions true**, icon.size: 32px, text.size: 32px
- **Foundation colors**:
  - Inactive/unfilled stars: `icon.color` = `{color.on-surface.@.value}` (dark #1D1B20)
  - Active/filled stars: `states.active.icon.color` = `{color.warning.@.value}` (gold #ffae00)
- **Quirks**:
  - If NO caption needed → MUST set `showcaptions="false"`.
  - **Star icons are 32px by default** — quite large. If design shows smaller stars, override `icon.size` in the rating token.
  - **Inactive star color is DARK by default** — Most designs show light gray unfilled stars. You almost always need to override `icon.color` to a light gray (e.g., `#D0D0D0ff`).
  - **Active star color is GOLD by default** — Only override `states.active.icon.color` if the design shows non-gold filled stars.
  - ❌ **NEVER use `activeStar.color` or `inactiveStar.color`** — these property paths do not exist. The correct paths are `icon.color` (inactive) and `states.active.icon.color` (active).
  - Icons: filled=wi-star, empty=wi-star-border.
- **Props**: datavalue, maxvalue, readonly, iconsize, showcaptions

### wm-date (NC)
- **Props**: datavalue, placeholder, datepattern, mindate, maxdate, outputformat

### wm-time (NC)
- **Props**: datavalue, placeholder, outputformat

### wm-datetime (NC)
- **Props**: datavalue, placeholder, outputformat

### wm-chips (NC)
- **Defaults**: searchable false, minchars 1, selectionmode "multiple", inputposition "last", **chip.borderRadius: 8px**, chip.minWidth: 80px, chip.minHeight: 32px, chip.borderWidth: 1px, **chip.elevation: 1 (Android shadow!)**, chip.paddingVertical: 4px, chip.paddingHorizontal: 4px, **chipLabel.fontSize: 14px**, chipLabel.fontWeight: 500
- **⚠️ USE FOR SELECTABLE PILL/FILTER ROWS**: Any horizontal row of pills/tags/filters where ONE item is visually selected (different bg color, text color) MUST use `wm-chips` with `selectionmode="single"`. NEVER decompose into `wm-list` + `wm-button` — buttons have no built-in selected state. Set `datavalue="<selected label>"` to pre-select the item shown in the design.
- **Active/selected state tokens**: `wm-chips` has built-in `states.active` tokens that style the selected chip:
  - `states.active.background-color` — selected chip background (e.g., `"#1A1A1Aff"` for dark)
  - `states.active.color` — selected chip text color (e.g., `"#FFFFFFff"` for white)
  - `states.active.item.border.color` — selected chip border color
  - These tokens make the selected state work automatically — no conditional class binding needed.
- **OVERRIDE WHEN**:
  - Design shows **flat chips without shadow** → override chip elevation/shadow (default `elevation: 1` adds shadow on Android)
  - Design shows **borderless chips** → override `chip.border.width: "0px"`
  - Design shows **smaller chips** → override `chip.min-width: "0px"`, `chip.min-height: "0px"`
  - Design shows **pill-shaped chips** → override `item.border.radius.@: "{radius.pill.value}"`
  - Design shows **selected chip with dark bg / white text** → override `states.active.background-color` and `states.active.color`
- **Common patterns**:
  - Filter row: `selectionmode="single"`, `datavalue="All"`, horizontal scrollable, pill-shaped
  - Category tabs: `selectionmode="single"`, outlined unselected, filled selected
  - Tag selection: `selectionmode="multiple"`, removable chips
- **⚠️ MANDATORY: `datafield` prop**: `datafield` is REQUIRED when dataset items are objects (e.g., `{dataValue: "All"}`). Without it, the widget **silently renders zero chips** — all items fail the internal value extraction and get dropped. ALWAYS set `datafield` to match the object key holding the value (e.g., `datafield="dataValue"`). Also set `displayfield` to the same key for the visible text.
- **Quirks**: Chips have their own border, padding, AND elevation shadow by default. The chip minimum dimensions (80x32) may not match the design. Override `chip.*` part tokens for custom chip sizing and styling. Default `selectionmode` is "multiple" — set to "single" for filter rows.
- **Props**: dataset, **datafield (REQUIRED)**, displayfield, placeholder, searchable, maxsize, selectediconclass(wm-sl-l sl-check), selectionmode(single|multiple), inputposition(last), datavalue

### wm-fileupload (NC)
- **Props**: caption, iconclass, contenttype

### wm-calendar (NC)
- **Props**: dataset, datavalue, eventstart, view(month)

---

## Data Widgets

### wm-list (C)
- **Defaults**: item.minHeight **56px**, item.padding **4px** all sides, **item.borderRadius: 6px**, **item.borderStyle: solid**, item.borderColor: primaryColor (#4263eb), **item.boxShadow: `1px 1px 1px rgba(0,0,0,0.08)`**, **item.backgroundColor: #ffffff** (white), navigation: 'None', pagesize: 20
- **Directional class defaults** (applied automatically by the runtime):
  - **Vertical lists** (`direction="column"`) → `app-vertical-list` adds: `item.marginBottom: 6px`, `item.width: 100%`
  - **Horizontal lists** (`direction="row"`) → `app-horizontal-list` adds: `item.marginRight: 6px`
- **Built-in appearances**: `default` (with shadow + white bg + rounded corners per item)
- **⚠️ CRITICAL LIMITATION — `item.*` tokens DO NOT WORK in React Native**:
  - The design token system generates CSS variables for `item.*` overrides (e.g., `--wm-list-item-background-color`), but `css-to-react-native-transform` CANNOT convert these to React Native inline styles. The `variants` object is EMPTY for `item.*` sub-part overrides at runtime.
  - **DO NOT put `item.*` in `list.json` mapping** — it has no effect and creates false confidence.
  - The item wrapper defaults (white bg, shadow, 6px borderRadius, 4px padding, 56px minHeight, 6px margins) **persist** regardless of tokens.
  - These can only be changed by overriding foundation-level theme variables (global, affects ALL lists) or custom page-level style registration (outside the token system).
- **OVERRIDE WHEN (CRITICAL — applies to MOST list usages)**:
  - Design shows **flat/clean items** → use the **Flat List Override Template** from `token-schema.md`: override list ROOT properties (`background.color`, `border.*`, `padding`) + create a `list-template` token with `background.color: transparent`. Style the content INSIDE `wm-listtemplate` to visually mask item wrapper defaults.
  - **IMPORTANT: The primary mechanism for flat lists is the `list-template` token** — `background.color: transparent` on the template root DOES work and is essential.
- **Quirks**:
  - MUST contain `wm-listtemplate` child. Items rendered from dataset, NOT static children.
  - **TWO layers of visual defaults**: The list component's `item` wrapper has shadow/bg/border/padding defaults (⚠️ cannot be overridden via per-appearance tokens in RN). The `wm-listtemplate` component ALSO has `root.backgroundColor: #ffffff` (CAN be overridden via `list-template` token). These are SEPARATE components.
  - **Tappable wrapper hardcoded styles**: Inside each item, a `Tappable` component applies `flexDirection: 'row'` (always) and `paddingRight` for horizontal/multi-col lists (= `item.marginRight || 4`). These cannot be overridden via tokens.
  - **`direction` uses `'row'`/`'column'`** (from AutoLayout) — NOT `'vertical'`/`'horizontal'`. Use `direction="column"` for vertical lists, `direction="row"` for horizontal scrollable lists.
  - **`spacing` is REMOVED** — use `gap="N"` instead (from AutoLayout). For item separation, use `gap="8"` on the list.
  - **List inherits ALL AutoLayout props** — `gap`, `alignment`, `wrap`, `columngap`, `overflow`, etc.
  - For visual separation between list items, use `gap="8"` combined with `item.border.width`/`item.border.color` tokens. Do NOT manually add dividers inside list templates.
  - **CRITICAL: Default pagination may hide items** — Without `navigation` and `pagesize` props, the list may paginate and only show a subset of items. When the design shows ALL items visible (no "load more", no pagination), ALWAYS set `navigation="None"` and `pagesize="N"` where N >= the number of visible items.
  - **Horizontal lists** — Use `direction="row"` for horizontal scrollable lists. **MUST set `hidehorizontalscrollbar="true"`** to prevent a visible scrollbar/scroll indicator from appearing at the bottom of the list. This default scrollbar rarely matches any design.
- **Props**: dataset, direction(column|row), gap(N|auto), alignment, itemsperrow, navigation(Scroll|On-Demand|None), pagesize, multiselect, **hidehorizontalscrollbar**(ALWAYS "true" for row lists), disableitemselect

### wm-listtemplate (C) — INSIDE wm-list ONLY — IS AN AUTO-LAYOUT CONTAINER
- **Defaults**: root.backgroundColor: **#ffffff** (white) — from `themeVariables.listHeaderBgColor`. This is a SEPARATE component (`app-list-template` class) with its own style resolution, independent from the parent `wm-list`'s `item` styles.
- **AUTO-LAYOUT (CRITICAL)**: `wm-listtemplate` supports ALL container auto-layout props: `direction`, `gap`, `alignment`, `width`, `height`, `padding`, `paddingtop`/`paddingright`/`paddingbottom`/`paddingleft`. It IS the layout container for list item content. **NEVER add a wrapper `wm-container` inside `wm-listtemplate` solely for row/column layout.** Put layout props directly on the `wm-listtemplate`. Only use inner `wm-container` for NESTED sub-layouts (e.g., a column group within a row template).
- **OVERRIDE WHEN (CRITICAL — applies to MOST list usages)**:
  - Design shows **flat/transparent list** → MUST add `class` and `variant` to `wm-listtemplate` and create a `list-template` token with `background.color: "transparent"`. Without this, even if the list item wrapper is transparent, the template root paints a white rectangle inside each item.
- **Quirks**:
  - ALWAYS add `class` and `variant` attributes: `class="list-template-<name>" variant="<name>"`
  - Extends `BaseProps` so it supports `classname` (mapped from `class` in markup)
  - The token file goes in `tokens/list-template/list-template.json` (component name is `list-template`, NOT `listTemplate`)
  - For horizontal lists, the runtime also applies `horizontal-list-template` class; for vertical lists, `vertical-list-template` class
  - The `list-template` token handles BOTH the background override (transparent for flat lists) AND visual styling (border, radius, padding) — combining what would otherwise require a wrapper container token
- **Props**: name (required), class, variant, showskeletonchildren(true), **direction**(row|column), **gap**(N|auto), **alignment**(all 9 fixed + 3 auto values), **width**(fill|hug|Npx|N%), **height**(fill|hug|Npx|N%), **padding**(N), paddingtop(N), paddingright(N), paddingbottom(N), paddingleft(N)

### wm-card (C)
- **Defaults**: image height 200px, **heading.backgroundColor: #dddddd (grey!)**, heading padding 8px, **root.width: 100%**, title.text.fontSize: 16px, title.text.lineHeight: 24px, subheading.text.fontSize: 12px, subheading.text.lineHeight: 18px
- **OVERRIDE WHEN**:
  - Design shows **white/custom header background** → override `heading.background.color` (default is #dddddd grey, NOT white!)
  - Design shows **different header padding** → override `heading.padding`
  - Design shows **fixed-width cards** → override root width
- **Quirks**:
  - MUST contain `wm-card-content`. Optional `wm-card-footer`. Header renders from props (title, subheading, iconclass, picturesource).
  - Card header has a grey background by default — this is one of the most frequently missed overrides.
  - Title and subheading have specific font sizes — override in `title.*` and `subheading.*` token parts if the design differs.
- **Props**: title, subheading, iconclass, picturesource

### wm-form (C)
- **Defaults**: itemsperrow {xs:1,sm:1,md:1,lg:1}, layoutposition "vertical"
- **Quirks**: Contains `wm-form-field` and `wm-form-action` children.
- **Props**: title, captionposition(top|left|floating), captionalign, method, dataset

### wm-form-field (NC)
- **Props**: key, displayname, type(string|number|date), widget(text|number|select|date|radioset|checkboxset|rating|toggle|chips|currency|textarea|slider), required, placeholder, dataset

### wm-form-action (NC)
- **Props**: caption, type(submit|reset|cancel), class, iconclass

### wm-liveform (C)
- Same as wm-form but for database CRUD operations
- **Props**: dataset, formdata

---

## Container / Layout Widgets

### wm-container (C)
- **Defaults**: root: {} (empty — no visual styles), content.flexDirection: column, gap: 4, direction: row, alignment: top-left, wrap: false
- **Built-in appearances**: `default` (transparent, no border), `outlined` (1px border, outline.variant color), `elevated` (shadow: elevation.1, radius: sm)
- **Quirks**:
  - MUST have all 7 mandatory attributes: name, class, direction, gap, alignment, width, height.
  - **Container root has NO built-in visual styles** — no background, no border, no padding, no shadow. ALL visual styling comes exclusively from design tokens. This is by design: containers are pure layout primitives.
  - The `content.flexDirection` defaults to `column` but is overridden by the markup `direction` attribute.
  - **Use containers instead of grid components** — For multi-column layouts, use `direction="row"` with children sized via `width` prop. NEVER use `wm-layoutgrid`/`wm-gridrow`/`wm-gridcolumn`.
  - **Scrollable containers** — Set `overflow="Scroll"` to wrap content in a ScrollView. Row direction scrolls horizontally, column direction scrolls vertically.
  - **Wrapping rows** — Set `wrap="true"` on row containers to enable flex wrapping. Use `columngap` to control vertical gap between wrapped rows.
  - **`fill` width in row parent** — Uses `flexGrow=1, flexShrink=1, minWidth=0` so siblings share space. In column parent, uses `alignSelf='stretch'`.
  - **`hug` width in row parent** — Uses `flexGrow=0, flexShrink=0, flexBasis='auto'` so content doesn't shrink. In column parent, uses `alignSelf='flex-start'`.
  - **All 9 alignment values work for both directions** — `top-left`, `top-center`, `top-right`, `middle-left`, `middle-center`, `middle-right`, `bottom-left`, `bottom-center`, `bottom-right`. With `gap="auto"`, use `start`/`center`/`end` instead.
- **Mandatory Props**: direction(row|column), gap(auto|N), alignment(9 fixed + 3 auto values), width(fill|hug|Npx|N%), height(fill|hug|Npx|N%)
- **Optional Props**: padding(N), paddingtop(N), paddingright(N), paddingbottom(N), paddingleft(N), overflow(No scrolling|Scroll), wrap(true|false), columngap(auto|N), position(relative|sticky|absolute|fixed), zindex(N), clipcontent(true|false), positionvalue("top right bottom left")
- **Fixed positioning (IMPORTANT)**: `wm-container` is the ONLY widget that supports `position="fixed"` + `positionvalue`. For ANY element that must stay fixed on screen (FAB buttons, floating CTAs, sticky overlays, bottom bars), wrap it in a container with these props. Other widgets like `wm-button`, `wm-label`, `wm-icon` do NOT have position props. `positionvalue` uses CSS shorthand `"top right bottom left"` with `auto` for unset edges (e.g., `"auto 16px 16px auto"` for bottom-right FAB). See `container-system.md` Pattern 12 for common patterns.
- **Padding**: Direct props on container markup — NOT an inline style violation. Use `padding="16"` for uniform inner spacing, or individual `paddingtop`/`paddingright`/`paddingbottom`/`paddingleft` for asymmetric padding. Direct props override design token padding. Use padding props to closely match the design's inner content spacing.

### wm-panel (C)
- **Defaults**: padding 12px, collapsible false, expanded true
- **Quirks**: Contains `wm-panel-content` and optional `wm-panel-footer`.
- **Props**: title, subheading, collapsible, expanded, iconclass, badgevalue

### wm-tabs (C)
- **Defaults**: defaultpaneindex 0, enablegestures true
- **Quirks**: MUST contain `wm-tabpane` children. Non-selected tabs lazy-loaded.
- **Props**: defaultpaneindex, enablegestures

### wm-tabpane (C)
- **Props**: title, iconclass

### wm-accordion (C)
- **Defaults**: defaultpaneindex 0, closeothers true
- **Quirks**: MUST contain `wm-accordionpane` children. Icons: expanded=wi-chevron-down, collapsed=wi-chevron-up.
- **Props**: defaultpaneindex, closeothers

### wm-accordionpane (C)
- **Props**: title, iconclass, badgevalue, badgetype

### wm-wizard (C)
- **Quirks**: MUST contain `wm-wizardstep` children.
- **Props**: defaultstep, cancelable, nextbtnlabel, previousbtnlabel, donebtnlabel

### wm-wizardstep (C)
- **Props**: title, iconclass, description

### ~~wm-layoutgrid / wm-gridrow / wm-gridcolumn~~ — BANNED
- **NEVER use these widgets.** For any grid/column layout, use `wm-container` with `direction="row"` and size children via `width` prop (e.g., `width="48%"` for 2-column, `width="32%"` for 3-column).

### wm-tile (C)
- Simple content wrapper

### wm-bottomsheet (C)
- **Defaults**: showonrender false, **bottomsheetheightratio 0.3** (NOT 0.5), modal true, expand false, bottomsheetexpandedheightratio 0.5, disableswipedownclose false, bottomsheetminimumheight 0.1
- **Quirks**:
  - Default height ratio is `0.3` (30% of screen), not 0.5.
  - `expand=true` enables expandable sheet with `bottomsheetexpandedheightratio` as max height.
  - `disableswipedownclose` prevents swipe-to-dismiss gesture.
  - `issticky` prevents scrolling within the sheet.
  - `enabledragsettle` allows partial drag dismissal.
- **Props**: showonrender, bottomsheetheightratio, expand, bottomsheetexpandedheightratio, modal, autoclose(outsideClick|disabled), disableswipedownclose, bottomsheetminimumheight, enabledragsettle, issticky

---

## Navigation Widgets

### wm-mobile-navbar (NC)
- **Defaults**: backbutton true, backbuttoniconclass `'wi wi-back'`, searchbuttoniconclass `'wm-sl-l sl-search'`
- **Quirks**: The `backbuttoniconclass` is `'wi wi-back'` (NOT `'wi wi-arrow-back'`). New `hideonscroll` prop hides navbar on scroll down.
- **Props**: title, backbutton, backbuttonlabel, backbuttoniconclass, leftnavpaneliconclass, searchbutton, searchbuttoniconclass, imgsrc, badgevalue, hideonscroll

### wm-mobile-tabbar (NC)
- **Defaults**: root.height: **80px**, menu.backgroundColor: **themeVariables.tabbarBackgroundColor** (typically WHITE), tabLabel.color: **themeVariables.tabbarTextColor** (dark), tabLabel.fontSize: 12px, tabLabel.fontWeight: 500, tabIcon.icon.fontSize: 24px, tabIcon.icon.color: **themeVariables.tabbarIconColor** (dark), activeTabItem.backgroundColor: **themeVariables.tabActiveBackgroundColor** (accent), activeTabLabel.fontWeight: 700, activeTabLabel.color: **themeVariables.tabLabelTextColor**
- **OVERRIDE WHEN (CRITICAL)**:
  - **Dark-themed pages** → **DO NOT USE `wm-mobile-tabbar`**. Its colors (background, text, icons) come from theme-level variables (`tabbarBackgroundColor`, `tabbarTextColor`, `tabbarIconColor`) that CANNOT be overridden via per-page design tokens. On a dark page, the tab bar will appear with a white/light background, creating a jarring mismatch. Use a custom container tab bar instead (see Pattern 8 in `container-system.md`).
  - **Custom styling needs** → If the design requires non-standard tab bar styling (gradient, custom icons, badges, unusual layout), use a custom container tab bar.
- **Quirks**: 
  - **MUST be placed outside `<wm-content>`, directly inside `<wm-page>`** — NOT inside the main wrapper or `wm-page-content`. The framework handles bottom positioning automatically.
  - **Theme-dependent colors** — All visual properties (background, text color, icon color, active state) are controlled by theme variables, NOT by per-page design tokens. This means `wm-mobile-tabbar` always matches the global theme, not the individual page design.
  - If you need a custom tab bar with container-based layout instead, use `wm-container` with `position="fixed" positionvalue="auto auto 0px auto"` and place it as the last child of the main wrapper inside `wm-page-content`.
- **Props**: dataset, itemlabel, itemicon, itemlink, morebuttoniconclass

### wm-menu (NC)
- **Defaults**: iconclass "fa fa-caret-down", animateitems "slide"
- **Props**: caption, iconclass, dataset, itemlabel, itemicon, itemlink

### wm-popover (C)
- **Defaults**: popoverwidth 240, popoverheight 360, autoopen false, autoclose "outsideClick", draghandle false
- **Quirks**: Use `type="dropdown"` for positioned dropdowns, `type="action-sheet"` for bottom sheets. Action-sheets support drag-to-dismiss via PanResponder. `draghandle="true"` shows a drag handle icon at the top.
- **Props**: caption, iconclass, type(action-sheet|dropdown), title, autoclose(outsideClick|disabled|always), draghandle(false), contentanimation

### wm-nav (NC)
- **Props**: dataset, itemlabel, itemlink, itemicon, itembadge, type(pills)

---

## Dialog Widgets

### wm-alertdialog (NC)
- **Props**: title, message, oktext, alerttype, iconclass

### wm-confirmdialog (NC)
- **Props**: title, message, oktext, canceltext, iconclass

### wm-dialog (C)
- **Defaults**: show false, modal true, showheader true, closable true
- **Quirks**: MUST contain `wm-dialogcontent`. Optional `wm-dialogactions`.
- **Props**: title, closable, modal, iconclass

---

## Advanced Widgets

### wm-carousel (C)
- **Defaults**: animationinterval 3 (seconds), controls "both", enablegestures true, stopatlast false, **slide.paddingHorizontal: 16px** (side gaps!), **slide.transform: scale(0.8)** (inactive slide shrink!), dotStyle.width: 10px, dotStyle.height: 10px, dotStyle.opacity: 0.6, activeDotStyle.opacity: 1, prevBtn/nextBtn.width: 48px, prevBtn/nextBtn.height: 48px, prevBtn/nextBtn.borderRadius: 48px
- **OVERRIDE WHEN (CRITICAL — most hero/feature carousels need these)**:
  - Design shows **full-bleed slides** (no visible "peek" of adjacent slides, no side gaps) → override `slide.padding: "0px"` and `slide.transform: "none"`. Without this, every slide has 16px horizontal padding and inactive slides scale to 80%, creating visible side gaps that rarely match the design.
  - Design shows **only dot indicators** (no prev/next arrows) → set `controls="indicators"` (default is `"both"` which adds large 48x48 circular arrow buttons)
  - Design shows **no controls at all** → set `controls="none"`
  - Design shows **custom dot size** → override `dotStyle.width`, `dotStyle.height`, `dotStyle.borderRadius`
  - Design shows **custom dot colors** → override `dotStyle.backgroundColor` and `activeDotStyle.backgroundColor`
- **Quirks**:
  - Contains `wm-carousel-template` children.
  - **`animationinterval` is in SECONDS** (not milliseconds). Default is `3` = 3 seconds.
  - **Inactive slides are scaled down to 0.8 by default** — this creates a "peek" effect where adjacent slides are partially visible and smaller. For full-bleed hero carousels (streaming apps, news feeds, promotional banners), you almost ALWAYS need to override this to `scale(1)` or `"none"`.
  - **Each slide has 16px horizontal padding by default** — this prevents slides from being edge-to-edge. Override `slide.padding` for full-bleed layouts.
  - Navigation dots are 10x10px by default. Override `dotStyle.*` part tokens for custom indicator sizing.
  - Prev/Next buttons are large (48x48) circles by default.
  - `stopatlast="true"` prevents infinite looping.
  - **For overlay text on carousel slides** — put a relative + absolute container pattern INSIDE the `wm-carousel-template` (see Pattern 13 in `container-system.md`).
- **Props**: dataset, type(static|dynamic), animation(auto|none), animationinterval(seconds), controls(both|navs|indicators|none), stopatlast, enablegestures

### wm-webview (NC)
- **Props**: src

### wm-video (NC)
- **Props**: mp4format, autoplay, controls, loop, videoposter

### wm-audio (NC)
- **Props**: mp3format, autoplay, controls, loop

### wm-lottie (NC)
- **Props**: source, autoplay, loop, speed

### wm-camera (NC)
- **Props**: capturetype(IMAGE), iconclass, caption

### wm-barcodescanner (NC)
- **Props**: barcodeformat(ALL), caption, iconclass
