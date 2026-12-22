# Tokens

Sets the meaning and roles of tokens. The project canon holds values and the source they are generated from.

## Token layers and existing structure

- When creating a new in-house DS, start with two layers: raw values (primitive) and roles on the screen (semantic, e.g. background, body text, accent). Add a component layer when a single component's value has to change on its own.
- In a newly created in-house DS, references go only in the direction component → semantic → primitive. For values that change with the theme, such as color, components and screens do not use primitives directly. For values that do not change with the theme, such as spacing, they may use the primitive's scale tokens directly.
- When building on an existing DS, an external DS, or system UI, do not rebuild the structure. Use a mapping table of the existing structure to see the tokens and roles actually used and how they correspond to themes and canon on each surface.
- When looking at a value in code, distinguish which layer and role of token it goes through from a value written directly without a token.

## Canon per surface

- The canon is the canonical location of token and component values. Each surface can have its own.
- If the DS canonical-source declaration in AGENTS has a source shared across surfaces, generate per-surface values from it and do not edit the generated output directly. A shared source is optional; do not copy a common DS to create one because it is missing.
- Documents hold meaning, principles, and usage; values follow the canon. If a value in a document differs from the canon value, compare the declared canon with the approved meaning and write the outdated side as what to fix. If it is a real contradiction between canonical sources or approvals, do not treat the code value as the answer; return `CANON_CONFLICT`.
- Different values for the same semantic token across surfaces are fine if they are recorded as a common meaning with per-platform values.

## Semantic roles and provisional

- If there is a brand guide, brand values and direction follow the guide. For conflicts between the guide and mandatory constraints or accessibility criteria, follow `base-ds.md` "Choosing the base DS."
- If there is no guide, derive tokens from the direction and mark them `provisional`. This token mark `provisional` means the values were derived from the direction, not from a brand guide. A user choice or G3 approval does not remove it; remove it when a brand guide exists and the values follow it. The default starting contract is five semantic roles (background, secondary surface, body text, secondary text, accent).
- When a default DS by platform is adopted, how to set color tokens from primary, and their marking, contrast, and tone adjustment, follow `base-ds.md` "Colors of the default DS."
- If roles are merged onto the same physical color, or a role is replaced or omitted, write the mapping and reason. If there are two or more accents, write their actual roles, where they are used, and the contrast evidence, and connect status colors to states that are actually reached. Do not overwrite an existing DS or force five physical colors.
- For brand usage rules that are actually needed but that the guide does not set, such as using the logo on a dark background, minimum clear space, or reduced size, do not set a value; return `UNDECIDED_PRODUCT_DECISION`. Derive other tokens the guide does not set from the direction and keep them `provisional`.
- Judge contrast by `ux-accessibility` results.

## Type ramp

- Use only the type ramp tokens in the DS definition's tokens for font sizes.
- Only when the product wants it, declare the cap on steps used per screen and the roles left out of the cap (e.g. the main display title) in a `design-system` draft or alignment and get it approved; to change it, go through a DS change request. If it is not declared, the step cap check is `N/A`.
