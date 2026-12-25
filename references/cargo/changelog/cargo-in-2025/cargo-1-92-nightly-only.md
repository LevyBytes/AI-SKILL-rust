# Cargo 1.92 (2025-12-11): Nightly only

- 🔥 `immediate-abort`: Add `panic=immediate-abort` support
  [#16041](https://github.com/rust-lang/cargo/pull/16041)
  [#16054](https://github.com/rust-lang/cargo/pull/16054)
- `-Zbuild-dir-new-layout`: Reorganize build-dir layout
  [#15947](https://github.com/rust-lang/cargo/pull/15947)
- `-Zbuild-std`: test move away from panic_immediate_abort
  [#16006](https://github.com/rust-lang/cargo/pull/16006)
- `-Zcargo-lints`: Add lint for global use of `hint-mostly-unused`
  [#15995](https://github.com/rust-lang/cargo/pull/15995)
- `-Zpublic-dependency`: `cargo add` now considers public dependencies when choosing a version
  [#15966](https://github.com/rust-lang/cargo/pull/15966)
- `-Zpublic-dependency`: Switch from `--depth public` to `--edges public` for `cargo tree` to display public dependencies
  [#16081](https://github.com/rust-lang/cargo/pull/16081)
- `-Zpublic-dependency`: Improve public-in-private manifest errors
  [#16002](https://github.com/rust-lang/cargo/pull/16002)
  [#16075](https://github.com/rust-lang/cargo/pull/16075)
- `-Zscript`: Improve frontmatter parsing error quality
  [#15972](https://github.com/rust-lang/cargo/pull/15972)
  [#15939](https://github.com/rust-lang/cargo/pull/15939)
  [#15952](https://github.com/rust-lang/cargo/pull/15952)
- `-Zscript`: Only allow horizontal whitespace after fences
  [#15975](https://github.com/rust-lang/cargo/pull/15975)
- `-Zscript`: Override arg0 for cargo scripts
  [#16027](https://github.com/rust-lang/cargo/pull/16027)
- `-Zscript`: Tweak cargo script build-dir / target-dir
  [#16086](https://github.com/rust-lang/cargo/pull/16086)
- `-Zscript`: Remove name sanitiztion outside what is strictly required
  [#16120](https://github.com/rust-lang/cargo/pull/16120)
- `-Zscript`: Store cargo script lockfiles in build-dir
  [#16087](https://github.com/rust-lang/cargo/pull/16087)
- `-Zscript`: Define cargo script's target-dir using build-dir templating
  [#16073](https://github.com/rust-lang/cargo/pull/16073)
- `-Zscript`: Prevent non-script fields in Cargo scripts
  [#16026](https://github.com/rust-lang/cargo/pull/16026)
- `-Zscript`: Default bin.name to package.name
  [#16064](https://github.com/rust-lang/cargo/pull/16064)
- `multiple-build-scripts`: Access each build script's `OUT_DIR` via `<script-name>_OUT_DIR`
  [#15891](https://github.com/rust-lang/cargo/pull/15891)
- `native-completions`: Added completion for `--features` flag
  [#15309](https://github.com/rust-lang/cargo/pull/15309)
- `native-completions`: Show local crates/features over other members
  [#15956](https://github.com/rust-lang/cargo/pull/15956)
- `native-completions`: Allow completions for third-party subcommand names
  [#15961](https://github.com/rust-lang/cargo/pull/15961)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
