# Roblox UI components and responsive layout

Refer to [[Measured HUD and menu anatomy]] for the information hierarchy. For the look, use [[Plunium screen UI style]]: sharp flat panels, gradient headers, a neutral grey body and heavy white Montserrat with black outlines. (An older version of this note proposed navy panels with cream text. That was never used.) Build the kit from production components, then assemble screens from those components.

| Component | Roblox implementation | Starting point and behaviour |
| --- | --- | --- |
| NavigationButton | TextButton with ImageLabel, two axis layout children and size constraints | Make icon and short verb feel like one tap target. Use consistent pressed, selected, disabled and badge states. |
| StatCounter | Frame with paired Icon and TextLabel in UIListLayout | Keep the icon's aspect and minimum width. Format abbreviations and units consistently. Set aside enough width for the longest supported value. |
| ActionPrompt | Dedicated screen region with contextual prompt or input glyph | Use one main action and reveal it only when the target is valid. Show state text, input glyph and progress. |
| CollectionCard | ImageButton or TextButton, portrait, state glyph and nameplate | Tint undiscovered cards with a silhouette. Preserve core shape and use a label for state. Clear selection correctly when data changes. |
| ProgressRow | Frame with clipped horizontal fill, status label and icon | Clamp fill 0–1 and update on state events or timer ticks. Maintain contrast over full and empty fill. |
| ShopCard | Frame with title, icon, property comparison and action group | Show affordances for buy, equip, equipped and unavailable. Retain same item data and icon across views. |

## Recommended hierarchy for a new screen

```text
ScreenGui
  SafeAreaRoot
    PersistentHUD
      Navigation / Vitals / Hotbar
    ActionHUD
      Prompt / BreakProgress / CarryStatus
    Panels
      Inventory / Collection / Shop
    Feedback
      Toasts / RewardSummary
```

Use scale for anchors and widths that adapt to viewport. Use offsets for padding and touch minimums. Use AnchorPoint to keep edges stable. Constrain panel size and use a ScrollingFrame for overflow. Separate application state from navigation and state transitions. The safe area should respect device insets and reserved controls. Use Keyboard and Gamepad mappings, avoid relying on hover. [Roblox UI position and size](https://create.roblox.com/docs/ui/position-and-size) · [UI layout structures](https://create.roblox.com/docs/ui/list-flex-layouts)

Start with at least a 44-pixel touch region in the design mock, then verify actual target size on devices. For desktop the Index can use a landscape side/detail layout. For narrow layouts use a single collection column with the selected card below or a separate detail sheet. On phones, the side growth drawer can close into a tab during pursuit. Use the outline widths in the style page and review outlines and text at the final rendered scale. Keep each HUD item in the same corner on every device and scale it down; move it only for a real overlap. If the run panel can cover the carried item, anchor it to a safe edge and hide the lowest priority notifications.

Test zoom, input mode switch and 1-, 4- and high-value abbreviated counters. Use Studio's device modes to verify that a modal can be closed after entering with keyboard, touch or gamepad. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes)
