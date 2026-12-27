# Send can leave the round video preview open on GNOME Wayland

27 December 2026 · [Launch checklist, item 9](https://github.com/TelegramMessenger/telegram-macos/issues/3882) · [telegram-macos revision](https://github.com/TelegramMessenger/telegram-macos/commit/dac6dbc5b2cf8afa68b6e3c613def0de7b740ada) · Loom 8b1e4142

Ubuntu 26.04.1 LTS, x86-64, GNOME Shell 50.1, Wayland. Full debug build, dark theme, 1280 × 800, offline sample account on a laptop with a camera and microphone.

## Reproduction

1. Launch Telegram with a fresh sample profile and open Lab Group.
2. Switch the microphone to video. Hold the camera button and drag up to lock recording.
3. Record a few seconds, pause and wait for the thumbnail strip.
4. Click the blue paper plane immediately to the right of the strip once. Wait five seconds.

**Expected.** The preview closes and a new outgoing video message appears in the local chat, or the app explains why it cannot proceed.

**Observed twice.** The preview stayed open. On the repeat attempt the strip was still present after five seconds and the chat showed no new outgoing round video. The trash button worked. Escape also allowed cancellation. An earlier recording had appeared as an outgoing message in the same sample chat.

## Trimming in the same preview

With the thumbnail strip visible, drag its blue right handle to the left, then its blue left handle to the right. Both handles stayed in place. We expected the selected duration to shrink from the corresponding end. This was a separate manual check. Whether it shares a cause with the Send issue is unknown.

## Checks

The camera preview and timer worked. Local inspection of one recording from this test found 11.98 seconds of H.264 video (300 × 300) and an AAC track with a nonzero signal. We also observed audio output from the client during preview. The test covers local UI behavior only. Server delivery and the root cause remain unverified.

Manually tested on Linux. AI-assisted diagnostics and report.
