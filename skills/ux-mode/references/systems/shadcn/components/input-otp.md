# Input OTP

**Read first for usage:** [shadcn docs](../docs/shadcn/input-otp.mdx). This file adds selection notes, values, and corrections.

Accessible one-time password component with copy-paste functionality. [S63]

## Use / avoid
- Use for an accessible one-time password input with copy-paste functionality [S63].
- Use `pattern` for a custom pattern, `InputOTPSeparator` between groups, `value` / `onChange` for controlled input, and `aria-invalid` for errors: on the slots for the error style, and on `InputOTP` so the input itself reports the error [S63, S131].
- Docs examples use `REGEXP_ONLY_DIGITS` for a four-digit PIN and `REGEXP_ONLY_DIGITS_AND_CHARS` for alphanumeric input (re-exported from `input-otp`) [S63].
- No explicit avoid rules on the shadcn docs page [S63].

## Variants
- **pattern:** any `input-otp` pattern, e.g. digits-only, digits+chars [S63].
- **structure:** `InputOTP`, `InputOTPGroup`, `InputOTPSlot`, `InputOTPSeparator` [S63].
- **states:** disabled, active slot, invalid, fake caret [S63, S11].

Composition:
```text
InputOTP
├── InputOTPGroup
│   ├── InputOTPSlot
│   ├── InputOTPSlot
│   └── InputOTPSlot
├── InputOTPSeparator
├── InputOTPGroup
│   ├── InputOTPSlot
│   ├── InputOTPSlot
│   └── InputOTPSlot
├── InputOTPSeparator
└── InputOTPGroup
    ├── InputOTPSlot
    └── InputOTPSlot
```

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| `.cn-input-otp` (source rule) | `gap-2` → `0.5rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-otp-group` (source rule) | `rounded-lg` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-otp-slot` (source rule) | `size-8` → `2rem`; `text-sm` → `0.875rem`; `first:rounded-l-lg` → `0.625rem`; `last:rounded-r-lg` → `0.625rem` | Tailwind class / CSS value | S11, S17 |
| `.cn-input-otp-caret-line` (source rule) | `h-4` → `1rem`; `w-px` → `1px`; `duration-1000` → `1000ms` | Tailwind class / CSS value | S11, S17 |
| Inline TSX classes (`input-otp.tsx`) | `data-[active=true]:z-10` → `10` | Tailwind class / CSS value | S131, S17 |

## States
- `.cn-input-otp-slot` — `data-[active=true]:aria-invalid:ring-destructive/20`; `dark:data-[active=true]:aria-invalid:ring-destructive/40`; `aria-invalid:border-destructive`; `data-[active=true]:aria-invalid:border-destructive` [S11]
- `.cn-input-otp-group` — invalid group: `has-aria-invalid:border-destructive`; `has-aria-invalid:ring-3` (3px ring); `has-aria-invalid:ring-destructive/20`; `dark:has-aria-invalid:ring-destructive/40` [S11]
- Inline TSX state classes — `disabled:cursor-not-allowed` [S131]

## Behavior
- Built on `input-otp`; `InputOTPSlot` reads slot state (`char`, `hasFakeCaret`, `isActive`) from `OTPInputContext` [S131].
- Active slot shows ring/border; when focused, a blinking caret (`animate-caret-blink`, `duration-1000`) renders [S11].

## Platform notes
- Depends on `input-otp` (docs install) and links to its docs [S63, S131].

## Sources
- [S63] Input OTP docs — https://ui.shadcn.com/docs/components/base/input-otp (checked 2026-12-22; fetched as `https://ui.shadcn.com/docs/components/base/input-otp.md`)
- [S131] Input OTP registry source (`apps/v4/registry/bases/base/ui/input-otp.tsx`) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/bases/base/ui/input-otp.tsx (commit `b37b8de86abf8da35698ac8a0249118959330ed6`, 2026-12-18)
- [S11] Nova preset styles (style-nova.css) — https://github.com/shadcn-ui/ui/blob/b37b8de86abf8da35698ac8a0249118959330ed6/apps/v4/registry/styles/style-nova.css (checked 2026-12-22)
- [S17] Tailwind CSS v4.3.5 default theme (theme.css) — https://github.com/tailwindlabs/tailwindcss/blob/v4.3.5/packages/tailwindcss/theme.css (checked 2026-12-22)
- Touch targets and accessibility criteria: `skills/ux-accessibility/references/a11y.md` (not duplicated here).
