# Shipping surfaces

## Surface and command settings

- The AGENTS surface and command settings hold the following for each surface: the surface and its kind (mobile, web, admin, desktop; iOS and Android built separately as native are separate surfaces), framework and version, dependencies and build tools, run, build, preview, and test commands, how to capture, devices and viewports, and where tokens are consumed. The locations of the galleries and evidence files go in these settings too.
- The harness does not create its own build path. Use the product's existing scripts and build settings.
- Do not substitute another stack for the declared one to get a pass.
- Check each surface separately. Do not count a web build or Expo Web preview as having checked a native surface.

## General guidance by stack

- **Expo RN:** when one codebase produces iOS and Android, logic and its inputs and results that are actually shared can be verified once. Look at rendering, layout, and navigation on each OS.
- **SwiftUI and Android Compose:** previews in development tools are only an isolated place; get evidence from a simulator or device. For performance and hardware features, only what was seen on a real device counts as evidence. If a platform standard control does the job, use it first; if you build your own, write the reason in the decisions section of the screen definition.

## Sandbox

- Keep pre-release UI code, the UI code screen and component galleries, and fixtures in an isolated path of the product repository. Examples: an isolated route group in Expo Router, a preview route in a web app, `preview/` in static web, a screen that goes only into debug builds in SwiftUI and Android Compose.
- Leave the isolated path out of production builds through build settings or a development-only condition, and make sure navigation and deep links cannot open it either. A route guard or route group alone does not take it out of the build. If it cannot be left out of the build, write that in the surface settings together with the gallery location. Enter it only through a development build or flag, and do not change real data.
- A shipped screen has only one copy of its screen code, in the product path. When changing it, change that code on a work branch and do not duplicate it in the isolated path.

## UI code screen gallery

A development-only list for opening the UI code you made like real screens (UI Code screen gallery). See components and tokens in the UI code component gallery (`ds-governance.md`) and lo-fi sketches in the prototype gallery (`playbooks/sketch.md`); the three galleries keep separate lists and entry screens.

- **How to build it:** build it as screens in the shipping stack. Do not use a separate gallery tool such as Storybook.
- **List:** shows each screen's name and the states that can be opened. Build it by collecting one registration per screen (screen ID, name, screen code, fixture per state), and do not write the same list again in a document or another file. If the stack cannot collect files, keep a single registration file.
- **Choosing conditions:** choose the state and theme in the gallery before opening the screen. Put states in through the fixtures of "Mock isolation"; transitions and recovery after opening happen when the mock adapter responds to the screen's real controls. Make the same conditions openable through one of a URL, deep link, or launch argument too, and use that for captures.
- **Opened screen:** show it full screen with the same header, tabs, and margins as the shipped screen. Do not add UI the shipped screen lacks, such as debug buttons, a state switcher, a gallery header, or explanatory copy. Leave with the system's back, and if that is blocked, reopen the app.
- **Screen code:** one screen has one piece of code, shared by the gallery and the shipping app. Do not duplicate the screen per state, and do not let the screen code refer to the gallery. Do not register screens made for experiments or comparison.
- Counterexamples: a debug bar floats over the screen. The screen code is rewritten at release and then changed separately from the gallery. The same screen is split into a file per state. The list in the app and the list in a document differ.

## Evidence ladder

Record the rung reached for each surface. ① is the highest. If you did not reach ①, write the reason along with it.

| Surface | ① | ② | ③ |
|---|---|---|---|
| web | Automated browser run, captures, axe | Automated run, manual captures | Output files, captures by a person |
| native | Automated run on a simulator or device, captures, platform accessibility check | Automated run, manual captures, manual screen reader check | Build output, captures by a person |

- For a surface with no accessibility criteria to apply, set the rung without the accessibility check and write that you did.
- `skills/ux-accessibility/references/a11y.md` "Apple surfaces" and "Android surfaces" set how to check accessibility on native.

## Capture matrix

For how to capture, devices, and viewports, use the AGENTS surface and command settings; for values not there and for the range of states and themes, use the default proposals below. If the work adopted a different range, check only that range.

- native: 1 device per OS × 3 states. web: 2 viewports (1 desktop, 1 mobile 390×844) × 3 states.
- The 3 states are the default state and 2 reachable abnormal states (error, empty, and loading first). If there are two or more theme modes, add one default-state capture per OS or viewport for each mode not used in the captures above.
- If the default state on web has real content, sticky elements, or lazy loading below the viewport, look at the stretches after scrolling where defects are likely, at the same viewport height. Screens that do not scroll are excluded. Look at these stretches together when observing the default state; they do not replace the first-screen capture and do not add to the required number of captures.

## Overflow, clipping, and overlap

- On supported web viewports there must be no unintended horizontal overflow of the document. Distinguish the document's width from inner scroll areas.
- Intended scrolling of tables, carousels, and maps is allowed if it can be discovered and operated. Do not judge FAIL from a decimal or zoom-factor number alone; check the render.
- On every surface, actually look for clipping, cropping, or overlap that puts needed information or controls out of reach. Intended photo crops, overlapping avatars, and intended truncation are fine.
- Also check whether system areas such as the status bar, notch, home indicator, or keyboard cover needed information or controls and put them out of reach.

## Combined observation

- On a screen where two or more of sheets, scrolling, and the keyboard move together, look at whichever of these apply in actual operation: handover between dragging and inner scrolling, whether the keyboard covers the input and where focus goes, grabbing again or cancelling mid-movement, and whether entrance motion replays on return.
- For the criteria for meaning and motion, use `flow-ia.md`, `states.md`, and `craft.md`. Do not create new thresholds or numbers of recordings.

## Mock isolation

- **Screen code (UI code):** composes the screen from components and receives data and actions from outside. It holds only state internal to the screen, such as the selected tab or a value being typed, and does not call APIs, storage, authentication, or the router directly. The appearance settings of the header and tabs the navigator draws also live in one place on the screen code side, shared by the gallery and the shipping app; the connection code supplies the navigation actions. When adding or changing data or actions that a shipped screen's screen code receives, keep the shipping app building even before the connection code is changed, and keep the parts that rely on that data or action looking and behaving as before.
- **Connection code (the shipping app's front end):** only puts real data and actions into the screen code and creates no screen elements or styles. In the gallery, put mocks (adapter, fixture) in the same place, and do not scatter mock branches in the screen code.
- Fixtures use the same types as the real connection, so that a change in data format shows up. Keep a single set of example values and have every screen's fixtures take from it, so that values for the same object do not differ between screens.

## Asset references

- The conditions for allowed asset references (CDNs, official third parties, dynamic and deployment-environment URLs, local assets), their source, license, rights to copy and distribute, and responsibility for managing them follow the current canonical product documents.
- Do not judge external URLs or local absolute paths in code as a blanket FAIL, and do not require external assets to be copied into the repository unconditionally.

## Evidence records

- Connect evidence so that its target, surface, kind (capture, run log, check output, review note), run environment (device or viewport, OS, build or commit, theme, locale), and who produced it can be identified.
- For each capture, record the width actually rendered, and for web whether the document overflows horizontally.
- Check colors and focus indicators by the element's actual computed values, not by the token definitions.
- Write the scope you could not observe and what this observation does not claim in that work's result, as `references/common/testing.md` "Evidence and result reporting" describes.
