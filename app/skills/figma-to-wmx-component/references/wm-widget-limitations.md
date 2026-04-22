# WaveMaker Widget Capabilities & Limitations

Reference for deciding when standard WM widgets suffice vs when WMX components are needed.

## Charts (Victory Native)

**Supported:** Line, Bar, Column, Area, Pie, Donut, Bubble, Stack
**61+ props:** axes labels, legend (top/bottom/right/left/hide), label types (percent/value/key-value), shape markers (circle/cross/diamond/plus/minus/square/star/triangle)

| Limitation | Detail |
|---|---|
| Missing chart types | Radar, Gauge, Treemap, Heatmap, Funnel, Sankey, Waterfall, 3D, Scatter (standalone) |
| Custom tooltips | Template-based only (`renderitempartial`), no custom JSX injection |
| Annotations | No annotation layer (text labels, arrows, shapes on chart) |
| Mixed types | Cannot combine bar + line on same chart instance |
| Real-time | Full re-render on data update, no streaming/incremental mechanism |
| Y-axis domain | Only Column and Area charts support custom Y-axis domain |
| Number format | Basic only: %, Billion, Million, Thousand, locale, fixed/exponential |

## Input Components

### Slider
**Can do:** Single/range (dual thumb), min/max/step, markers, tooltip
| Cannot do | Detail |
|---|---|
| Vertical orientation | Horizontal only |
| Non-linear scales | Linear only |
| Custom track patterns | Standard track only |

### Rating
**Can do:** 1-N star rating (customizable maxvalue), read-only mode
| Cannot do | Detail |
|---|---|
| Half-star ratings | Full stars only, no fractional increments |
| Custom icon shapes | Star icons only |

### Select
**Can do:** Single selection from flat list, placeholder, dataset binding
| Cannot do | Detail |
|---|---|
| Multi-select | No checkboxes/multi-selection in dropdown |
| Cascading/hierarchical | Flat list only, no multi-level |
| Search within dropdown | No filter/search prop |
| Grouped options | No option grouping |
| Custom dropdown rendering | Standard rendering only |

### Chips
**Can do:** Multi-selection, add/remove via input, placeholder, position control
| Cannot do | Detail |
|---|---|
| Autocomplete suggestions | Basic dataset binding only |
| Tag validation before add | No pre-add validation hook |
| Custom chip templates | Standard chip rendering only |

### Date/Time
**Can do:** Calendar modal, wheel picker, customizable patterns/output formats
| Cannot do | Detail |
|---|---|
| Date range selection | Single date only |
| Duration picker | Not available |
| Disable specific dates | No blackout date support |
| Timezone handling | No timezone prop |

### Text/Number/Currency
**Can do:** Keyboard types (text, password, email, tel, url), integer/decimal validation, currency formatting
| Cannot do | Detail |
|---|---|
| OTP/PIN input | No multi-field split input |
| Masked input | Single maskchar only, no custom patterns |
| Rich text editor | Plain text only |
| Markdown editor | Not available |
| Code editor | No syntax highlighting |
| Spinner controls | No up/down arrows on number |

### Toggle/Switch
**Can do:** Boolean state, custom checked/unchecked values, animation timing
| Cannot do | Detail |
|---|---|
| Three-state toggle | Boolean only |
| Icons on toggle | No icon prop |

### File Upload
**Can do:** Single file selection
| Cannot do | Detail |
|---|---|
| Multiple file selection | Single file only |
| Drag-and-drop zone | No drop zone |
| Progress indication | No upload progress UI |
| Image preview before upload | No preview |

### Completely Missing Input Types
- Color picker
- OTP / PIN code input
- Date range picker
- Duration picker
- Code editor / syntax highlighter
- Rich text / markdown editor
- Multi-select dropdown
- Cascading / hierarchical select
- Autocomplete with suggestions

## Basic Components

### Progress Bar
**Can do:** Linear, types (default/success/info/warning/error), min/max/value, tooltip
| Cannot do | Detail |
|---|---|
| Step indicator | No segmented/stepped progress |
| Striped/animated bars | Static fill only |
| Custom text overlay | No custom percentage display |

### Progress Circle
**Can do:** Circular progress, caption (inside), title/subtitle, types
| Cannot do | Detail |
|---|---|
| Custom thickness | Fixed thickness |
| Start angle | Fixed start position |
| Segmented/stepped | Continuous only |

### Audio
**Can do:** Play mp3, controls, autoplay, loop, mute
| Cannot do | Detail |
|---|---|
| Waveform visualization | No waveform rendering |
| Playback rate control | No speed prop |
| Volume slider | No volume control |
| Custom controls layout | Fixed controls |

### Video
**Can do:** mp4/webm/ogg, poster, subtitles, fullscreen, picture-in-picture
| Cannot do | Detail |
|---|---|
| Video trimming | No editing |
| 360-degree video | Not supported |
| Custom controls design | Standard controls only |
| Playback speed | No speed prop |
| HLS/DASH streaming | Not mentioned in props |

### Picture
**Can do:** Display with placeholder, SVG, aspect ratio, resize modes (stretch/cover/contain)
| Cannot do | Detail |
|---|---|
| Image zoom/pinch | No gesture zoom |
| Gallery lightbox | No lightbox mode |
| 360 image viewer | Not supported |
| Image filters/effects | No filter support |

### Animations (react-native-animatable)
**Can do:** 27+ presets (bounce, flash, pulse, rotate, fade, slide, zoom), duration, delay, iteration count, entry/exit pairing
| Cannot do | Detail |
|---|---|
| Custom keyframes | Preset list only — no arbitrary keyframe definitions |
| Scroll-triggered | No scroll-linked animations |
| Parallax effects | Not supported |
| Sequential chaining | No animation sequence API |
| Confetti/particles | Not available |
| Typewriter text | Not available |

### Lottie
**Can do:** Play Lottie JSON, autoplay, loop, speed control
| Cannot do | Detail |
|---|---|
| Custom keyframe defs | JSON-only, no programmatic keyframes |
| Scroll-triggered | No scroll-linked playback |
| Direction control | No reverse/alternate |

### Skeleton Loader
**Can do:** Shimmer placeholder animation
| Cannot do | Detail |
|---|---|
| Custom shapes | Rectangular only |
| Custom animation patterns | Fixed shimmer only |

### Missing Basic Components
- Step indicator (dedicated)
- Countdown timer
- Confetti/particle effects
- Toast/snackbar (dedicated, auto-dismiss)

## Data Components

### List
**Can do:** Single/multi-select, dataset binding, on-demand/scroll loading, grouping, horizontal/vertical, item template, swipe actions (left/right via Swipeable), selection limit, item disable function
| Cannot do | Detail |
|---|---|
| Drag-and-drop reorder | No drag gesture support |
| Pull-to-refresh | Not built-in |
| Sticky section headers | No sticky support |
| Nested lists | Not supported |
| Animated row updates | Full re-render |
| Search/filter on list | No built-in search |

### Card
**Can do:** Image, title, subtitle, actions, badge, icon, children
| Cannot do | Detail |
|---|---|
| Elevation customization | Theme-only |
| Overlay effects | Not supported |

### Form
**Can do:** Auto-generation from metadata, validation, submit/error handling, layout (vertical/horizontal), items per row
| Cannot do | Detail |
|---|---|
| Conditional field visibility | Script-only (no declarative rules) |
| Dynamic field add/remove | Static field set |
| Custom validation messages | Standard messages only |
| Auto-save | Not built-in |

## Container & Navigation

### Tabs
**Can do:** Multiple tabs, gesture swipe (enablegestures), scroll mode for many tabs
| Cannot do | Detail |
|---|---|
| Vertical tabs | Horizontal only |
| Tab badges | No badge prop on tab |
| Lazy tab content | All tabs render |
| Custom active indicator | Theme-only |

### Accordion
**Can do:** Expandable panels, close-others mode, custom icons
| Cannot do | Detail |
|---|---|
| Nested accordions | Not supported |
| Custom transition animations | Preset only |

### Wizard
**Can do:** Multi-step, progress indicator, header nav, custom button labels, skip
| Cannot do | Detail |
|---|---|
| Branching logic | Linear steps only |
| Vertical layout | Horizontal only |
| Custom progress visualization | Standard indicator only |

### Carousel
**Can do:** Static/dynamic data, autoplay, swipe gestures, dot indicators, nav controls, stop at last
| Cannot do | Detail |
|---|---|
| 3D effects | Flat only |
| Vertical carousel | Horizontal only |
| Parallax effects | Not supported |
| Multiple items per slide | Single item only |
| Center-focused mode | Not available |
| Custom indicator styling | Standard dots only |

### Missing Navigation Components
- Breadcrumbs
- Floating action menu / FAB
- Standalone side drawer

## Dialogs

### Dialog
**Can do:** Modal/non-modal, header, closable, animations
### Alert Dialog
**Can do:** Alert type, title, message, OK button
### Confirm Dialog
**Can do:** Title, message, OK/Cancel

| Cannot do (all dialogs) | Detail |
|---|---|
| Multiple action buttons | Alert: OK only, Confirm: OK/Cancel only |
| Nested dialogs | Not supported |
| Custom button styling | Theme-only |

### Message (notification)
**Can do:** Alert-style notification display
| Cannot do | Detail |
|---|---|
| Auto-dismiss timing | No duration/timeout |
| Position control | No top/bottom/center placement |
| Queue management | No notification queue |
| Action buttons | Display only |
| Swipe-to-dismiss | Not supported |

## WMX Priority Matrix

### High Impact, Common in Designs
| Component | Why WMX | Suggested Library |
|---|---|---|
| Color picker | No WM equivalent | `reanimated-color-picker` |
| OTP input | Multi-field focus logic | Custom (RN primitives) |
| Step indicator | No dedicated component | Custom (View + animated dots) |
| Gauge chart | Beyond Victory Native | `react-native-gifted-charts` |
| Radar chart | Beyond Victory Native | `react-native-gifted-charts` |
| Date range picker | Single date only in WM | Custom or `react-native-date-range-picker` |
| Countdown timer | No live-updating widget | Custom (RN primitives) |

### Medium Impact, Specialized
| Component | Why WMX | Suggested Library |
|---|---|---|
| Signature pad | Gesture + canvas | `react-native-signature-canvas` |
| Markdown editor | No rich text in WM | `react-native-markdown-editor` |
| Drag-reorderable list | No drag in WM list | `react-native-draggable-flatlist` |
| Swipe card deck | Gesture + stacking | `react-native-deck-swiper` |
| Circular slider | Custom gesture | Custom with `react-native-svg` + gesture handler |
| Audio waveform | No waveform in WM | `react-native-audio-waveform` |

### Low Frequency, Domain-Specific
| Component | Why WMX | Suggested Library |
|---|---|---|
| Seat selector | Interactive SVG grid | Custom with `react-native-svg` |
| Floor plan | Interactive layout | Custom |
| 360 viewer | Specialized media | `react-native-360-image-viewer` |
| Kanban board | Complex DnD layout | Custom or `react-native-draggable-board` |
| Org chart | Tree visualization | Custom with `react-native-svg` |

## Tech Stack Reference

| Layer | Library | Constraint |
|---|---|---|
| Charts | Victory Native | 2D Cartesian only, 8 chart types |
| Animations | react-native-animatable | 27 presets, no custom keyframes |
| Lottie | lottie-react-native | JSON playback only |
| Gestures | react-native-gesture-handler | Available as devDep for WMX |
| Reanimated | react-native-reanimated | Available as devDep for WMX |
| SVG | react-native-svg | Available as devDep for WMX |
| List swipe | RN Gesture Handler Swipeable | Left/right action templates |
