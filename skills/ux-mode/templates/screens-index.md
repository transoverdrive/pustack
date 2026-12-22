# Screen index: <product and surface>

> Keep this at `index.md` in the screen definition location (AGENTS declaration). If AGENTS links a form, its field names and locations apply. Always rewrite it to the current state and leave history to the repository.

## Information architecture

<grouping and hierarchy of screens>

## Navigation

<navigation structure such as tabs, stacks, drawers, and modals. If it differs by surface, write it per surface>

## Screens

| Screen ID | Name | Screen definition | Shipping surface | Intended navigation location |
|---|---|---|---|---|
| <screen_id> | <name> | <path of `<screen_id>.md`> | <surface ID> | <place in a tab or stack> |

## Key tasks

| Task | Entry screen | Main path | End screen | Where to continue after failure, interruption, or authentication |
|---|---|---|---|---|
| <what the user wants to finish> | <screen_id> | <order of screen_ids passed through> | <screen_id> | <for each case where failure, interruption, or authentication takes the user off the screen, the screen and position where the user continues. "None" if there is none. Recovery within one screen goes in that screen's state matrix> |

## Deep link entry points

| Entry path | Destination screen | Context needed | Return after completion |
|---|---|---|---|
| <path> | <screen_id> | <authentication, prior state> | <screen and position to return to> |

## Decisions

<navigation changes, added and removed screens, and per-platform navigation differences with reasons. For each, the date and the Epic/CR that decided it>
