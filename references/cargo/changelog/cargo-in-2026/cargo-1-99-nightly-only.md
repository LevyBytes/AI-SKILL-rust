# Cargo 1.99 (2026-10-01): Nightly only

- `native-completions`: complete paths for cargo run arguments
  [#17284](https://github.com/rust-lang/cargo/pull/17284)
- `native-completions`: don't panic during completions when rustup is unavailable
  [#17263](https://github.com/rust-lang/cargo/pull/17263)
- `rustdoc-output-format`: document the `--output-format` for `cargo doc`.
  [#17325](https://github.com/rust-lang/cargo/pull/17325)
- `update-breaking`: remove stray `directory` metavar from `cargo update --breaking` option
  [#17319](https://github.com/rust-lang/cargo/pull/17319)
- `-Zbindeps`: Fixed panics by registering transitive artifact dependency targets
  [#17135](https://github.com/rust-lang/cargo/pull/17135)
- `-Zbuild-analysis`: emit build-started JSON message with run_id
  [#16632](https://github.com/rust-lang/cargo/pull/16632)
- `-Zbuild-dir-new-layout`: Reworked how we enable the new build-dir layout on nightly
  [#17272](https://github.com/rust-lang/cargo/pull/17272)
- `-Zbuild-dir-new-layout`: Enable build-dir layout v2 on nightly by default
  [#17258](https://github.com/rust-lang/cargo/pull/17258)
- `-Zbuild-dir-new-layout`: Reduce rustc `-L` args used in the new `build-dir` layout
  [#17168](https://github.com/rust-lang/cargo/pull/17168)
- `-Zbuild-dir-new-layout`: Do not include proc-macro deps in rustc search path args
  [#17236](https://github.com/rust-lang/cargo/pull/17236)
- `-Zcargo-lints`: Remove complexity, perf, and nursery lint groups
  [#17307](https://github.com/rust-lang/cargo/pull/17307)
- `-Zcargo-lints`: Ensure diagnostic titles work without snippets
  [#17304](https://github.com/rust-lang/cargo/pull/17304)
- `-Zcargo-lints`: bound transitive unused dependency traversal
  [#17251](https://github.com/rust-lang/cargo/pull/17251)
- `-Zcargo-lints`: Rename redundant_readme to manual_readme
  [#17288](https://github.com/rust-lang/cargo/pull/17288)
- `-Zcargo-lints`: Fix manual_readme lint for lower-priority README files
  [#17208](https://github.com/rust-lang/cargo/pull/17208)
- `-Zcargo-lints`: Remove `new_implicit_minimum_version_req` (#16321)
  [#17249](https://github.com/rust-lang/cargo/pull/17249)
- `-Zcargo-lints`: Gate blanket_hint_mostly_unused with -Zprofile-hint-mostly-unused
  [#17313](https://github.com/rust-lang/cargo/pull/17313)
- `-Zcargo-lints`: add context to lints documentation
  [#17273](https://github.com/rust-lang/cargo/pull/17273)
- `-Zcargo-lints`: Better match clippy in lint section titles
  [#17190](https://github.com/rust-lang/cargo/pull/17190)
- `-Zcargo-lints`: Clarify MSRV for lints
  [#17184](https://github.com/rust-lang/cargo/pull/17184)
- `-Zembed-metadata`: Allow setting `-Zembed-metadata` value from the config
  [#17266](https://github.com/rust-lang/cargo/pull/17266)
- `-Zembed-metadata`: Rename `-Zno-embed-metadata` to `-Zembed-metadata=no`
  [#17149](https://github.com/rust-lang/cargo/pull/17149)
- `-Zmin-publish-age`: Report the min-publish-age in the lock message
  [#17328](https://github.com/rust-lang/cargo/pull/17328)
- `-Zmin-publish-age`: Make min-publish-age relative to `--publish-time`
  [#17327](https://github.com/rust-lang/cargo/pull/17327)
- `-Zrustdoc-mergeable-info`: don't use mergeable info and json together
  [#17336](https://github.com/rust-lang/cargo/pull/17336)
- `-Zrustdoc-mergeable-info`: Pass rustdoc flags to the final CCI merge step
  [#17269](https://github.com/rust-lang/cargo/pull/17269)
- `-Zrustdoc-mergeable-info`: rename the doc parts metadata params
  [#17234](https://github.com/rust-lang/cargo/pull/17234)
- `-Zsbom`: Include SBOM outputs in fingerprints
  [#17216](https://github.com/rust-lang/cargo/pull/17216)
- `-Ztrim-paths`: honor workspace prefix override from env
  [#17349](https://github.com/rust-lang/cargo/pull/17349)
- `-Ztrim-paths`: workspace remap under `-Zroot-dir`
  [#17337](https://github.com/rust-lang/cargo/pull/17337)
- `-Ztrim-paths`: unambiguous and reversible remap rules
  [#17302](https://github.com/rust-lang/cargo/pull/17302)
  [#17338](https://github.com/rust-lang/cargo/pull/17338)
- `-Ztrim-paths`: emit unremap files for final artifacts
  [#17303](https://github.com/rust-lang/cargo/pull/17303)
  [#17326](https://github.com/rust-lang/cargo/pull/17326)
- `-Ztrim-paths`: gate trim-paths tests on split debuginfo support
  [#17256](https://github.com/rust-lang/cargo/pull/17256)
- `-Ztrim-paths`: re-enable lldb debugger tests
  [#17223](https://github.com/rust-lang/cargo/pull/17223)
- `-Ztrim-paths`: exercise GDB on windows-gnu
  [#17221](https://github.com/rust-lang/cargo/pull/17221)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
