# Notifications

Gives people timely, high-value information they can understand at a glance; requires consent and appears as banners, Lock Screen items, badges, or Notification Center items. [S96]

## Use / avoid
- **Use.** Provide concise, informative notifications and avoid sending multiple notifications for the same thing. [S96]
- **Use.** Prefer notification actions that let people perform common tasks without opening the app; use a short title-case label and a recognizable icon. [S96]
- **Use.** Handle foreground notifications gracefully (e.g., badge increment or subtle data insertion) since banners don't appear while the app is in front. [S96]
- **Use.** Write a short title if it adds context; otherwise let the system show the app name; use complete sentences and sentence case for body. [S96]
- **Use.** Provide generically descriptive body text for hidden previews (e.g., Friend request, New comment). [S96]
- **Use.** Badge only for unread notification count; keep it up to date; reducing count to zero removes related notifications from Notification Center. [S96]
- **Avoid.** Avoid sending a notification telling people to perform tasks within the app; use actions instead. [S96]
- **Avoid.** Don't use a notification for an error message; use an alert. [S96]
- **Avoid.** Avoid including sensitive, personal, or confidential information. [S96]
- **Avoid.** Avoid including app name or icon in content (system displays them). [S96]
- **Avoid.** Don't use a badge for non-notification data or mimic badge appearance in custom UI. [S96]
- **Avoid.** Don't rely on badges alone for essential information (people can disable them). [S96]

## Variants
- Styles: banner/view on Lock Screen/Home Screen/desktop, app icon badge, Notification Center item. [S96]
- Communication notifications with prominent contact images/group names; noncommunication notifications with app icon. [S96]
- Customizable detail view with up to four action buttons and icons; optional sound. [S96]
- Hidden-previews placeholder text. [S96]

## Size and layout

| Item | Value | Unit | Source ID |
|---|---|---|---|
| Notification dimensions | use system component (HIG publishes no fixed sizes) | — | S96 |
| Action buttons | up to four | buttons | S96 |

## States
- Unread badge count; reducing count to zero removes related notifications from Notification Center. [S96]
- Foreground state: notifications don't appear while app is frontmost but app receives the information. [S96]
- Hidden previews state shows app icon and default title Notification with body placeholder. [S96]

## Behavior
- Tap notification to open app to related content; action buttons perform without opening app. [S96]
- System displays title at top, app icon at leading edge; badge disappears after people address unread notifications. [S96]
- People control notification styles/delivery times in Settings; app must get consent before sending. [S96]

## Platform notes
- **iOS, iPadOS.** Same shared guidance on iOS/iPadOS (banner/Lock Screen/Home Screen, badge on app icon, Notification Center); no iOS-specific section beyond shared. [S96]
- macOS/tvOS/visionOS/watchOS supported; watchOS includes double-tap response order guidance. [S96]

## Sources
- [S96] Notifications — https://developer.apple.com/design/human-interface-guidelines/notifications (checked 2026-12-22; latest change-log entry: October 24, 2023 | Updated watchOS platform considerations with guidance for presenting notification responses to double tap.; page notice: 2023-10-24 Updated watchOS platform considerations with guidance for presenting notification responses to double tap.)
