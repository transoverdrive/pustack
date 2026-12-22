# Material 3 principles

Only Material 3's own principles and cross-cutting stances that change design decisions. Paraphrased briefly; each item cites its source ID.

## Accessibility by default

- **Accessibility is a core design value, built into components.** M3 treats standard platform controls and semantic structure as the starting point; non-standard replacements need extra testing with assistive technology. [S39] [S40]
- **Honor individual needs through customization.** Provide ways for people to adapt the experience (for example contrast levels, text scaling, dynamic color) instead of one fixed default. [S39]
- **Use requirements as a starting point, not a ceiling.** WCAG minimums support specific needs and can lead to broader-benefit solutions. [S39]
- **Clustered controls need separation.** Elements grouped together (for example a row of buttons) should reach 3:1 contrast against their background; standalone dominant elements such as a FAB do not need that container-to-background contrast. [S40]

## Usability and expressive design tactics (M3 Expressive)

- **Create a clear visual hierarchy around the primary goal.** Guide people through containment, size, shape, color, typography, placement, and spacing; make the primary goal the strongest emphasis and avoid applying too many expressive tactics at once. [S41]
- **Containment and grouping.** Group related elements in subtle containers and break content into manageable sections using spacing and headings. [S41]
- **Shape is versatile, not semantic.** Do not assign one literal meaning or function to a shape; use shape and shape morph to signal interaction and progress, and use abstract shapes sparingly. [S45]
- **Size signals importance.** The most important action or main CTA should be the largest element; scale up key actions rather than equalizing everything. [S41]
- **Motion emphasizes key moments, sparingly.** Motion draws attention to important transitions and state changes; too much motion distracts. [S41] [S48]
- **Use color and contrast for hierarchy.** Use contrasting colors rather than similar colors for emphasis, and rely on M3 dynamic color roles for accessible pairings. [S41] [S43]

## Color system stance

- **Color roles are semantic and paired.** Assign roles to intended pairs and layering orders (for example `primary` with `on primary`, `surface` with `on surface`); improper mappings can break contrast, especially as user contrast settings change. [S44]
- **Prefer dynamic color with tokenized roles.** A source color generates key colors, tonal palettes, and light/dark assignments to the same roles; static baseline colors are the fallback. [S43] [S59]
- **Error roles stay static by default** even in dynamic schemes, while still adapting to light/dark theme. [S44]
- **Outline vs outline variant.** `outline` is for important boundaries needing 3:1 contrast (text field, meaningful boundary); `outline variant` is for decorative dividers and lower-emphasis boundaries where content itself provides contrast. [S44]
- **Fixed accent colors do not switch with theme** and are likely to cause contrast issues; use them only where theme-invariant color is intended, and not where contrast is required. [S44]

## Layout and adaptation

- **Design for breakpoints, not devices.** Window space is dynamic (multi-window, folding, orientation); layouts should respond to available space. Five M3 breakpoints: compact, medium, expanded, large, extra-large. [S51]
- **Adapt by asking what to reveal, divide, resize, reposition, or swap.** Larger windows reveal panes/actions instead of simply stretching the compact layout. [S51]
- **Swap only functionally equivalent components** (for example navigation bar to navigation rail across breakpoints); do not swap unrelated components such as a button and a chip. [S51]
- **Keep text line length readable.** Across breakpoints, adjust margins and type styles to keep text around 40–60 characters per line. [S51]
- **Colors for layout regions stay consistent across breakpoints** (for example body `surface`, navigation `surface container`). [S44]

## Shape, spacing, elevation, motion

- **Shape morph responds to interaction.** Use shape morph to communicate interaction states and actions in progress; it uses the expressive motion scheme by default. [S45]
- **Spacing uses an 8dp-based scale** (`space100 = 8dp`), with nested units only where needed; spacing should complement text scaling (preserve spacing when text scales up to 200%). [S46]
- **Use elevation levels sparingly and respect component defaults.** M3 uses tonal surface color and limited elevation levels; avoid changing the default elevation of Material components, and add shadows only when separation or interaction needs them. [S47]
- **Expressive motion uses springs (motion physics).** The expressive scheme is recommended for most situations and hero interactions; standard is for utilitarian UI. The older easing/duration system is legacy but still used for transitions. [S48] [S49]
- **Reduced motion:** when the platform's reduced-animation setting is on, transitions should use subtle fades and disable decorative effects such as parallax or shape morphing. [S50]
