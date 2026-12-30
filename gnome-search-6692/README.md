# GNOME Search sample-app verification — 30 December 2026

Ubuntu 26.04.1 x86_64, GNOME, Swift 6.2.4, actual Telegram Linux client (Debug), offline stock sample account. No real account data.

Telegram snapshot: d83248f505bd85aed212d1c39df52d7ac449ecc8; pinned Loom 1be4d1119016d35a259ba3063980c4d4f13bc825, with the exact candidate GNOME Search implementation. Local unrelated upstream compatibility fixes and a local LLVM backend build workaround were needed to build this snapshot; they are not included in the Loom PR. Source files: Swift baba3b50b71da873f30adfb26a607c48eb8442d7; Rust b95f66b90573616a0076cc7846e722ea3bc1a328. The GNOME Search declarations are identical to the verified build; unrelated upstream declarations are preserved in the PR.

Executable SHA-256: 0a0dec94400f0d7ab54ec0e520ab09ece815d90ad3f34099c3d1c024a2a2d6f2.

The repository's existing TelegramHost search check (packages/TelegramHost/Tests/search/check.py, private D-Bus session) returned Alice Cooper → Media Lab in both runs, exit 0. Control left the chat unopened; invoking the D-Bus activation displayed Alice Cooper's chat and message composer. The actual rendered screenshots are unmodified.

- [Control (no activation)](shot-control.png)
- [Activation](shot-activate.png)

These are two conditions of the candidate executable, not a full-app before/after benchmark. Not tested on macOS or Windows; GNOME Search is a Linux portal.
AI-assisted.
