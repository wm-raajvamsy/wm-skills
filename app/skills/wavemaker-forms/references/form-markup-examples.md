# Form Markup Examples

Concrete, copy-ready examples for common form patterns.

## Token File: form-wrapper/form-wrapper.json — Correct Structure

> **IMPORTANT**: The top-level JSON key is `"form"`, NOT `"form-wrapper"`.
> The file is named `form-wrapper.json` but the root object key is always `"form"`.
> This matches the canonical WaveMaker Foundation CSS token source.

```json
{
  "form": {
    "appearances": {
      "login": {
        "mapping": {
          "background": { "value": "{color.transparent.@.value}", "type": "color" },
          "padding":    { "value": "{space.0.value}", "type": "space" },
          "border": {
            "width":  { "value": "{border.width.0.value}", "type": "space" },
            "style":  { "value": "none", "type": "radius" },
            "color":  { "value": "{color.transparent.@.value}", "type": "color" },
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

**Wrong — never generate this:**
```json
{ "form-wrapper": { "appearances": { ... } } }
```

**Appearance class name:** Use `form-<appearance-name>` for the form wrapper in the markup when using custom styles.

---

## Example 1: Login Form

```xml
<wm-form name="loginForm" title="Welcome Back" subheading="Sign in to continue"
  captionposition="floating" messagelayout="Inline"
  on-beforesubmit="onLogin($event, widget, $data)">

  <wm-form-field name="email" displayname="Email" widget="text"
    required="true" placeholder="Enter your email"
    regexp="^[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+$"
    validationmessage="Please enter a valid email"></wm-form-field>

  <wm-form-field name="password" displayname="Password" widget="password"
    required="true" placeholder="Enter your password"
    validationmessage="Password is required"></wm-form-field>

  <wm-form-action name="login" display-name="Sign In" type="submit"
    update-mode="true" class="btn-primary"></wm-form-action>
</wm-form>
```

## Example 2: Profile Edit Form (Multi-Column)

```xml
<wm-form name="profileForm" title="Edit Profile"
  formdata="bind:Variables.userProfile.dataSet"
  dataset="bind:Variables.userProfile"
  itemsperrow="xs-1 sm-2 md-2 lg-2"
  messagelayout="Toaster" postmessage="Profile updated!"
  on-success="onProfileSaved($event, widget, $data)">

  <wm-form-field name="firstName" displayname="First Name" widget="text"
    required="true" placeholder="First name"></wm-form-field>

  <wm-form-field name="lastName" displayname="Last Name" widget="text"
    required="true" placeholder="Last name"></wm-form-field>

  <wm-form-field name="email" displayname="Email" widget="text"
    required="true" readonly="true"></wm-form-field>

  <wm-form-field name="phone" displayname="Phone" widget="text"
    placeholder="Phone number"></wm-form-field>

  <wm-form-field name="country" displayname="Country" widget="select"
    dataset="bind:Variables.countries.dataSet"
    datafield="code" displayfield="name"
    required="true"></wm-form-field>

  <wm-form-field name="birthDate" displayname="Date of Birth" widget="date"
    datepattern="MM/dd/yyyy"></wm-form-field>

  <wm-form-field name="bio" displayname="Bio" widget="textarea"
    placeholder="Tell us about yourself" maxchars="500"></wm-form-field>

  <wm-form-action name="save" display-name="Save Changes" type="submit"
    update-mode="true" iconclass="wi wi-check"></wm-form-action>
  <wm-form-action name="cancel" display-name="Cancel" type="cancel"
    update-mode="true"></wm-form-action>
</wm-form>
```

## Example 3: Dynamic Form from Metadata

### Metadata Variable

```json
{
  "name": "formMetadata",
  "_id": "wm-formMeta-wm.Variable-1234567890123",
  "type": "wm.Variable",
  "isList": true,
  "dataBinding": {},
  "dataSet": [
    {
      "name": "fullName",
      "displayname": "Full Name",
      "widget": "text",
      "required": "true",
      "placeholder": "Enter full name",
      "validationmessage": "Name is required"
    },
    {
      "name": "email",
      "displayname": "Email Address",
      "widget": "text",
      "required": "true",
      "placeholder": "you@example.com",
      "regexp": "^[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+$",
      "validationmessage": "Invalid email"
    },
    {
      "name": "department",
      "displayname": "Department",
      "widget": "select",
      "dataset": "Engineering,Design,Marketing,Sales,HR",
      "datafield": "dataValue",
      "displayfield": "dataValue",
      "required": "true"
    },
    {
      "name": "startDate",
      "displayname": "Start Date",
      "widget": "date",
      "datepattern": "yyyy-MM-dd",
      "required": "true"
    },
    {
      "name": "experienceLevel",
      "displayname": "Experience Level",
      "widget": "rating",
      "maxvalue": "5",
      "required": "false"
    },
    {
      "name": "receiveUpdates",
      "displayname": "Receive Email Updates",
      "widget": "toggle",
      "checkedvalue": "true",
      "uncheckedvalue": "false",
      "defaultvalue": "true"
    },
    {
      "name": "notes",
      "displayname": "Additional Notes",
      "widget": "textarea",
      "placeholder": "Any additional information...",
      "maxchars": "1000"
    }
  ]
}
```

### Dynamic Form Markup

```xml
<wm-form name="employeeForm" title="New Employee"
  metadata="bind:Variables.formMetadata.dataSet"
  messagelayout="Inline"
  on-beforerender="filterFieldsByRole($metadata, widget)"
  on-beforesubmit="validateEmployee($event, widget, $data)"
  on-success="onEmployeeCreated($event, widget, $data)">

  <wm-form-action name="submit" display-name="Create Employee" type="submit"
    update-mode="true" iconclass="fa fa-plus"></wm-form-action>
  <wm-form-action name="reset" display-name="Clear" type="reset"
    update-mode="true"></wm-form-action>
</wm-form>
```

## Example 4: Horizontal Layout Form

```xml
<wm-form name="settingsForm" title="Settings"
  layoutposition="horizontal"
  on-beforesubmit="saveSettings($event, widget, $data)">

  <wm-form-field name="language" displayname="Language" widget="select"
    dataset="English,Spanish,French,German,Japanese"
    datafield="dataValue" displayfield="dataValue"
    defaultvalue="English"></wm-form-field>

  <wm-form-field name="timezone" displayname="Timezone" widget="select"
    dataset="UTC,EST,PST,IST,JST"
    datafield="dataValue" displayfield="dataValue"></wm-form-field>

  <wm-form-field name="notifications" displayname="Email Notifications"
    widget="toggle" defaultvalue="true"></wm-form-field>

  <wm-form-field name="theme" displayname="Theme" widget="radioset"
    dataset="Light,Dark,System"
    datafield="dataValue" displayfield="dataValue"
    defaultvalue="System"></wm-form-field>

  <wm-form-action name="save" display-name="Save Settings" type="submit"
    update-mode="true"></wm-form-action>
</wm-form>
```

## Example 5: Nested Form (Address inside User Form)

```xml
<wm-form name="userForm" title="User Registration"
 dataset="bind:Variables.createUser"
  on-success="onUserCreated($event, widget, $data)">

  <wm-form-field name="name" displayname="Full Name" widget="text"
    required="true"></wm-form-field>

  <wm-form-field name="email" displayname="Email" widget="text"
    required="true"></wm-form-field>

  <!-- Nested address form — its dataoutput merges into parent -->
  <wm-form name="addressForm" parentForm="userForm" title="Address"
    dataset="bind:Variables.createAddress">

    <wm-form-field name="street" displayname="Street" widget="text"
      required="true"></wm-form-field>

    <wm-form-field name="city" displayname="City" widget="text"
      required="true"></wm-form-field>

    <wm-form-field name="zipCode" displayname="Zip Code" widget="text"
      required="true"></wm-form-field>
  </wm-form>

  <wm-form-action name="register" display-name="Register" type="submit"
    update-mode="true"></wm-form-action>
</wm-form>
```

## Example 6: Form with Edit/View Mode Toggle

```xml
<wm-form name="contactForm" title="Contact Details"
  formdata="bind:Variables.selectedContact.dataSet"
  dataset="bind:Variables.updateContact"
  defaultmode="View" messagelayout="Toaster">

  <wm-form-field name="name" displayname="Name" widget="text"
    required="true"></wm-form-field>

  <wm-form-field name="email" displayname="Email" widget="text"
    required="true"></wm-form-field>

  <wm-form-field name="phone" displayname="Phone" widget="text"></wm-form-field>

  <!-- View mode actions -->
  <wm-form-action name="edit" display-name="Edit" type="button"
    update-mode="false" action="edit()" iconclass="fa fa-pencil"></wm-form-action>

  <!-- Edit mode actions -->
  <wm-form-action name="save" display-name="Save" type="submit"
    update-mode="true" iconclass="wi wi-check"></wm-form-action>
  <wm-form-action name="cancel" display-name="Cancel" type="cancel"
    update-mode="true"></wm-form-action>
</wm-form>
```

## Metadata Field Properties — Complete Reference

Every key in a metadata object maps directly to a `wm-form-field` attribute:

| Key | Required | Example | Purpose |
|---|---|---|---|
| `name` | Yes | `"firstName"` | Field identifier, dataoutput key |
| `displayname` | Yes | `"First Name"` | Label text |
| `key` | Yes | `"firstName"` | Alternative field identifier |
| `widget` | Yes | `"text"` | Widget type (see SKILL.md §2) |
| `required` | No | `"true"` | Validation |
| `defaultvalue` | No | `"John"` | Pre-filled value |
| `placeholder` | No | `"Enter name"` | Input placeholder |
| `validationmessage` | No | `"Name required"` | Custom error |
| `regexp` | No | `"^[A-Z].*"` | Regex validation |
| `readonly` | No | `"true"` | Disables editing |
| `disabled` | No | `"true"` | Disables field |
| `dataset` | No | `"A,B,C"` | Options for select/radio/chips |
| `datafield` | No | `"dataValue"` | Value field in dataset |
| `displayfield` | No | `"dataValue"` | Display field in dataset |
| `minvalue` | No | `"0"` | For number/currency/slider |
| `maxvalue` | No | `"100"` | For number/currency/slider/rating |
| `maxchars` | No | `"255"` | Max characters for text/textarea |
| `datepattern` | No | `"yyyy-MM-dd"` | For date/datetime fields |
| `timepattern` | No | `"HH:mm"` | For time/datetime fields |
| `outputformat` | No | `"yyyy-MM-dd"` | Output format for date/time |
| `step` | No | `"0.5"` | For slider |
| `checkedvalue` | No | `"yes"` | For checkbox/toggle |
| `uncheckedvalue` | No | `"no"` | For checkbox/toggle |
| `caption` | No | `"I agree"` | For checkbox label |
| `showcaptions` | No | `"false"` | For rating |
| `updateon` | No | `"blur"` | When to trigger change (text/textarea) |
