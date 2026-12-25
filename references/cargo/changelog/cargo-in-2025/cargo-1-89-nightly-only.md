# Cargo 1.89 (2025-08-07): Nightly only

- 🔥 `-Zno-embed-metadata`: This tells Cargo to pass the `-Zembed-metadata=no`
  flag to the compiler, which instructs it not to embed metadata within rlib
  and dylib artifacts. In this case, the metadata will only be stored in
  `.rmeta` files.
  ([docs](../../cargo-reference/unstable-features/enabling-unstable-features.md))
  [#15378](https://github.com/rust-lang/cargo/pull/15378)
- 🔥 Plumb rustc `-Zhint-mostly-unused` flag through as a profile option
  ([docs](../../cargo-reference/unstable-features/compiler-and-profile-settings/profile-hint-mostly-unused.md#profile-hint-mostly-unused-option))
  [#15643](https://github.com/rust-lang/cargo/pull/15643)
- Added the "future" edition
  [#15595](https://github.com/rust-lang/cargo/pull/15595)
- Added `-Zfix-edition`
  [#15596](https://github.com/rust-lang/cargo/pull/15596)
- Added perma unstable `--compile-time-deps` option for `cargo build`
  [#15674](https://github.com/rust-lang/cargo/pull/15674)
- `-Zscript`: Make cargo script ignore workspaces.
  [#15496](https://github.com/rust-lang/cargo/pull/15496)
- `-Zpackage-workspace`: keep dev-dependencies if they have a version.
  [#15470](https://github.com/rust-lang/cargo/pull/15470)
- Added custom completer for `cargo remove <TAB>`
  [#15662](https://github.com/rust-lang/cargo/pull/15662)
- Test improvements in prep for `-Zpackage-workspace` stabilization
  [#15628](https://github.com/rust-lang/cargo/pull/15628)
- Allow packaging of self-cycles with `-Zpackage-workspace`
  [#15626](https://github.com/rust-lang/cargo/pull/15626)
- With trim-paths, remap all paths to `build.build-dir`
  [#15614](https://github.com/rust-lang/cargo/pull/15614)
- Enable more trim-paths tests for windows-msvc
  [#15621](https://github.com/rust-lang/cargo/pull/15621)
- Fix doc rebuild detection by passing `toolchain-shared-resources` to get doc styled for rustdoc-depinfo tracking
  [#15605](https://github.com/rust-lang/cargo/pull/15605)
- Resolve multiple bugs in frontmatter parser for `-Zscript`
  [#15573](https://github.com/rust-lang/cargo/pull/15573)
- Remove workaround for rustc frontmatter support for `-Zscript`
  [#15570](https://github.com/rust-lang/cargo/pull/15570)
- Allow configuring arbitrary codegen backends
  [#15562](https://github.com/rust-lang/cargo/pull/15562)
- skip `publish=false` pkg when publishing entire workspace for `-Zpackage-workspace`.
  [#15525](https://github.com/rust-lang/cargo/pull/15525)
- Update instructions on using native-completions
  [#15480](https://github.com/rust-lang/cargo/pull/15480)
- Skip registry check if its not needed with `-Zpackage-workspace`.
  [#15629](https://github.com/rust-lang/cargo/pull/15629)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
