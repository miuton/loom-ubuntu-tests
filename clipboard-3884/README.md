## Key change
Preserve supported text MIME charsets when additional parameters are present in Linux clipboard offers. Keep the corresponding Rust normalization consistent.

## Reason
Ctrl+V previously left the composer empty for UTF-16LE and ISO-8859-1 offers with format=flowed. Related to #3884.

## Architecture
- Shared part: existing DesktopClipboardFormat normalization and corresponding Rust clipboard-format logic.
- Platform step: Linux desktop clipboard MIME matching; no Windows or macOS UI changes.
- Run on: Ubuntu 26.04.1 x86_64, isolated GNOME Shell/XWayland, software rendering (GNOME Shell 50.1; Intel UHD and NVIDIA RTX 2050 hardware present). macOS, Windows and native Wayland not verified with this build.

## Screenshot/video result (before/after)
| Case | Before | After |
|---|---|---|
| UTF-8 | [Screenshot](oldcase0.png) | [Screenshot](xcase0.png) |
| UTF-16LE | [Screenshot](oldcase1.png) | [Screenshot](xcase1.png) |
| ISO-8859-1 | [Screenshot](oldcase2.png) | [Screenshot](xcase2.png) |

## Confirmation
- Fix commit: 454f089a7e3f0a6bb5572fd9e8858e2437f3e36a, base ed2215f82cb41e14ecffb45d45b78011b350806b.
- Full sample app built successfully and launched in isolated XWayland. GTK4 offered one MIME target at a time; Ctrl+V produced Привет, A and café respectively. All three screenshots visually verified.
- Earlier before screenshots use older base 1ee88d1038249e8e1a8d07c7df070874350f1fdf; not a same-base A/B comparison.
- Build used public telegram-ios pin c97d9c5c6f13121ee7a07d28bc79cea30e3a5c77 and two local build workarounds in ThemeSettings.swift and WindowInput.swift, excluded from this commit. The latter removes the unavailable host pointer-button fallback. Native Wayland, pointer regressions and full Swift test suite remain unverified.
- Rust tests: 2 passed (including comparison to recorded Swift answers, not live Swift execution). git diff --check passed.
- Swift: 6 lines added, 6 removed. Replaced manual Latin-1 scalar appending and trailing NUL removal with standard UnicodeScalarView construction and byte trimming. 131,077 byte-exact equivalence comparisons passed. Optimized standalone benchmark (32 B, 4 KiB, 1 MiB): old/new 38.94/36.09, 30.36/26.25, 312.46/300.26 ms per batch respectively. Full app rebuilt and all three paste scenarios visually reverified.
- [x] I ran the full app with this change and saw the scoped clipboard behavior work, subject to the build limitations above.

AI-assisted.
