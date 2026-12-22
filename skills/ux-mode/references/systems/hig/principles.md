# HIG principles for design decisions (iOS, iPadOS)

Paraphrased from the official HIG principles, platform-intro pages, and pattern guidance, checked 2026-12-22. Only guidance that changes a design decision is included. Source IDs map to `README.md`.

## Apple's design principles

- **Purpose.** Create real value; keep focused on the most important features; look for a new way to solve the problem instead of recreating existing solutions. [S2]
- **Agency.** Stay out of the way so people reach their task directly; let people explore without being locked into flows; build forgiveness and easy recovery from mistakes. [S2]
- **Responsibility.** Be clear about what the product does and why, including permission rationale and data use; collect and protect only what is needed. [S2]
- **Familiarity.** Use concepts people already know; keep appearance and behavior consistent; give clear feedback about what is happening and what controls are available. [S2]
- **Flexibility.** Design for everyone and treat accessibility as a priority from the start; preserve context across platforms and configurations; consider a variety of input methods; design each platform intentionally. [S2]
- **Simplicity.** Include only what is necessary (simplicity is not minimalism); be concise; establish a clear hierarchy so people know where they are and what comes next. [S2]
- **Craft.** Be deliberate about visuals, motion, wording, and audio; prototype and iterate; keep the interface current with platform capabilities and patterns. [S2]
- **Delight.** Decide what feeling the product should evoke; use defining moments; don't confuse delight with decoration; consider the whole experience. [S2]

## Designing for iOS

- Limit onscreen controls so people focus on the primary task; make secondary details and actions discoverable with minimal interaction. [S3]
- Adapt to orientation, Dark Mode, and Dynamic Type so people choose their configuration. [S3]
- Put controls where thumbs reach (middle or bottom) and support swipe-to-go-back and swipe actions on list rows. [S3]
- With permission, use platform capabilities to reduce manual data entry. [S3]

## Designing for iPadOS

- Use the large display to elevate content, minimize modal interfaces and full-screen transitions, and keep controls reachable without getting in the way. [S4]
- Let viewing distance and input mode guide size and density; let people use Multi-Touch, keyboard, trackpad, or Apple Pencil, and consider supporting unique interactions that combine multiple input modes. [S4]
- Adapt to orientation, multitasking, window resizing, Dark Mode, and Dynamic Type. [S4]

## Cross-cutting stances that change decisions

- **Use system components and platform conventions first.** System controls already provide interaction states, accessibility, Liquid Glass adaptation, and platform-consistent behavior; customize only where it adds value. [S53] [S8] [S12]
- **Respect system settings instead of duplicating them.** Avoid offering an app-specific appearance setting; respond to the system appearance, Dark Mode, Dynamic Type, Increase Contrast, Reduce Transparency, and Reduce Motion. [S10] [S5] [S6]
- **Modality is a cost.** Present content modally only when it clearly helps focus or forces a choice; aim to keep modal tasks simple, short, and streamlined; always provide an obvious dismissal. Let people dismiss a modal view before presenting another one; don't show multiple modal views at once (an alert can appear on top of other content, including another modal view, but never show more than one alert at a time). Consider using a full-screen modal style for in-depth content or complex multistep tasks. [S18]
- **Match feedback to significance.** Keep status feedback near its context; use alerts only for critical, ideally actionable information; warn before unexpected irreversible data loss; don't confirm expected or easily undoable results. [S19] [S70]
- **Loading.** Show content or placeholders as soon as possible and let people do other things while content loads; in general, use a determinate progress indicator when duration is known and an indeterminate indicator when it isn't; don't switch a circular indicator to a bar. [S20] [S90]
- **Search.** If search matters, give it a primary position and aim for one location that searches all app content; local search may also be useful in clearly distinct sections; show the current scope; offer suggestions/recent searches; let people clear history; consider privacy before showing history. [S21] [S65]
- **Entering data.** Pre-gather information and prefer choices over typing; validate dynamically and show errors near the field; make required data clear; never prepopulate a password field. [S22] [S17]
- **Onboarding.** Keep it fast, optional, and interactive; prefer context-specific tips; don't repeat a skipped tutorial; teach the app, not the system; postpone nonessential setup and ask for permissions in context. [S23]
- **Settings.** Ship good defaults, minimize the number of settings, respect system settings, and keep task-specific options next to the task instead of in a separate settings area. [S24]
- **Undo and redo.** Make undo predictable, show its result, allow multiple undos, don't redefine standard gestures (three-finger swipe, shake), and use system symbols if buttons are needed. [S25]
- **Launch.** Launch quickly; a launch screen should resemble the first screen, with no text, and should avoid logos or other branding elements unless they're a fixed part of the app's first screen; restore the previous state on restart. [S27]
- **Writing.** Use clear, action-oriented labels; keep capitalization consistent; give empty states a next step; place errors next to the problem and say how to fix them; avoid blame and filler. [S17]
- **Branding defers to content.** Use accent color judiciously for primary actions or status; custom fonts must remain legible and support Dynamic Type and Bold Text; express brand through familiar components rather than replacing them. [S12]
- **Motion.** Add motion purposefully and briefly; in apps, generally avoid adding motion to frequent UI interactions; let people cancel motion and honor Reduce Motion with fades instead of movement. [S9] [S11]
- **Accessibility.** System colors, system components, Dynamic Type, and multiple cues (not color alone) are the default path to accessible interfaces; details and criteria are in `skills/ux-accessibility/references/a11y.md`. [S11] [S5]
- **Privacy.** Ask only for what the feature needs, explain the reason when requesting permission, and handle personal data with care. [S36] [S2]
