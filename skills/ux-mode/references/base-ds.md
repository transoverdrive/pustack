# Choosing and using the base DS

Criteria for judging what to do with an existing DS, choosing the base DS, and using the chosen DS's values. `playbooks/recon.md` sets the procedure for proposing, recording, and approval, and `ds-governance.md` sets the operation of a settled DS.

## Judging the existing DS

- **extend:** keep the existing product DS and extend the parts that need it.
- **replace:** replace the existing product DS with a different base.
- **new:** there is no product DS, so set one up.
- Write the grounds as facts observed in the inventory (actual use, inconsistencies, debt) and the needs of the tasks and surfaces.
- Choose one adoption method and write it along with the extend, replace, or new judgment: ① keep or extend the existing in-house DS, ② build a new in-house DS, ③ adopt an external DS as it is, ④ adopt an external DS with changes.

## Choosing the base DS

Settle the four items below.

| Item | Content |
|---|---|
| Base DS and adoption method | The chosen system and its official source, what to keep as it is and what to vary or build new, the reason for the choice, and the main reasons for rejection |
| Platform design criteria | Target surfaces, supported OS and SDK range, the source actually applied and when it was checked. Distinguish mandatory OS and API constraints, recommended platform practice, and optional visual expression |
| Common and per-platform application | The common meaning of brand, information, actions, and states; and where and why expression, input, navigation, and system UI differ per platform |
| Means of implementation and limits of what was checked | Frameworks, packages, and versions per surface; what was checked for the needed components, states, theme changes, and accessibility support; what is unsupported or open, and the next check |

- When writing platform design criteria, distinguish the source of each value among platform norms, library implementation defaults, and product or in-house judgments. Mark values that could not be confirmed.
- Look for candidates only when existing assets fall short or need replacing. Compare them by product task, users, surface and stack, brand, and the components and states needed, and confirm in the original source their release and support status, access to official documentation, maintenance, and the terms for using and modifying the assets to adopt.
- Do not adopt one only because it is on a curated list, its repository is popular, or it is a Korean service.
- Downloading a candidate's whole documentation, installing a new tool or skill, and adding a package are actual changes separate from the choice and follow current permissions. For licenses, go only as far as separating what you confirmed in the source from what you could not and passing that to the owner; do not judge legal or font license questions.
- Apple HIG is design guidance for Apple platforms, while Material is an independent DS that also ties into Android design. Do not always treat them as an either-or choice. If a different base DS is adopted on iOS, look at the HIG criteria that apply as well, and do not force all of Material's visual style only because the surface is Android. An in-house DS centered on system UI can also be built on HIG.
- Do not raise a source's recommendation to a mandatory OS condition. If mandatory constraints or accessibility criteria conflict with brand or expression, return the affected scope as open. For exceptions the product already approved to recommendations or optional expression, check their scope and the validity of reuse, then apply them.
- Counterexample: letting an installed library stand in for a base DS decision without looking at the material.

## Default DS by platform

Defaults to propose when the DS being set up does not inherit the look of an existing product DS or existing screens (`greenfield`, or when setting up a new DS with `replace`) and no external DS is chosen separately. Do not use them when keeping the product DS (`extend`) or following existing screens (`brownfield-no-ds`). Defaults require approval too.

| Surface | Default DS |
|---|---|
| iOS | Apple HIG and system components (SwiftUI, UIKit) |
| Android | Material 3. Also decide the generation to apply (M3, M3 Expressive) |
| Web (React, Tailwind) | shadcn/ui |
| Other web stacks | No default. Choose as "Choosing the base DS" describes |

- **What direction and the base DS each own:** set color (primary), typeface choice, and the character of shapes from direction, and use the base DS's values for step and scale values (type ramp steps, spacing, radius scale). Do not use shadcn's default look as it is (`anti-slop.md` "Reflex palette").
- **If SEED or Montage is chosen,** follow that DS's components and tokens on every OS. For system UI such as the back gesture, keyboard, permission requests, and share sheet, follow OS conventions (`ds-governance.md` "Operating across platforms"). Because there is no official way to change their brand color, that DS's colors show on screen as they are; if the product must have its own brand color, advise that the default DS above fits. Because SEED's official packages are only for React and Lynx, on native you may have to implement directly from the tokens and specs.
- **Any other external DS chosen separately** follows the scope approved under "Base DS and adoption method" in the "Choosing the base DS" table.
- **What to write in the DS decision log:** the reason for choosing another DS instead of the default; the Material generation; for `replace`, the existing DS's brand color to consider as a primary candidate in direction; for SEED or Montage, the fact that that DS's brand color shows; and for SEED, the native implementation limit.

## Colors of the default DS

How to newly set color tokens from the primary chosen in direction when there is no brand guide and a default from the "Default DS by platform" table was adopted. Do not change the colors of existing screens or an existing DS that are being kept, and do not use this for a separately chosen external DS or for SEED or Montage.

- **Material and shadcn:** use the light and dark role colors generated by Material Color Utilities (HCT) with primary as the input (seed). Use the generated result for the primary role too. For shadcn, connect them to the role variables with the "Project mapping — Material HCT roles to shadcn variables" mapping table in `references/systems/shadcn/foundations.md`.
  - If there is no way to run it, do not approximate values by hand. Return the color-generation scope as `MISSING_INPUT` (needed input: a way to run it or approval to add a package) and continue independent scope. Adding a package follows the permission rule in "Choosing the base DS."
  - Write the tool, version, and scheme type in the DS decision log, and, if the generated primary differs from the input color, that difference too. If it noticeably differs from the color the user saw, show it in the approval request too.
  - Use the generated default for the error color, and set other status colors such as success from direction. A person checks that neither is confused with the brand color.
- **HIG:** do not generate colors. Use primary as it is as the app accent color (tint), and use system semantic colors for the rest, including status colors. Adjust the tint's tone only when it fails the contrast check below.
- **Marking and contrast:** mark generated colors, status colors set from direction, and HIG's tint as `provisional`. For generated colors, write `screen` as the source in the tokens table, because they are values set for the draft screens. Calculate the contrast of color pairs (tint pairs for HIG) and write it as evidence in the reason column of `templates/tokens.md` "Semantic roles"; if a pair fails, keep the hue, adjust only the tone, and record that fact too. Criteria follow `ux-accessibility`.
- A person sets secondary brand colors.

## Design system selection sources

Read this when comparing external base DS candidates. It is not a closed list or a ranking; read only the sections you need of the official sources you need.

- **Distinguish the product's base DS, platform design criteria, and means of implementation.** Write the implementation library (a UI component package, or a native means such as SwiftUI, UIKit, or Compose) separately from the base DS choice. Do not assume from a package name or theming feature alone that it supports a particular DS generation or that the product adopted that DS.

| Source | Use and boundaries |
|---|---|
| [SEED](https://seed-design.io/llms.txt) (Karrot), [Montage](https://montage.wanted.co.kr/docs/getting-started) (Wanted) | Korean base DS candidates. Confirm in the official material what foundations, components, states, and copy guidance are actually provided and in which version. Distinguish deciding to copy the original brand's look from deciding to reuse the DS |
| [Material Design](https://m3.material.io/get-started) | Base DS candidate. Confirm in the official material which generation and components to apply |
| [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/), [Apple Design Resources](https://developer.apple.com/design/resources/) | Apple platform design guidance and official resources. Confirm in the official material which guidance applies, and check download and redistribution permissions for the resources separately |

## Reference materials by system

English materials to open when you need the principles, tokens, or component values of the chosen base DS. They live under `references/systems/<system>/`, currently with `hig`, `material`, and `shadcn`. For SEED and Montage, open the official sources in "Design system selection sources."

- Read `README.md` (versions, sources, and common component mapping table) first. Open `principles.md` and `foundations.md` only when needed, and the `components/<name>.md` of each component you use. For a system that bundles its official docs (`shadcn/docs/`), also read the bundled docs of those components.
- Open the official documentation online only when a value has a marker starting with `[unverified`, when the project's library version differs from the version written in `README.md`, or when you need a component not in the materials.
- These are reference values, not a product DS. Conditions for judging against these materials follow `ds-governance.md` "Operating across platforms."
