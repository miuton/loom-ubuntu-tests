# Telegram Loom on Ubuntu — Linux regression checks

[Swift 6.2.4 incremental build metadata on Linux](PRIORS.md) · [GNOME test plan](TEST-PLAN.md)

## Short chat scrolling

A community regression test for [telegram-macos #3995](https://github.com/TelegramMessenger/telegram-macos/pull/3995). The upstream fix by Jevga22 prevents an unconsumed wheel event from being handed back to a short chat until the stack overflows.

**26 December 2026 · PASS on two local Debug builds based on [f27f195d](https://github.com/TelegramMessenger/telegram-macos/tree/f27f195d8581d0c483d2abadc21ab10a0410606f).** Both processes completed 240 synthetic scroll commands in the offline Lab Channel. Both final UI trees contained the channel header and its two messages. The two builds include the same upstream scroll fix.

[Run the test](#run-the-test) · [Results](#results) · [Next tests](TEST-PLAN.md) · [Upstream hardware checklist](https://github.com/TelegramMessenger/telegram-macos/issues/3884)

## Run the test

Use a trusted Linux **Debug TelegramHost** from the [official loom branch](https://github.com/TelegramMessenger/telegram-macos/blob/loom/packages/TelegramHost/README.md), with its resources, helpers and runtime dependencies installed. Run the command from this repository with Bash, GNU coreutils and Python 3. Pass the executable produced by TelegramHost. The separately distributed Telegram Desktop app has a different CLI.

```bash
bash scripts/check-wheel.sh /path/to/TelegramHost/.build/debug/Telegram
```

The [script](scripts/check-wheel.sh) creates a private temporary directory, redirects HOME and the XDG configuration, data and cache directories, and passes a fresh root and an empty media folder to the built-in offline sample account. No sign-in or API credentials are required. It unsets WAYLAND_DISPLAY to match the local launcher. This screenshot run cannot establish native Wayland behavior.

1. Open the English sample fixture at 900 × 640 and scale 1. Wait three seconds.
2. Click the first chat at (118, 123). Wait three seconds for **Lab Channel** to appear. Its two messages fit in the viewport.
3. Send 120 pairs of opposite vertical scroll commands at (608, 325) with deltas +40 and −40.
4. Wait two seconds. Capture the UI tree and a PNG. The process must exit successfully within 100 seconds.

The expected last line is

```text
PASS: Lab Channel and both sample messages present after 240 scroll commands
```

A crash or timeout fails the run. If the sample, title, messages or capture cannot be verified, check the local artifacts before attributing the outcome to scrolling. A changed fixture, localization or startup time can invalidate the fixed coordinates. The script checks the final state. It does not count events delivered by a physical mouse.

The temporary directory is printed at startup. Inspect `after.png`, `after.json` and `run.log` locally. Share only reviewed sample screenshots and redacted observations. Keep the generated profile, logs and UI tree private.

## Results

| Build on Ubuntu 26.04.1 LTS, x86_64 | Exit | Final tree | Screenshot |
|---|---:|---|---|
| Base local Debug build | 0 | Lab Channel and both posts | [Base](screenshots/base.png) |
| Local variant with test-network loading timeouts | 0 | Lab Channel and both posts | [Variant](screenshots/local.png) |

The screenshots show the same offline fixture. The local timeouts apply to test-network requests and are outside the scope of this regression test. The status text in the title bar belongs to the fixture. The offline account was confirmed in the startup log.

![Lab Channel after the base build completed the synthetic wheel sequence](screenshots/base.png)

### Build provenance

- Application source [f27f195d](https://github.com/TelegramMessenger/telegram-macos/commit/f27f195d8581d0c483d2abadc21ab10a0410606f), [Loom 4fb9f3c9](https://github.com/TelegramMessenger/Loom/tree/4fb9f3c9496807342d10e802cbc0b94e20bfe360), Swift 6.2.4. Host desktop was GNOME in a Wayland session. The test used TelegramHost's screenshot driver.
- Both builds used a local build-script override for a [SwiftPM backport](https://github.com/swiftlang/swift-package-manager/pull/10744) and a telegram-ios checkout at `d97259c9` instead of the pinned `32c67f04`. These results cover local builds only. A clean run with upstream dependencies remains open.
- The [upstream fix](https://github.com/TelegramMessenger/telegram-macos/commit/ef209e2b74090be8efd3c69a61be7c6a373e8313) is present in both builds. The Git blob for [PlatformEvents.swift](https://github.com/TelegramMessenger/telegram-macos/blob/e8b03fda4a3dcac510809d5a1baa5e8847627e97/packages/SharedCore/Sources/LoomSignalBridge/PlatformEvents.swift#L59-L67) also matched at `e8b03fda`. That newer revision was inspected only.
- An earlier crash on `73c4bd57` had over 56,000 stack frames. The tail included `LoomView.scroll`, `ChatHistoryPins` and `Screen.passWheel`, consistent with #3995. A separate off-main style diagnostic does not establish the cause. The earlier binary was not rerun as a negative control.
- Sample startup also logged SQLite messages about table `t19` and rejected arguments for `media.transferStatus`. Their user-visible impact is unknown. Neither prevented the two posts from appearing.
- Physical input, Windows, macOS and VoiceOver remain unverified. No real chats, live calls or server behavior are covered.

This repository contains independent test material. The application, engine and fix are maintained by their respective upstream projects.
