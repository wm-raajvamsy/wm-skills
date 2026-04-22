# WaveMaker Variable JSON Schema

## Template

```json
{
  "<variableName>": {
    "_id": "wm-<name>-<category>-<13-digit-random>",
    "name": "<variableName>",
    "owner": "Page",
    "category": "<category>",
    "dataBinding": [],
    "dataSet": "<dataSet>",
    "type": "<type>",
    "isList": false,
    "twoWayBinding": false,
    "saveInPhonegap": false
  }
}
```

## Properties

| Property | Required | Description |
|---|---|---|
| `_id` | Yes | `wm-{name}-{category}-{13digitRandom}` |
| `name` | Yes | Variable name (camelCase) |
| `owner` | Yes | `Page` (page-scoped) or `App` (app-scoped) |
| `category` | Yes | `wm.Variable` for model, `wm.ServiceVariable` for API |
| `dataBinding` | Yes | Array of bindings to other variables (usually `[]`) |
| `dataSet` | Yes | The data — shape depends on `type` and `isList` |
| `type` | Yes | `string`, `number`, `boolean`, `date`, `entry` |
| `isList` | Yes | `true` if dataSet is an array, `false` if single value |
| `twoWayBinding` | Yes | `false` (default) |
| `saveInPhonegap` | Yes | `false` (default) |

## Type → DataSet Shape

### string (single)
```json
{ "dataSet": { "dataValue": "hello" }, "type": "string", "isList": false }
```

### string (list) — for dropdowns, radio options
```json
{ "dataSet": [{ "dataValue": "Option A" }, { "dataValue": "Option B" }, { "dataValue": "Option C" }], "type": "string", "isList": true }
```

### number (single)
```json
{ "dataSet": { "dataValue": 42 }, "type": "number", "isList": false }
```

### boolean (single)
```json
{ "dataSet": { "dataValue": true }, "type": "boolean", "isList": false }
```

### date (single)
```json
{ "dataSet": { "dataValue": "2024-01-15" }, "type": "date", "isList": false }
```

### entry (single object) — for form data, card data
```json
{ "dataSet": { "name": "John", "email": "john@example.com", "role": "Admin" }, "type": "entry", "isList": false }
```

### entry (list of objects) — for lists, tables, carousels
```json
{
  "dataSet": [
    { "id": 1, "name": "Product A", "price": 29.99, "image": "url", "description": "..." },
    { "id": 2, "name": "Product B", "price": 49.99, "image": "url", "description": "..." }
  ],
  "type": "entry",
  "isList": true
}
```

## Categories

| Category | Use Case |
|---|---|
| `wm.Variable` | Static/model data (strings, objects, lists, form data) |
| `wm.ServiceVariable` | REST API calls (requires service, operation, controller) |
| `wm.LiveVariable` | Database CRUD (requires liveSource, operation, type) |
| `wm.NavigationVariable` | Page navigation |
| `wm.DeviceVariable` | Camera, barcode, location, contacts |
| `wm.TimerVariable` | Scheduled/repeating actions |

## Binding Syntax in Markup

```xml
<!-- Single value -->
<wm-label caption="bind:Variables.userName.dataSet.dataValue"></wm-label>
<wm-text datavalue="bind:Variables.userInput.dataSet.dataValue"></wm-text>
<wm-button show="bind:Variables.isVisible.dataSet.dataValue"></wm-button>

<!-- Entry fields -->
<wm-label caption="bind:Variables.userData.dataSet.name"></wm-label>
<wm-picture picturesource="bind:Variables.userData.dataSet.avatar" width="48px" height="48px"></wm-picture>

<!-- List → data widget -->
<wm-list dataset="bind:Variables.productList.dataSet"></wm-list>
<wm-select dataset="bind:Variables.categoryOptions.dataSet" datafield="dataValue" displayfield="dataValue"></wm-select>
<wm-radioset dataset="bind:Variables.genderOptions.dataSet" datafield="dataValue" displayfield="dataValue"></wm-radioset>
<wm-checkboxset dataset="bind:Variables.tagOptions.dataSet" datafield="dataValue" displayfield="dataValue"></wm-checkboxset>
<wm-chips dataset="bind:Variables.skillOptions.dataSet" datafield="dataValue" displayfield="dataValue"></wm-chips>
<wm-carousel dataset="bind:Variables.slides.dataSet"></wm-carousel>

<!-- ⚠️ CRITICAL: datafield/displayfield are REQUIRED for chips, select, radioset, checkboxset, switch.
     They MUST match the field names in the variable's dataSet objects.
     Missing datafield = widget silently renders EMPTY (no error shown).
     For string-list variables using {dataValue: "..."} objects, use datafield="dataValue" displayfield="dataValue". -->

<!-- List item fields (inside wm-listtemplate) -->
<wm-label caption="bind:Variables.productList.dataSet[$i].name"></wm-label>
<wm-picture picturesource="bind:Variables.productList.dataSet[$i].image" width="100%" height="200px"></wm-picture>
```

## Complete Example — E-Commerce Page

```json
{
  "productList": {
    "_id": "wm-productList-wm.Variable-1696332314213",
    "name": "productList",
    "owner": "Page",
    "category": "wm.Variable",
    "dataBinding": [],
    "dataSet": [
      { "id": 1, "name": "Wireless Headphones", "price": 149.99, "rating": 4.5, "image": "https://images.pexels.com/photos/3394650/pexels-photo-3394650.jpeg", "category": "Electronics" },
      { "id": 2, "name": "Running Shoes", "price": 89.99, "rating": 4.2, "image": "https://images.pexels.com/photos/2529148/pexels-photo-2529148.jpeg", "category": "Sports" },
      { "id": 3, "name": "Backpack", "price": 59.99, "rating": 4.7, "image": "https://images.pexels.com/photos/1294731/pexels-photo-1294731.jpeg", "category": "Accessories" }
    ],
    "type": "entry",
    "isList": true,
    "twoWayBinding": false,
    "saveInPhonegap": false
  },
  "categoryOptions": {
    "_id": "wm-categoryOptions-wm.Variable-1696332415827",
    "name": "categoryOptions",
    "owner": "Page",
    "category": "wm.Variable",
    "dataBinding": [],
    "dataSet": [
      { "dataValue": "All" },
      { "dataValue": "Electronics" },
      { "dataValue": "Sports" },
      { "dataValue": "Accessories" }
    ],
    "type": "string",
    "isList": true,
    "twoWayBinding": false,
    "saveInPhonegap": false
  },
  "searchQuery": {
    "_id": "wm-searchQuery-wm.Variable-1696332516934",
    "name": "searchQuery",
    "owner": "Page",
    "category": "wm.Variable",
    "dataBinding": [],
    "dataSet": { "dataValue": "" },
    "type": "string",
    "isList": false,
    "twoWayBinding": false,
    "saveInPhonegap": false
  },
  "isFilterVisible": {
    "_id": "wm-isFilterVisible-wm.Variable-1696332618041",
    "name": "isFilterVisible",
    "owner": "Page",
    "category": "wm.Variable",
    "dataBinding": [],
    "dataSet": { "dataValue": false },
    "type": "boolean",
    "isList": false,
    "twoWayBinding": false,
    "saveInPhonegap": false
  }
}
```
