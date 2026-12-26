# Ubuntu · Swift 6.2.4 misses App metadata in the engine rebuild test

26 December 2026 · Ubuntu 26.04.1 LTS, x86_64 · Swift and SwiftPM 6.2.4 · Debug.

The [engine regression test](https://github.com/TelegramMessenger/telegram-macos/blob/daaa9e7e2b473b9a4f5ec7807940efebcbd5fa75/tools/engine/test_stage.py#L382-L401) added in [#4265](https://github.com/TelegramMessenger/telegram-macos/pull/4265) stops before it checks whether a change to the engine rebuilds its consumer. An [earlier report](https://github.com/TelegramMessenger/telegram-macos/issues/3884#issuecomment-8092328249) also mentions the failed test. This follow-up isolates the file layout and checks both compiler configurations.

## Reproduce in telegram-macos

With Swift 6.2.4 on PATH, run from the root of the official loom checkout.

```sh
swift --version
swift build --version
python3 -B tools/engine/test_stage.py DependentTests.test_a_changed_engine_module_rebuilds_what_uses_it
```

On both 4ef4f010 and daaa9e7e the full test file ran 48 tests with one failure and one Windows-only skip. The focused test failed at the same assertion on 4ef4f010. The public Telegram-iOS checkout was loom-macos-pin at d97259c9. The focused test builds its own tiny Swift package.

```text
line 398, in test_a_changed_engine_module_rebuilds_what_uses_it
    self.assertTrue(kept)
AssertionError: [] is not true
```

On this toolchain, the files are named after the build record. The parent directory identifies the module.

```text
.build/x86_64-unknown-linux-gnu/debug/App.build/master.priors
.build/x86_64-unknown-linux-gnu/debug/Engine.build/master.priors
```

The original glob, `App*.priors`, finds neither. A fallback must select the App target specifically. Searching every .priors file would mix in the Engine target. Preserve the existing lookup for toolchains that use it, the check for nonempty metadata, the check for the unused declaration and the final executable output check.

## Standalone experiment

Run from this repository with Python 3 and the same Swift toolchain. The [probe](scripts/check-priors.py) creates an independent Swift package in a temporary directory. No account or Telegram binary is involved.

```sh
python3 scripts/check-priors.py
python3 scripts/check-priors.py --without-flag
```

Each invocation builds once, checks the App metadata, inserts a stored property ahead of the property read by the consumer and runs again. Expected output changes from `old` to `new`. The control removes the Debug compiler setting. The output reports whether the upstream glob would miss the metadata.

### Results from five alternating pairs of clean runs

| Engine configuration | Glob missed App metadata | App metadata contained Unused | Output old → new | Second run SIGSEGV |
|---|---:|---:|---:|---:|
| With -disable-incremental-imports | 5/5 | 0/5 | 3/5 | 2/5 |
| Without the flag | 5/5 | 5/5 | 4/5 | 1/5 |

All ten runs produced one nonempty App.build/master.priors. In the three failing runs SwiftPM linked App without printing another compilation of Label.swift or main.swift. The second process returned −11. In all seven successful runs the log showed both consumer files compiling again.

A separate in-memory experiment on daaa9e7e changed only the upstream file selection to restrict *.priors to the App.build directory. Across six suite runs, four passed with one Windows-only skip each and two reached the final output check but ended with SIGSEGV in the second swift run. No upstream test was edited on disk.

The filename mismatch is reproducible. The intermittent crash also occurred without the flag, so these results cannot attribute it to #4265. The sample size is too small to compare crash rates. This tests an incremental build fixture, not a crash in the Telegram client. Swift 6.4.4, Windows and macOS were not tested here.
