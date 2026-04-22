---
name: wavemaker-forms
description: >
  WaveMaker Form and Dynamic Form widget system for React Native. Covers static forms
  (markup-declared fields), dynamic forms (metadata-driven fields), form fields, form actions,
  validation, submission, data binding, and styling. Use when generating WaveMaker form markup,
  creating form tokens, building dynamic forms from metadata, or when the user asks about
  "wm-form", "form fields", "form actions", "dynamic form", "form validation", "form submit",
  "metadata form", "form markup", or any form-related WaveMaker task. Also trigger alongside
  screenshot-to-wavemaker or figma-to-wavemaker when the design contains a form.
---

# WaveMaker Forms — Static & Dynamic

Generate correct WaveMaker form markup, design tokens, and variables. This skill covers both **static forms** (fields in markup) and **dynamic forms** (fields from metadata at runtime).

## When to Use This Skill

- Design contains a form (login, registration, profile edit, settings, data entry, search filters)
- User asks about `wm-form`, form fields, form actions, validation, submission
- User wants dynamic/metadata-driven forms
- Generating form markup from a screenshot or Figma design (use alongside screenshot-to-wavemaker)

## Quick Decision: Static vs Dynamic

| Use Static Form | Use Dynamic Form |
|---|---|
| Fields known at design time | Fields determined at runtime from API/metadata |
| Fixed field layout | Field list changes based on data/user role |
| Page-specific forms (login, profile) | Generic CRUD forms, configurable surveys |
| Full control over per-field styling | Programmatic field generation |

---

## 1. Static Form — Markup Structure

### Page Template

```xml
<wm-form name="myForm" title="Form Title" subheading="Optional subtitle"
  dataset="bind:Variables.myVar" formdata="bind:Variables.myVar.dataSet"
 messagelayout="Inline"
  postmessage="Saved successfully" errormessage="Save failed"
  on-beforesubmit="onBeforeSubmit($event, widget, formData)"
  on-success="onSuccess($event, widget, data)"
  on-error="onError($event, widget, data)">

  <!-- Fields go here — codegen wraps them in wm-form-body automatically -->
  <wm-form-field name="username" displayname="Username" widget="text"
    required="true" placeholder="Enter username" defaultvalue=""
    validationmessage="Username is required"></wm-form-field>

  <wm-form-field name="email" displayname="Email" widget="text"
    required="true" placeholder="Enter email"
    regexp="^[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+$"
    validationmessage="Invalid email format"></wm-form-field>

  <wm-form-field name="role" displayname="Role" widget="select"
    dataset="admin,editor,viewer" datafield="dataValue" displayfield="dataValue"
    required="true"></wm-form-field>

  <!-- Actions — codegen moves these into wm-form-footer -->
  <wm-form-action name="save" display-name="Save" type="submit"
    update-mode="true" iconclass="wi wi-check"></wm-form-action>
  <wm-form-action name="cancel" display-name="Cancel" type="cancel"
    update-mode="true"></wm-form-action>
</wm-form>
```

### Codegen Auto-Restructuring

The transpiler automatically restructures the form DOM:
1. **All `wm-form-action` nodes** are plucked from anywhere inside the form
2. **Remaining children** are wrapped in `<wm-form-body>`
3. **Actions** are placed inside `<wm-form-footer>`
4. You do NOT write `wm-form-body` or `wm-form-footer` manually — codegen creates them

### Form Props Reference

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `name` | string | — | Widget identifier (required) |
| `title` | string | — | Form heading |
| `subheading` | string | — | Subtitle below heading |
| `iconclass` | string | — | Icon next to title |
| `dataset` | bind | — | Bound variable for form data |
| `formdata` | bind | — | Pre-fill data for editing |
| `metadata` | bind | — | **Dynamic form**: field definitions array |
| `defaultmode` | `"Edit"` / `"View"` | — | Initial mode (Edit = updateMode, View = readonly) |
| `layoutposition` | `"vertical"` / `"horizontal"` | `"vertical"` | Label position relative to field |
| `captionposition` | `"floating"` | — | Floating labels on inputs |
| `itemsperrow` | responsive object | `{xs:1,sm:1,md:1,lg:1}` | Multi-column field layout |
| `messagelayout` | `"Inline"` / `"Toaster"` | `"Inline"` | Where to show success/error messages |
| `postmessage` | string | `"Data posted successfully"` | Success message |
| `errormessage` | string | `"An error occured..."` | Error message |
| `parentForm` | string | — | Name of parent form (nested forms) |

### Form Events

| Event | Signature | When |
|---|---|---|
| `on-beforesubmit` | `($event, widget, formData)` | Before submit — return false to cancel |
| `on-submit` | `($event, widget, formData)` | On submit (no dataset binding) |
| `on-success` | `($event, widget, data)` | After successful variable invoke |
| `on-error` | `($event, widget, error)` | After failed variable invoke |
| `on-result` | `($event, widget, data)` | After any result (success or error) |
| `on-beforerender` | `($metadata, widget)` | **Dynamic form only**: modify metadata before rendering |

---

## 2. Form Field — All Widget Types

### `wm-form-field` Props

| Prop | Purpose |
|---|---|
| `name` | Field identifier (maps to `dataoutput` key) |
| `displayname` | Label text |
| `widget` | Input widget type (see table below) |
| `required` | Validation: field is mandatory |
| `defaultvalue` | Initial value |
| `datavalue` | Current value (usually bound) |
| `placeholder` | Placeholder text |
| `validationmessage` | Custom error message |
| `regexp` | Regex validation pattern |
| `primaryKey` | Mark as primary key field |
| `generator` | `"assigned"` / `"auto"` — primary key generation |
| `readonly` | Read-only state |
| `dataset` | Options for select/radioset/checkboxset/chips |
| `datafield` | Value field in dataset |
| `displayfield` | Display field in dataset |
| `layoutposition` | `"horizontal"` for inline label+input |
| `iconclass` | Icon displayed inside the input chrome (e.g. `"wi wi-envelope"`) |
| `iconposition` | `"left"` / `"right"` — side of the input the icon sits on |
| `variant` | Appearance variant name for this field — maps to an entry under `appearances["variant-name"].mapping` in `form-controls/form-controls.json` |
| `on-change` | Change handler |
| `on-validate` | Custom validation handler |

**Variant emission rule:** when the design shows multiple fields with visibly distinct styling (e.g. one field has a different border, background, or label treatment from the others), give those fields a `variant` attribute and add a matching entry under `appearances` in `form-controls/form-controls.json`. Uniform fields (all fields look the same) need no `variant` — base `mapping` in `form-controls.json` is enough.

**Icon detection rule:** If the design shows an icon inside an input field (envelope on email, phone on mobile number, lock on password, search inside a search input), emit BOTH `iconclass` and `iconposition` on that `wm-form-field`. Do not silently drop the icon — the attribute exists for exactly this purpose.

### Supported Widget Types

| `widget` value | Rendered as | Key bindings from metadata |
|---|---|---|
| `text` | `wm-text` | `updateon`, `maxchars`, `type` (text/email/password) |
| `password` | `wm-text type="password"` | same as text |
| `textarea` | `wm-textarea` | `updateon`, `maxchars` |
| `number` | `wm-number` | `minvalue`, `maxvalue`, `displayValue` |
| `currency` | `wm-currency` | `minvalue`, `maxvalue` |
| `select` | `wm-select` | `dataset`, `displayfield`, `datafield` |
| `autocomplete` | `wm-search type="autocomplete"` | `dataset`, `searchkey`, `limit`, `displayimagesrc` |
| `chips` | `wm-chips` | `dataset`, `displayfield`, `datafield`, `maxsize` |
| `checkbox` | `wm-checkbox` | `caption`, `checkedvalue`, `uncheckedvalue` |
| `checkboxset` | `wm-checkboxset` | `dataset`, `displayfield`, `datafield` |
| `toggle` | `wm-toggle` | `checkedvalue`, `uncheckedvalue` |
| `switch` | `wm-switch` | `dataset`, `displayfield`, `datafield` |
| `radioset` | `wm-radioset` | `dataset`, `displayfield`, `datafield` |
| `date` | `wm-date` | `mindate`, `maxdate`, `datepattern`, `outputformat` |
| `time` | `wm-time` | `timepattern`, `outputformat` |
| `datetime` / `timestamp` | `wm-datetime` | all date + time bindings |
| `slider` | `wm-slider` | `minvalue`, `maxvalue`, `step`, `showmarkers` |
| `rating` | `wm-rating` | `dataset`, `maxvalue`, `showcaptions` |

### Composite Fields (Multiple Widgets in One Row)

A `wm-form-field` maps to exactly ONE input widget. Some designs need **two or more interactive widgets sitting horizontally under a single conceptual field** — the field reads as one thing to the user but requires more than one control. A plain `wm-form-field` cannot express this, and collapsing it into a single field silently drops the secondary widget.

**Detection rule — treat as a composite field when any of these are true:**
- Two interactive widgets sit side-by-side under one visual label
- One widget visually "prefixes" another (narrower selector on the left, wider input on the right, sharing a border or tight spacing)
- The widgets together produce a single logical value (a qualified value, a value with a unit, a value with a context)

**Pattern:** place a `<wm-container direction="row">` directly inside the form body, between regular `wm-form-field` elements and `wm-form-action` elements. Inside the container, emit each sub-widget as either a **standalone widget** or a **`wm-form-field`** depending on whether you need it in the form's dataoutput.

```xml
<wm-container name="composite_row" direction="row" gap="8" alignment="center" width="fill">
  <wm-select name="prefix_select"
    dataset="bind:Variables.prefixOptions.dataSet"
    datafield="code" displayfield="label"
    width="<narrower-%>">
  </wm-select>
  <wm-form-field name="main_input" displayname="" widget="<text|number>"
    placeholder="<extracted placeholder>"
    width="<wider-%>">
  </wm-form-field>
</wm-container>
```

**Rules:**

- A standalone widget (e.g. `wm-select`) inside the form body is NOT a `wm-form-field` — its value does NOT flow into the form's `dataoutput` automatically. Bind it to its own variable, or merge it into form data in `on-beforesubmit`
- Set `displayname=""` on the inner `wm-form-field` to suppress the duplicate label; place the visible label as a sibling `<wm-label>` above the container, or carry it on the container itself
- Token styling scope: the inner `wm-form-field` is styled by `form-controls/form-controls.json` (via `.app-input`); a standalone `wm-select` in this position is styled by its own `select/select.json` — this is the one case where a per-widget token file is valid inside a form
- The codegen restructuring rule (§1) still applies: `wm-form-action` nodes are hoisted to the footer; the composite container stays in the body alongside the other fields
- Widths on the two sub-widgets should reflect the design's visible proportions; do not hardcode 30/70

---

## 3. Form Actions

### Action Types

| `type` | Behavior | Button class |
|---|---|---|
| `submit` | Calls `form.submit()` → validate → invoke variable | `btn-primary` |
| `reset` | Calls `form.formreset()` — clears to defaults | — |
| `cancel` | Calls `form.cancel()` — switches to View mode | — |
| (custom) | Custom `action` expression | — |

### Action Visibility via `update-mode`

Actions show/hide based on the form's `isUpdateMode` state:
- `update-mode="true"` → visible when form is in **Edit** mode (Save, Cancel)
- `update-mode="false"` → visible when form is in **View** mode (Edit, Delete)

```xml
<wm-form-action name="save" display-name="Save" type="submit"
  update-mode="true" iconclass="wi wi-check"></wm-form-action>
<wm-form-action name="edit" display-name="Edit" type="button"
  update-mode="false" action="edit()"></wm-form-action>
```

### Proportional Action Layout

By default, multiple `wm-form-action` elements sit at auto width. **Detect when the design specifies explicit action widths** — the two (or more) buttons are clearly different widths, or the primary is visibly wider/narrower than the secondary, or the row together fills the form's width edge-to-edge.

When any of those hold, wrap the actions in a `<wm-container direction="row">` with a `width` attribute on each action that matches the design's visible proportions. The container is hoisted into `wm-form-footer` by codegen as a unit, preserving the proportional layout.

```xml
<wm-container name="action_row" direction="row" gap="<extracted-gap>" alignment="center" width="fill">
  <wm-form-action name="<secondary_action>" display-name="<label>" type="<cancel|reset|button>"
    update-mode="true" width="<narrower-%>">
  </wm-form-action>
  <wm-form-action name="<primary_action>" display-name="<label>" type="submit"
    update-mode="true" width="<wider-%>">
  </wm-form-action>
</wm-container>
```

**When NOT to wrap:**
- Single action → leave as a direct child of `wm-form`
- Stacked full-width actions → leave as direct children
- Multiple actions at equal auto width → leave as direct children

**Width extraction rule:** measure the actual width proportions from the design, do not use default 40/60 or 50/50 splits. If the design shows a clearly narrower secondary (≈40% vs ≈55%) vs a balanced layout (≈48% vs ≈48%), those are different layouts and should produce different widths.

---

## 4. Dynamic Form — Metadata-Driven

### How It Works

1. Form has `metadata` prop bound to a variable/expression
2. Codegen emits `generateComponent` prop that calls `dynamicForm()`
3. At runtime, `dynamicForm()` converts metadata → WM XML → transpiles → React elements
4. Result stored in `state.dynamicForm` and rendered alongside static children

### Metadata Array Format

Each entry is an object with form field properties as keys:

```json
[
  {
    "name": "firstName",
    "displayname": "First Name",
    "widget": "text",
    "required": "true",
    "placeholder": "Enter first name",
    "defaultvalue": "",
    "validationmessage": "First name is required"
  },
  {
    "name": "age",
    "displayname": "Age",
    "widget": "number",
    "required": "false",
    "minvalue": "0",
    "maxvalue": "150"
  },
  {
    "name": "country",
    "displayname": "Country",
    "widget": "select",
    "dataset": "USA,UK,India,Canada",
    "datafield": "dataValue",
    "displayfield": "dataValue",
    "required": "true"
  },
  {
    "name": "birthdate",
    "displayname": "Date of Birth",
    "widget": "date",
    "datepattern": "yyyy-MM-dd"
  }
]
```

### Dynamic Form Markup

```xml
<wm-form name="dynamicForm" title="Dynamic Form"
  metadata="bind:Variables.formMetadata.dataSet"
  on-beforerender="onBeforeRender($metadata, widget)"
  on-beforesubmit="onBeforeSubmit($event, widget, formData)"
  on-success="onSuccess($event, widget, data)">

  <!-- Static actions still work with dynamic forms -->
  <wm-form-action name="submit" display-name="Submit" type="submit"
    update-mode="true"></wm-form-action>
  <wm-form-action name="reset" display-name="Reset" type="reset"
    update-mode="true"></wm-form-action>
</wm-form>
```

### `on-beforerender` — Modify Fields at Runtime

```javascript
// Add/remove/modify fields before the dynamic form renders
function onBeforeRender($metadata, widget) {
  // Filter fields by user role
  return $metadata.filter(f => f.visibleTo.includes(currentRole));
}
```

### Multi-Column Dynamic Layout

Set `itemsperrow` for responsive multi-column:

```xml
<wm-form name="multiColForm" metadata="bind:Variables.formMeta.dataSet"
  itemsperrow="xs-1 sm-2 md-3 lg-3">
  ...
</wm-form>
```

The generator checks `itemsperrow` and when any breakpoint > 1, wraps fields in a container with `direction="row" wrap="true"` and per-field width.

---

## 5. Validation

### Built-in Validators

| Validator | How to set | Error key |
|---|---|---|
| Required | `required="true"` on form-field | `"required"` |
| Regex | `regexp="^pattern$"` on form-field | `"regexp"` |
| Widget-level | Widget's own validation (min/max, date ranges) | widget-specific |

### Validation Flow

1. **On field change**: `WmFormField.validateFormField()` runs sync validators, then async
2. **On submit**: `WmForm.validateFieldsOnSubmit()` checks all fields:
   - Empty required fields (excluding auto-generated primary keys)
   - Per-field `onValidate` callback
   - Each `formwidget.state.isValid`
3. If any field invalid → submit is blocked, error messages shown

### Cross-Field Validation

Fields can observe other fields via `observeOn` and re-validate when dependencies change.

---

## 6. Submission Flow

```
form.submit()
  → debounced handleSubmit (250ms)
  → cloneDeep(dataoutput)
  → validateFieldsOnSubmit()
  → onBeforesubmit callback (return false to cancel)
  → formSubmit(formData, successCb, errorCb)  [if dataset bound]
    OR onSubmit callback  [if no dataset]
  → onResultCb → onSuccess / onError
  → toggleMessage (Inline or Toast)
```

### Data Output

- `form.dataoutput` / `form.formdataoutput` — object with `{ fieldName: value }` for each field
- Updated on every field change via `updateDataOutput(key, value)`
- Nested forms merge into parent form's dataoutput

---

## 7. Form Styling

### Token Structure (form-wrapper)

| Part | CSS Class | Token prefix |
|---|---|---|
| Root | `.app-form` | `--wm-form-wrapper-*` |
| Header | `.app-form-header` | `--wm-form-header-*` |
| Header title | `.app-form-title` | `--wm-form-header-title-*` |
| Header subtitle | `.app-form-sub-title` | `--wm-form-header-sub-title-*` |
| Body | `.app-form-body` | `--wm-form-body-*` |
| Footer | `.app-form-footer` | `--wm-form-footer-*` |
| Field | `.app-form-field` | `--wm-form-field-*` |
| Field error | `.app-form-field-error-msg` | `--wm-form-error-*` |
| Label | `.form-label` | `--wm-form-controls-label-*` |
| Placeholder | `.app-*-place-holder-*`, `.app-select-placeholderText` | `--wm-form-controls-placeholder-color` |
| Input | `.app-input` | `--wm-form-controls-*` |
| Input (focused) | `.app-input-focused` | `--wm-form-controls-*` |
| Input (disabled) | `.app-input-disabled`, `.app-select-disabled` | `--wm-form-controls-*` |
| Floating label | `.app-*-with-label .app-text-*-flotaing-label` | `--wm-form-controls-floating-*` |

### Design Token Files for Forms

Every form output requires deciding which of these two files to generate. They are independent — generate one, both, or neither depending on what the design overrides.

| File | Root key | Controls | Generate when… |
|---|---|---|---|
| `form-wrapper/form-wrapper.json` | `"form"` | Form shell: background, padding, border, header, body, footer | Design overrides the form container's background, border, header/footer padding, or title color |
| `form-controls/form-controls.json` | `"form-controls"` | ALL input widgets: border, background, label, placeholder, focus/disabled states | Design specifies a custom input border color, input background, label color, placeholder color, or error text color |

**Both files are needed** for a typical branded form that has both a styled container AND styled inputs.

**Do NOT generate `text/text.json`, `select/select.json`, or other per-widget token files for form inputs.** Those files apply to standalone widgets used outside forms. Inside a `<wm-form>`, all input styling goes through `form-controls/form-controls.json`. The only exception is a `<wm-select>` used as an inline country-code/prefix picker embedded in a container alongside an input — that is a standalone select, not a form-field, and uses `select/select.json`.

### Design Property → Token Path Mapping

When a design spec / layout plan lists custom input styling values, map each property to its exact token path in `form-controls/form-controls.json`. **Only include paths where the design value differs from the foundation default** — omit everything that matches the default.

| Design property | Token path in `form-controls.json` | Type |
|---|---|---|
| Input background | `mapping.background` | `color` |
| Input text color | `mapping.color` | `color` |
| Input border color | `mapping.border.color` | `color` |
| Input border radius | `mapping.border.radius` | `radius` |
| Input border width | `mapping.border.width` | `space` |
| Input border style | `mapping.border.style` | `style` |
| Input min height | `mapping.min-height` | `space` |
| Input padding | `mapping.padding` | `space` |
| Input font size | `mapping.font.size` | `font` |
| Input font weight | `mapping.font.weight` | `font` |
| Placeholder color | `mapping.placeholder.color` | `color` |
| Label color | `mapping.label.color` | `color` |
| Label font size | `mapping.label.font.size` | `font` |
| Label font weight | `mapping.label.font.weight` | `font` |
| Label margin (vertical) | `mapping.label.margin.vertical` | `space` |
| Floating label color | `mapping.floating.color` | `color` |
| Focused border color | `mapping.states.focused.border.color` | `color` |
| Focused border width | `mapping.states.focused.border.width` | `space` |
| Focused background | `mapping.states.focused.background` | `color` |
| Disabled background | `mapping.states.disabled.background` | `color` |
| Disabled border color | `mapping.states.disabled.border.color` | `color` |
| Disabled opacity | `mapping.states.disabled.opacity` | `radius` |
| Error border color | `appearances["error"].mapping.border.color` | `color` |
| Error text color | `appearances["error"].mapping.color` | `color` |

For form shell properties (`form-wrapper.json`), the analogous mapping is in the property-structure reference at [references/form-token-schema.md](references/form-token-schema.md).

### Token Generation Completeness Checklist

Before finalising `form-controls/form-controls.json`, verify each row — either a value was captured, or it matches the foundation default and was intentionally omitted:

```
[ ] input background        — captured / matches default
[ ] input text color        — captured / matches default
[ ] input border color      — captured / matches default
[ ] input border radius     — captured / matches default
[ ] input border width      — captured / matches default
[ ] input min-height        — captured / matches default
[ ] label color             — captured / matches default
[ ] label font size         — captured / matches default
[ ] placeholder color       — captured / matches default
[ ] focused border color    — captured / matches default
[ ] focused border width    — captured / matches default
[ ] error color             — captured (as appearances["error"] variant) / matches default
[ ] disabled state          — captured / matches default
```

**Error tokens go in an appearances variant, never in base mapping.** If the design specifies an error text or border color, place it under `appearances["error"].mapping` in `form-controls/form-controls.json`. Do NOT add `variant="error"` or any error-related attribute to `wm-form-field` in the markup — the form handles error display via its own validation system.

### CRITICAL: form-wrapper.json Top-Level Key

> **The top-level key in `form-wrapper/form-wrapper.json` is `"form"` — NOT `"form-wrapper"`.**

The filename is `form-wrapper.json` but the JSON root object uses `"form"` as its key. Always use `"form"`, never `"form-wrapper"`.

### CRITICAL: Variant Class Naming in Markup

When emitting a `variant` attribute, the `class` attribute follows the **`<root-key>-<variant-name>`** pattern — where `<root-key>` is the JSON root key of the token file that holds the appearance. The class prefix comes from the root key, NEVER from the filename.

| Widget | Token file | Root key | `variant` | Correct `class` | Wrong `class` |
|---|---|---|---|---|---|
| `<wm-form>` | `form-wrapper.json` | `"form"` | `login` | `form-login` | `form-wrapper-login` |
| `<wm-form-field>` | `form-controls.json` | `"form-controls"` | `email` | `form-controls-email` | `form-field-email` |

Do not pattern-match the JSON filename into the class name. `form-wrapper.json` → prefix `form`. `form-controls.json` → prefix `form-controls`. Always read the root key in the JSON.

For the full property structure, correct types, and worked examples see [references/form-token-schema.md](references/form-token-schema.md).

### Key Foundation Defaults

- Header title: `h4` font size, weight 700
- Header subtitle: `h6` font size, weight 500
- Footer: top border (`color.outline.variant`)
- Body: transparent background, `space.1` padding
- Input min-height: 48px, min-width: 160px
- Form-action buttons: default WM button styling (pill shape, 12/24 padding)

---

## 8. Integration with Screenshot-to-WaveMaker

When a screenshot contains a form, apply these rules IN ADDITION to the standard screenshot-to-wavemaker workflow:

### Form Detection Checklist

- Input fields (text boxes, dropdowns, date pickers) → `wm-form` + `wm-form-field`
- Submit/Save/Cancel buttons at the bottom → `wm-form-action`
- Labels paired with inputs → `displayname` on `wm-form-field`
- Grouped input section with a title → `wm-form` with `title`

### ⚠️ Expanded Form Detection — Don't Miss These

Forms aren't always obvious. The AI frequently decomposes these into containers + loose widgets. **These are ALL forms:**

| If You See This... | ...It's a Form |
|---|---|
| Phone number field + "Continue" button | Login/auth form |
| Email + password + "Sign in" / "Log in" button | Login form |
| Single text field + "Send" / "Submit" / "Next" button | Form (even 1 field!) |
| Country selector + phone input + "Continue" button | Login form with 2 fields |
| Name + email + password + "Sign up" / "Register" button | Registration form |
| Toggles/switches grouped with a "Save" button | Settings form |
| Payment fields + "Pay" / "Place order" button | Checkout form |
| Multiple filters + "Apply" / "Search" button | Filter form |
| Profile fields + "Update" / "Save changes" button | Edit form |
| Invite code / OTP field + "Verify" / "Submit" button | Verification form |

**Decision rule**: ≥1 input widget + ≥1 submit-like button = `wm-form`. Period. The submit-like button includes: Continue, Save, Submit, Sign in, Log in, Send, Apply, Next, Pay, Done, Register, Sign up, Create account, Update, Confirm, Verify.

**Hybrid screens**: When a form coexists with non-form elements (social login buttons, "or" dividers, OAuth options, promotional sections), the `wm-form` wraps ONLY the input fields + submit button. Non-form elements go outside as sibling containers.

### Markup Generation Rules for Forms

1. **Wrap ALL input fields in `wm-form`** — never place form inputs as loose widgets
2. **Use `wm-form-field`** for each input — set the correct `widget` type
3. **Use `wm-form-action`** for buttons — NOT standalone `wm-button` widgets
4. **Set `update-mode`** on actions to control Edit/View visibility
5. **Match `widget` type to the visual**: text input → `text`, dropdown → `select`, toggle → `toggle`, calendar icon → `date`, star rating → `rating`, phone input → `text`
6. **Required fields** — if design shows asterisks or "required" text, set `required="true"`
7. **Placeholders** — extract placeholder text from the design
8. **Default values** — if inputs show pre-filled values, set `defaultvalue`
9. **Helper text** — text below the form (e.g., "We'll call or text to confirm...") goes OUTSIDE the form as a sibling `wm-label`, not inside it

### Token Generation for Forms

- **MANDATORY: Global Token First** — Every token value MUST use a foundation token reference when one exists (`{space.*.value}`, `{radius.*.value}`, `{border.width.*.value}`, `{border.style.solid.value}`, `{color.transparent.@.value}`, `{font.weight.*.value}`, etc.). Static/literal values are LAST RESORT only. See `form-token-schema.md` for the complete lookup.
- Form wrapper tokens go in `form-wrapper/form-wrapper.json`
- Only create custom tokens when the design differs from foundation defaults
- Common overrides: header background, footer border, field spacing, error message color
- **Shorthand support**: `padding`, `border.width`, and `border.radius` support CSS shorthand (1, 2, or 4 values). For single-side borders use `"{border.width.0.value} {border.width.0.value} {border.width.1.value} {border.width.0.value}"`. NEVER use longhand sub-properties.

For detailed architecture and runtime internals, see [references/form-architecture.md](references/form-architecture.md).
For concrete markup examples, see [references/form-markup-examples.md](references/form-markup-examples.md).

---

## 9. Form-Field & Form-Controls Styling

Two token files govern form styling. `form-wrapper/form-wrapper.json` (root key `"form"`) styles the form shell. `form-controls/form-controls.json` (root key `"form-controls"`) styles every input widget — text, number, textarea, select, checkbox, radioset, toggle — plus labels, placeholders, and focus/disabled states.

**How overrides work in each file:**
- `form-wrapper` — `<wm-form>` takes a `variant` attribute; overrides go under `appearances["variant-name"].mapping`. Do NOT write meta or base mapping — only what differs per variant.
- `form-controls` — `<wm-form-field>` also takes a `variant` attribute. Use the base `mapping` for styling that applies uniformly to all fields, AND `appearances["variant-name"].mapping` for per-variant overrides when fields need distinct styling. Only include properties that differ from defaults.

**Floating label rules:** Supported on `text`, `password`, `number`, `textarea`, `date`, `time`, `datetime`, `currency`. NOT supported on `select`, `checkbox`, `radioset`, `toggle`. Enabled via `captionposition="floating"` on `<wm-form>`. Note: the LESS class has a typo — `flotaing` not `floating` — do not correct it.

For the complete property structure, correct token types, and a worked example for each file see [references/form-token-schema.md](references/form-token-schema.md).
