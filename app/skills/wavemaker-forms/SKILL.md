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
  defaultmode="Edit" messagelayout="Inline"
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
| `on-change` | Change handler |
| `on-validate` | Custom validation handler |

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
| Root | `.app-form` | `--wm-form-*` |
| Header | `.app-form-header` | `--wm-form-header-*` |
| Body | `.app-form-body` | `--wm-form-body-*` |
| Footer | `.app-form-footer` | `--wm-form-footer-*` |
| Field | `.app-form-field` | `--wm-form-field-*` |
| Field error | `.app-form-field-error-msg` | `--wm-form-error-*` |
| Label | `.form-label` | `--wm-form-controls-label-*` |
| Input | `.app-input` | `--wm-form-controls-*` |

### Design Token Files for Forms

When generating form tokens, create files for:
- `form-wrapper/form-wrapper.json` — root, header, body, footer styling
- Individual field widget tokens (e.g., `text/text.json`, `select/select.json`) as needed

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

- Form wrapper tokens go in `form-wrapper/form-wrapper.json`
- Only create custom tokens when the design differs from foundation defaults
- Common overrides: header background, footer border, field spacing, error message color

For detailed architecture and runtime internals, see [references/form-architecture.md](references/form-architecture.md).
For concrete markup examples, see [references/form-markup-examples.md](references/form-markup-examples.md).
