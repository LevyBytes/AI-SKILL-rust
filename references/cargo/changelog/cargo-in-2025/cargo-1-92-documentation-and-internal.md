# Cargo 1.92 (2025-12-11): docs and internal changes

## Documentation

- 🎉 Add a new "Optimizing Build Performance" chapter
  [#15924](https://github.com/rust-lang/cargo/pull/15924)
  [#15970](https://github.com/rust-lang/cargo/pull/15970)
  [#15991](https://github.com/rust-lang/cargo/pull/15991)
  [#16078](https://github.com/rust-lang/cargo/pull/16078)
  [#16085](https://github.com/rust-lang/cargo/pull/16085)
  [#16107](https://github.com/rust-lang/cargo/pull/16107)
  [#16108](https://github.com/rust-lang/cargo/pull/16108)
- Clarify git sources vs git registries in source replacement documentation
  [#15974](https://github.com/rust-lang/cargo/pull/15974)
- Clarify what we mean by omitting features in registry index documentation
  [#15957](https://github.com/rust-lang/cargo/pull/15957)
- Clarify the role of the lockfile in dependency resolution
  [#15958](https://github.com/rust-lang/cargo/pull/15958)
- Clarify multiple version requirement behavior
  [#15979](https://github.com/rust-lang/cargo/pull/15979)
- Clarify that `target.<cfg>.linker` is supported
  [#16112](https://github.com/rust-lang/cargo/pull/16112)
- Explain Cargo config deserialization internals
  [#16105](https://github.com/rust-lang/cargo/pull/16105)
  [#16094](https://github.com/rust-lang/cargo/pull/16094)
- contrib: Move docs building process to contributor guide
  [#15854](https://github.com/rust-lang/cargo/pull/15854)
- SemVer: Recommend `package.rust-version` in the Rust version section
  [#15806](https://github.com/rust-lang/cargo/pull/15806)

## Internal

- Make GlobalContext Sync
  [#15967](https://github.com/rust-lang/cargo/pull/15967)
- Centralize Cargo console output styling
  [#16124](https://github.com/rust-lang/cargo/pull/16124)
  [#16135](https://github.com/rust-lang/cargo/pull/16135)
- Refactor `Layout` into `BuildDirLayout` and `ArtifactDirLayout`
  [#16092](https://github.com/rust-lang/cargo/pull/16092)
- cargo-test-support: Add track_caller to know the actual failure
  [#16069](https://github.com/rust-lang/cargo/pull/16069)
- cargo-test-support: Added better filesystem layout testing harness
  [#15874](https://github.com/rust-lang/cargo/pull/15874)
- cargo-util-schemas: Move lockfile schemas in
  [#15980](https://github.com/rust-lang/cargo/pull/15980)
  [#15990](https://github.com/rust-lang/cargo/pull/15990)
  [#16039](https://github.com/rust-lang/cargo/pull/16039)
- ci: Skip check-version-bump ci job in forks
  [#15959](https://github.com/rust-lang/cargo/pull/15959)
- config: various internal cleanup and refactor for `ConfigValue`
  [#16067](https://github.com/rust-lang/cargo/pull/16067)
  [#16084](https://github.com/rust-lang/cargo/pull/16084)
  [#16091](https://github.com/rust-lang/cargo/pull/16091)
  [#16100](https://github.com/rust-lang/cargo/pull/16100)
  [#16109](https://github.com/rust-lang/cargo/pull/16109)
- perf: JSON message with less allocations
  [#16130](https://github.com/rust-lang/cargo/pull/16130)
- test: null-terminated path for reserved windows name detection
  [#16052](https://github.com/rust-lang/cargo/pull/16052)
- test: Don't look for a specific ANSI color
  [#16118](https://github.com/rust-lang/cargo/pull/16118)
- test: Fix test that assumes `CARGO_CFG_TARGET_FAMILY` is a single value
  [#16079](https://github.com/rust-lang/cargo/pull/16079)
- Update dependencies.
  [#15988](https://github.com/rust-lang/cargo/pull/15988)
  [#15984](https://github.com/rust-lang/cargo/pull/15984)
  [#15989](https://github.com/rust-lang/cargo/pull/15989)
  [#15992](https://github.com/rust-lang/cargo/pull/15992)
  [#15993](https://github.com/rust-lang/cargo/pull/15993)
  [#16009](https://github.com/rust-lang/cargo/pull/16009)
  [#16031](https://github.com/rust-lang/cargo/pull/16031)
  [#16034](https://github.com/rust-lang/cargo/pull/16034)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
