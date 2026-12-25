# Cargo 1.92 (2025-12-11): new features and changes

[24bb93c3...rust-1.92.0](https://github.com/rust-lang/cargo/compare/24bb93c3...rust-1.92.0)

## Added

- Add Ghostty as a supported terminal for term integration (OSC 9;4)
  [#15977](https://github.com/rust-lang/cargo/pull/15977)
- Add retry for `git fetch` failures in `net.git-fetch-with-cli` path
  [#16016](https://github.com/rust-lang/cargo/pull/16016)

## Changed

- Migrate some diagnostic formatting to rustc-like style (annotate-snippets style)
  [#15943](https://github.com/rust-lang/cargo/pull/15943)
  [#15945](https://github.com/rust-lang/cargo/pull/15945)
  [#16019](https://github.com/rust-lang/cargo/pull/16019)
  [#16035](https://github.com/rust-lang/cargo/pull/16035)
  [#16066](https://github.com/rust-lang/cargo/pull/16066)
  [#16113](https://github.com/rust-lang/cargo/pull/16113)
  [#16126](https://github.com/rust-lang/cargo/pull/16126)
- Suggested `cargo fix` command from compilation diagnostics is now more accurate.
  [#16127](https://github.com/rust-lang/cargo/pull/16127)
- Prefer unicode ellipses when truncating progress
  [#15955](https://github.com/rust-lang/cargo/pull/15955)
- Eliminate the last three "did you mean" warning phrasings
  [#15356](https://github.com/rust-lang/cargo/pull/15356)
- Clarify warning for using `features` or `default-features` in `patch`
  [#15953](https://github.com/rust-lang/cargo/pull/15953)
- Config parsing errors now show more precise key path with array index
  [#16004](https://github.com/rust-lang/cargo/pull/16004)
- Improve error message for `rust-version` incompatibility diagnostics
  [#16021](https://github.com/rust-lang/cargo/pull/16021)
- cargo-add: Report a missing source error for workspace dependencies
  [#16063](https://github.com/rust-lang/cargo/pull/16063)
- cargo-info: Suggest a more universal `cargo tree` command
  [#15954](https://github.com/rust-lang/cargo/pull/15954)
- cargo-publish: Switch the 'ctrl-c on wait' line to a help message
  [#15942](https://github.com/rust-lang/cargo/pull/15942)
- cargo-publish: soft-deprecate the `--token` option
  [#16046](https://github.com/rust-lang/cargo/pull/16046)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-192-2025-12-11).
