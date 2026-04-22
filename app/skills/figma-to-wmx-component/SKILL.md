---
name: figma-to-wmx-component
description: >
  Generate WMX (WaveMaker Extension) custom React Native components from a Figma design URL or
  screenshot. Use when standard WaveMaker widgets cannot deliver the required UI/interaction.
  Trigger: "create WMX component", "make a custom widget", "WMX from Figma", "custom component from screenshot",
  "this can't be done with WaveMaker widgets", "create a WMX for this", or when a Figma URL/screenshot is provided
  and the element cannot be built with standard WM widgets.
  Works with Figma MCP (URL) or directly from screenshots/images.
  Output: index.tsx + wmx.json + optional icon.svg + markup snippet.
---

# WMX Component Generator

Generate custom React Native components (WMX) for features standard WaveMaker widgets cannot deliver.

Invoked directly by user or by `figma-to-wavemaker` / `screenshot-to-wavemaker` when they detect non-standard elements. Read `references/wm-widget-limitations.md` when choosing implementation strategy or libraries.

## Phase 1: Extract Design

**Figma URL:** call `get_design_context` + `get_screenshot` via `CallMcpTool` with server `user-figma`.
**Screenshot/Image:** analyze visually.

Identify: purpose, visual structure, props (configurable aspects), events (callbacks), styles (themeable properties), dependencies (npm packages), web compatibility.

## Phase 2: Implementation Strategy

1. Prefer well-maintained RN libraries over custom code. Available as devDeps: `react-native-gesture-handler`, `react-native-reanimated`, `react-native-svg`, `victory-native`, `lodash`, `moment`, `color`.
2. Design props: types are `string`, `number`, `boolean`, `object` only. Use `"isList": true` for arrays.
3. Design events: names start with `on`. Events go in `events` section, never in `props`.
4. Determine `webSupport`: `true` if imports only from `'react'` and `'react-native'`; `false` if using native-only libraries.

## Phase 3: Generate Files

Output to: `src/main/webapp/extensions/components/src/<componentname>/`

### index.tsx

- Default export, React functional component with hooks
- TypeScript interface for all props, sensible defaults for all optional props
- `StyleSheet.create` for styles, RN primitives only (no DOM APIs)
- Self-contained, no external state management
- Must render meaningfully with zero props configured

### wmx.json

The codegen consumes this to generate the `index.wmx.js` wrapper bridging WaveMaker runtime to your React component. Every field matters — incorrect or missing fields cause silent prop/event failures.

```json
{
  "name": "<componentname>",
  "displayName": "<Human Readable Name>",
  "description": "<What this component does>",
  "webSupport": true,
  "iconUrl": "icon.svg",
  "props": {
    "<camelCasePropName>": {
      "name": "<camelCasePropName>",
      "displayName": "<Human Readable>",
      "description": "<What this prop controls>",
      "type": "string",
      "isList": false,
      "defaultValue": "<matchingType>",
      "isRequired": false
    }
  },
  "events": {
    "<onEventName>": {
      "name": "<onEventName>",
      "displayName": "<Human Readable>",
      "description": "<When this fires>"
    }
  },
  "styles": {
    "root": {
      "name": "root",
      "style": {}
    }
  }
}
```

#### wmx.json Rules

| Rule | Detail |
|------|--------|
| Top-level `name` | Lowercase alphanumeric only. Must match folder name. |
| `webSupport` | **Mandatory.** `true` = web-safe, `false` = native-only. Omitting shows gray placeholder on web. |
| `props` structure | **Object**, never array. Codegen uses `Object.keys()`. |
| Prop `name` casing | **camelCase matching the React prop interface exactly.** See codegen flow below. |
| Prop key = prop `name` | Must be identical: `"backgroundColor": { "name": "backgroundColor" }` |
| `defaultValue` not `default` | Codegen reads `prop.defaultValue`. Using `default` silently loses the value. |
| Prop required fields | Every prop needs: `name`, `displayName`, `description`, `type`, `defaultValue`, `isRequired` |
| Prop `type` values | Only `string`, `number`, `boolean`, `object`. Never `function` or `array`. |
| `defaultValue` matches `type` | String→`"text"`, number→`100`, boolean→`true`/`false`, object→`{}` |
| `events` structure | **Object** with `name`, `displayName`, `description` on each entry. Never in `props`. |
| Event key = event `name` | Must match and start with `on`: `"onComplete": { "name": "onComplete" }` |
| `styles` section | **Mandatory.** At minimum include `root`. Values are RN style objects (camelCase, no px). |

#### Codegen Flow (why casing matters)

```
wmx.json:  "backgroundColor": { "name": "backgroundColor", "defaultValue": "#FFF" }
                                         ↓
Codegen:   propertyName = "backgroundColor"  (React prop name, from prop.name)
           name = "backgroundcolor"          (WM runtime key, auto-lowercased)
                                         ↓
Template:  backgroundColor={ props.backgroundcolor }
           ↑ camelCase to React    ↑ lowercase from WM runtime
                                         ↓
Markup:    backgroundcolor="#FFF"          (HTML attributes are always lowercase)
```

**If prop `name` is lowercase** (`"backgroundcolor"`), the template generates `backgroundcolor={props.backgroundcolor}` — React receives `backgroundcolor` but expects `backgroundColor`. Props silently break.

### icon.svg (optional)

Simple SVG icon, transparent background, `#737373` stroke, representative of widget purpose.

## Phase 4: Markup

```xml
<wmx-component name="<instanceName>" componentname="<componentname>" <lowercaseprop>="<value>"></wmx-component>
```

| Attribute | Value |
|-----------|-------|
| `name` | Unique instance name (e.g., `mywidget1`) |
| `componentname` | Folder name = wmx.json `name` (lowercase). **NEVER use `type`** — causes runtime crash. |
| Props | Lowercase attribute names, string values (even numbers/booleans): `speed="100"`, `loop="false"` |
| Binding | `<prop>.bind="<expression>"` |
| Tags | Paired only: `<wmx-component ...></wmx-component>` (never self-closing) |
| Placement | Inside `wm-page-content` |
| Script access | `Page.Widgets.<instanceName>` |

## Web Support

| `webSupport` value | Web behavior |
|--------------------|-------------|
| `true` | Same component renders on web via `react-native-web` (auto-translates RN primitives to DOM) |
| `false` or missing | Gray placeholder: "This Prefab doesn't support Web Preview." |

**Web-safe** (→ `true`): `View`, `Text`, `ScrollView`, `FlatList`, `Image`, `TouchableOpacity`, `Pressable`, `TextInput`, `Animated`, `StyleSheet`, `Dimensions`, `Platform`

**Native-only** (→ `false`): `react-native-maps`, `react-native-reanimated`, `react-native-gesture-handler`, `react-native-svg`, Camera/Bluetooth/Sensors

**Rule:** If `index.tsx` imports only from `'react'` and `'react-native'`, set `webSupport: true`.

## Rules

1. **folder name = wmx.json `name`** — lowercase alphanumeric, both match
2. **`index.tsx` default export** required
3. **Props interface ↔ wmx.json** — same camelCase names, same set of props
4. **Events in `events` section** — never in `props`, names start with `on`
5. **No DOM APIs** — no `document`, `window`, HTML elements
6. **`StyleSheet.create`** for internal styles
7. **Sensible defaults** — renders meaningfully with zero props
8. **Minimal dependencies** — prefer RN primitives
9. **`webSupport` mandatory** — never omit
10. **Markup uses `componentname`** — never `type`
11. **`defaultValue` in wmx.json** — never `default`
12. **Props/events are objects** — never arrays
13. **Never duplicate WM widgets** — only WMX for genuinely custom functionality

## Checklist

Before output, verify every item:

- [ ] Folder name lowercase alphanumeric, matches wmx.json `name`
- [ ] `index.tsx` has default export
- [ ] Props: TypeScript interface ↔ wmx.json match (same camelCase names)
- [ ] Props: `name` field is camelCase, matches parent key
- [ ] Props: all have `name`, `displayName`, `description`, `type`, `defaultValue`, `isRequired`
- [ ] Props: `defaultValue` used (not `default`), type matches `type` field
- [ ] Props: `type` is only `string`/`number`/`boolean`/`object`
- [ ] Props: section is an object (not array)
- [ ] Events: section is an object with `name`, `displayName`, `description` per entry
- [ ] Events: names start with `on`, match parent key, not in `props`
- [ ] Styles: section present with at least `root`
- [ ] `webSupport` present and accurate
- [ ] Markup: uses `componentname` (not `type`), prop attributes lowercase
- [ ] Component renders with defaults only
- [ ] No DOM APIs
- [ ] Dependencies listed with install commands

## Output

1. Files: `index.tsx`, `wmx.json`, optional `icon.svg` in `extensions/components/src/<componentname>/`
2. Markup snippet with `<wmx-component>`
3. Dependencies list with install command: `cd src/main/webapp/extensions/components && npm install <pkg>`
4. Usage notes for binding and scripting
