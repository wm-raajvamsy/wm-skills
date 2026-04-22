---
name: figma-to-wm-variables
description: >
  Generate WaveMaker variable JSON for data widgets from a Figma design URL. Use this skill when the
  user wants WaveMaker variables, model variables, variable JSON, dataset bindings, or variable
  definitions from a Figma design. Trigger phrases: "generate variables from Figma", "create WM
  variables", "Figma to variables", "generate variable JSON", "create dataset variables", "generate
  model variables". Also trigger when the user says "create variables for this design" or asks for
  variables alongside markup generation. This skill requires the Figma MCP to be connected.
---

# Figma to WaveMaker Variable Generator

Generate variable JSON definitions for data widgets identified in Figma designs.

## Workflow

### Step 1: Extract Design from Figma

Parse the Figma URL to extract `fileKey` and `nodeId`, then:

1. Call `get_design_context` via `CallMcpTool` with server `user-figma`, passing `fileKey` and `nodeId`.
2. Call `get_screenshot` via `CallMcpTool` with server `user-figma`, passing `fileKey` and `nodeId`.

### Step 2: Identify Data-Bound Widgets

Scan the design for widgets that need variables. See `references/variable-schema.md` for the full schema.

| Design Element | Variable Needed | type | isList |
|---|---|---|---|
| List of items (products, users, messages) | Entry list variable | `entry` | `true` |
| Dropdown / select options | String list variable | `string` | `true` |
| Radio button group options | String list variable | `string` | `true` |
| Checkbox group options | String list variable | `string` | `true` |
| Chip / tag selection options | String list variable | `string` | `true` |
| Card with title/subtitle/image | Entry variable | `entry` | `false` or `true` |
| Form data | Entry variable | `entry` | `false` |
| Toggle / switch state | Boolean variable | `boolean` | `false` |
| Text input value | String variable | `string` | `false` |
| Number input / slider value | Number variable | `number` | `false` |
| Date picker value | Date variable | `date` | `false` |
| Rating value | Number variable | `number` | `false` |
| Carousel slides | Entry list variable | `entry` | `true` |
| Tab data (dynamic) | Entry list variable | `entry` | `true` |
| Chart data | Entry list variable | `entry` | `true` |
| Visibility toggle (show/hide) | Boolean variable | `boolean` | `false` |
| Search query | String variable | `string` | `false` |

### Step 3: Generate Variable JSON

For each identified variable, generate JSON using the template in `references/variable-schema.md`. Populate `dataSet` with realistic sample data matching the Figma design content.

### Step 4: Output

Combine all variables into a single JSON object. Output the JSON in a code block.

Also show how each variable binds to its widget:
```
Variable: variableName → Widget: wm-list dataset="bind:Variables.variableName.dataSet"
```

## Critical Rules

1. **Every data widget needs a variable** — Lists, selects, radiosets, checkboxsets, chips, carousels, cards with data, charts.
2. **Use `entry` type for objects** — When dataSet has multiple fields (name, price, image, etc.), type must be `entry`.
3. **Use `isList: true` for arrays** — Lists, selects, radiosets, checkboxsets, chips, carousel slides.
4. **Populate realistic data** — Match the content visible in the Figma design (real names, prices, descriptions, etc.).
5. **Unique `_id` per variable** — Format: `wm-{name}-wm.Variable-{13-digit-random}`.
6. **Use `wm.Variable` category** — For all model/static data variables.
7. **Simple types wrap in `dataValue`** — String, number, boolean, date single values use `{dataValue: value}`. Entry types use flat objects.
8. **Name variables descriptively** — `productList`, `categoryOptions`, `isFilterVisible`, not `var1`, `data2`.
9. **Diversify list entries AND match design values exactly** — Every entry in a list/carousel variable MUST be unique AND must faithfully reproduce the values visible in the design. Use different names, different avatar/image URLs (different Pexels photo IDs), different ratings, different dates, different descriptions, and different prices for each item. NEVER copy-paste the same entry. Critically, numeric values like star ratings, prices, and counts MUST match what the design shows for each specific item — if item 1 shows 3 stars and item 4 shows 2 stars, the data must reflect exactly that. Design fidelity takes absolute priority over convenience.
10. **Minimum 15 entries for list variables** — Generate at least **15 diverse entries** for ALL model variables that back lists, carousels, grids, horizontal scroll rows, and other repeated-data widgets. This applies regardless of how many items are visible in the design — 15 is the minimum to ensure the app preview feels realistic and populated. For simple select/dropdown options, generate at least as many as the design requires. Under-populating data makes the preview look empty; always over-populate with diverse, realistic data.
11. **Select default values must match design** — When a dropdown/select in the design shows a specific selected value (e.g., "S" for size, "Navy" for color), the variable's `dataSet` should include that value, AND the markup's `datavalue` attribute must be set to match. If the variable only provides options but the markup doesn't pre-select the correct one, the rendered dropdown will show the wrong value or be empty.
