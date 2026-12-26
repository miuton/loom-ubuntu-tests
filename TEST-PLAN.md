# Ubuntu test plan

The next milestone is a reproducible result on a clean checkout of [telegram-macos/loom](https://github.com/TelegramMessenger/telegram-macos/tree/loom). Only the [local short chat check](README.md#results) has passed so far. The items below are planned checks. They do not reserve upstream tasks or assert new defects.

## 1. Establish a clean reference

- [ ] Record the application SHA, pinned Loom and telegram-ios revisions, Swift and SwiftPM versions, build mode and any deviations. Use an independent build directory and the [TelegramHost instructions](https://github.com/TelegramMessenger/telegram-macos/blob/loom/packages/TelegramHost/README.md). If a pinned object cannot be retrieved, report that prerequisite separately.
- [ ] Run [check-wheel.sh](scripts/check-wheel.sh) three times with a new sample root each time. Record each exit status and inspect the sample screenshot. Compare startup warnings with a second launch using the same offline fixture.
- [ ] On a physical GNOME desktop, check the native Wayland and XWayland paths separately. Verify which backend was actually used. Scroll a short chat, a long history and the boundary between chat and list. Each turn should reach the intended list once. Test a real wheel and touchpad, then verify that selection and typing still work.

## 2. Check sound and input selection

Related upstream work includes [the real hardware checklist](https://github.com/TelegramMessenger/telegram-macos/issues/3884), [Linux microphone capture](https://github.com/TelegramMessenger/telegram-macos/issues/2833) and [call device limitations](https://github.com/TelegramMessenger/telegram-macos/issues/2839#issuecomment-8018078816).

- [ ] With the offline sample account, play known audio and unplug the headset during playback. Record the output device before and after, whether playback follows the system route, and whether the UI stays responsive.
- [ ] Use two distinguishable synthetic input sources first. Pick each source in turn and check that a ten-second recording contains the selected signal. Compare with the default device. Record sample count, duration and a level plot. Use Ubuntu 24.04 with PipeWire for the upstream acceptance run.
- [ ] Exercise permission denial, device removal, cancellation during a callback and the ALSA fallback. Check that resources are released and a new capture can start. Test any physical recording in a controlled setting with consent.
- [ ] Treat live calls as a separate test. Device selection during a recording is insufficient evidence for the WebRTC route. Use consenting test participants only.

## 3. Check GNOME behavior

- [ ] At 100%, 125%, 150% and 200%, inspect the bottom bar after launch, resize and a display change. Record scale, renderer and whether each icon is missing, blurred or misplaced. Check helper startup before classifying a rendering failure. Compare with [#4223](https://github.com/TelegramMessenger/telegram-macos/pull/4223).
- [ ] Check IME composition, clipboard text, images and files in both directions, file portals, drag and drop, tray behavior and screen reader navigation. Use generated sample data.
- [ ] Log CPU and proportional memory for the client and all helpers at 0, 15, 30 and 60 minutes. Keep visible, minimized and scrolling runs separate. Repeat anomalous runs in Release before drawing performance conclusions.

## 4. Keep server tests separate

These cases require an authorized test environment. They are outside the offline sample run.

- [ ] Compare a successful history response, an empty history, a delayed response and a server error. Check that retry recovers and that an earlier timer cannot replace a newer success.
- [ ] Check both feed tabs. Respect server wait intervals. Record only the response category and visible result.
- [ ] Use a valid and a revoked call invitation within the same test network. Compare the error state for a transient lookup failure. A lookup in the production network cannot validate a test-network invitation.

## Evidence for an upstream report

For each failure, record the exact revisions, OS, session and renderer, smallest steps, expected and actual behavior, repeat count and a sanitized trace. Check the latest linked work and open PRs before proposing a fix. Distinguish an upstream regression from a local packaging issue. Use only reviewed sample media in public. Never attach a profile, raw logs, invitation, account details or credentials.
