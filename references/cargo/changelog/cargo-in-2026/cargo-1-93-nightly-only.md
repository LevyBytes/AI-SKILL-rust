# Cargo 1.93 (2026-01-22): Nightly only

- 🔥 `-Zrustc-unicode` enables `rustc`'s unicode error format in Cargo's error messages.
  [#16243](https://github.com/rust-lang/cargo/pull/16243)
- 🔥 `-Zrustdoc-mergeable-info` leverages rustdoc's mergeable crate info, so
  `cargo doc` can merge cross-crate information (like the search index, source
  files index) from separate output directories, and run `rustdoc` in parallel.
  [docs](../../cargo-reference/unstable-features/rustdoc/output-format-depinfo-and-mergeable-info.md#rustdoc-mergeable-info)
  [#16309](https://github.com/rust-lang/cargo/pull/16309)
- 🔥 `cargo generate-lockfile` now has an unstable `--publish-time` flag that
  package resolution will not consider any package newer than the specified time.
  _This is not useful until registry index starts including the `pubtime` field._
  [#16265](https://github.com/rust-lang/cargo/pull/16265)
- `build-plan`: Remove the unstable feature `build-plan` entirely.
  The Cargo team are looking forward to other alternatives like
  [plumbing commands](https://github.com/crate-ci/cargo-plumbing),
  [`--[unit-graph](../../cargo-reference/unstable-features/output-and-reports/build-data-for-other-tools.md#unit-graph)](https://doc.rust-lang.org/nightly/cargo/reference/unstable.html#unit-graph),
  and [structured logging](../../cargo-reference/unstable-features/output-and-reports/build-analysis-timings-and-messages.md#build-analysis)
  helping to fill the gap.
  [#16212](https://github.com/rust-lang/cargo/pull/16212)
- `native-completions`: Put host-tuple before actual tuples
  [#16327](https://github.com/rust-lang/cargo/pull/16327)
- `native-completions`: include `all` in `cargo tree --target` candidates
  [#16322](https://github.com/rust-lang/cargo/pull/16322)
- `native-completions`: don't wrap completion item help in parenthesis
  [#16215](https://github.com/rust-lang/cargo/pull/16215)
- `native-completions`: Add more native completions  for `cargo tree`
  [#16296](https://github.com/rust-lang/cargo/pull/16296)
- `native-completions`: `--package` on various commands
  [#16210](https://github.com/rust-lang/cargo/pull/16210)
- `update-breaking`: silent failure on non-matching package specs with --breaking
  [#16276](https://github.com/rust-lang/cargo/pull/16276)
- `-Zbindeps`: do not propagate artifact dependency to proc macro or build deps
  [#15788](https://github.com/rust-lang/cargo/pull/15788)
- `-Zbuild-analysis`: Emit timing-info logs with JSONL-based logging
  infrastructure. Logs are stored in `~/.cargo/log/` with unique files
  per cargo invocation.
  [#16150](https://github.com/rust-lang/cargo/pull/16150)
  [#16179](https://github.com/rust-lang/cargo/pull/16179)
  [#16303](https://github.com/rust-lang/cargo/pull/16303)
  [#16337](https://github.com/rust-lang/cargo/pull/16337)
- `-Zbuild-analysis`: emit rebuild reason log entry.
  [#16203](https://github.com/rust-lang/cargo/pull/16203)
- `-Zbuild-build`: Add test for LTO
  [#16277](https://github.com/rust-lang/cargo/pull/16277)
- `-Zbuild-dir-new-layout`: Better divide old / new layout
  [#16304](https://github.com/rust-lang/cargo/pull/16304)
- `-Zbuild-dir-new-layout`: Clean hosts builds with new layout
  [#16300](https://github.com/rust-lang/cargo/pull/16300)
- `-Zbuild-dir-new-layout`: Put examples in their unit dir in new layout
  [#16335](https://github.com/rust-lang/cargo/pull/16335)
- `-Zcargo-lints`: show lint error number
  [#16320](https://github.com/rust-lang/cargo/pull/16320)
  [#16324](https://github.com/rust-lang/cargo/pull/16324)
- `-Zconfig-include`: Allow using `optional = true` to silently skip
  missing config files.
  [#16103](https://github.com/rust-lang/cargo/pull/16103)
  [#16174](https://github.com/rust-lang/cargo/pull/16174)
  [#16180](https://github.com/rust-lang/cargo/pull/16180)
- `-Zconfig-include`: disallow glob and template syntax in `include.path`
  [#16285](https://github.com/rust-lang/cargo/pull/16285)
- `-Zconfig-include`: remove support of single string shorthand
  [#16298](https://github.com/rust-lang/cargo/pull/16298)
- `-Zgit`: Support shallow fetch for Git CLI backend (`net.git-fetch-with-cli`)
  [#16156](https://github.com/rust-lang/cargo/pull/16156)
- `-Zgit`: Add more git fetch-index backend interop tests
  [#16162](https://github.com/rust-lang/cargo/pull/16162)
- `-Zscript`: Update script tests from rustc's test suite
  [#16169](https://github.com/rust-lang/cargo/pull/16169)
  [#16334](https://github.com/rust-lang/cargo/pull/16334)
- `-Zscript`: Fallback to non-canonical path for workspace-path-hash.
  This ensure script paths that cannot be canonicalized, like `memfd`,
  still work.
  [#16248](https://github.com/rust-lang/cargo/pull/16248)
- `-Zwarnings`: build.warnings=deny shouldn't block hard warnings
  [#16213](https://github.com/rust-lang/cargo/pull/16213)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
