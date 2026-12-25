# Cargo 1.95 (2026-04-16): changes and fixes

[85eff7c8...rust-1.95.0](https://github.com/rust-lang/cargo/compare/85eff7c8...rust-1.95.0)

## Changed

- ❗️ Forbid `cargo init` in the home directory to avoid problems with manifest discovery.
  This previously led to confusing states for new users experimenting with Cargo.
  [#16566](https://github.com/rust-lang/cargo/pull/16566)
- The HTML timing report is now rendered using SVG instead of canvas.
  The canvas renderer option is removed entirely.
  This improves responsiveness and performance on large dependency graphs,
  as well as enabling text selection in charts.
  [#16602](https://github.com/rust-lang/cargo/pull/16602)
  [#16607](https://github.com/rust-lang/cargo/pull/16607)
- Improve error messages to follow rustc diagnostic style.
  [#16498](https://github.com/rust-lang/cargo/pull/16498)
  [#16625](https://github.com/rust-lang/cargo/pull/16625)
  [#16643](https://github.com/rust-lang/cargo/pull/16643)
- Improve bad manifest error
  [#16630](https://github.com/rust-lang/cargo/pull/16630)
- Suggest a `workspace.members` entry even from outside the workspace root
  [#16616](https://github.com/rust-lang/cargo/pull/16616)
- `term.progress.term-integration` detects if iTerm supports ANSI OSC 9;4 sequences.
  [#16506](https://github.com/rust-lang/cargo/pull/16506)
- cargo-install: Make the error messaging aware of `build.build-dir`
  [#16623](https://github.com/rust-lang/cargo/pull/16623)
- cargo-remove: Suggest `--dev`, `--build`, or `--target` flags when removing
  a dependency that exists in a different table.
  [#16533](https://github.com/rust-lang/cargo/pull/16533)

## Fixed

- Fixed `cargo test --frozen` attempting to download dependencies
  that are not actually required for the specified tests.
  [#16221](https://github.com/rust-lang/cargo/pull/16221)
- Fix `net.known_hosts` parsing for negations.
  [#16596](https://github.com/rust-lang/cargo/pull/16596)
- Only compute `y_ticks` when the `units` is not empty for timings SVG renderer.
  [#16575](https://github.com/rust-lang/cargo/pull/16575)
- Respect Clippy CLI arguments `CLIPPY_ARGS` in suggested fix message.
  [#16652](https://github.com/rust-lang/cargo/pull/16652)
- Fix `cargo package` producing corrupt `.crate` files when
  overwriting a larger existing one.
  [#16713](https://github.com/rust-lang/cargo/pull/16713)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-195-2026-04-16).
