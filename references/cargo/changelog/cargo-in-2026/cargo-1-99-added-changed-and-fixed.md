# Cargo 1.99 (2026-10-01): new features, changes and fixes

[f40cc7a1...rust-1.99.0](https://github.com/rust-lang/cargo/compare/f40cc7a1...rust-1.99.0)

## Added

- 🎉 Add a new built-in profile `debug`.
  This is a preparation for transitioning the `dev` profile away from debugging
  to give a saner default for faster development iterations.
  Currently there is no difference between `dev` and `debug` profiles.
  [docs](../../cargo-reference/profiles/default-settings-of-built-in-profiles.md)
  [#17214](https://github.com/rust-lang/cargo/pull/17214)

## Changed

- ❗️ Incremental compilation is now disabled by default when running in CI.
  CI is detected via the `CI` environment variable.
  [#17220](https://github.com/rust-lang/cargo/pull/17220)
- ❗️ Workspace members on edition 2024 or later can now override an inherited
  workspace dependency's `default-features` field.
  For example, `serde = { workspace = true, default-features = false }`
  now turns off default features even when the workspace definition enables them.
  On earlier editions, `default-features = false` is ignored with a warning.
  ([RFC 3945](https://github.com/rust-lang/rfcs/pull/3945))
  [#17126](https://github.com/rust-lang/cargo/pull/17126)
- Cargo now warns on hyphenated lint names in the `[lints]` table,
  e.g. `unexpected-cfgs` is deprecated in favor of `unexpected_cfgs`.
  Hyphenated names will not work in a future edition.
  [#17051](https://github.com/rust-lang/cargo/pull/17051)
- Use `LIBRARY_PATH` as the dynamic library search path env var on Haiku.
  [#17248](https://github.com/rust-lang/cargo/pull/17248)
- Various performance improvements,
  including using `FxHasher` for hash maps and sets,
  and avoiding redundant allocations for manifest and registry index parsing.
  [#17167](https://github.com/rust-lang/cargo/pull/17167)
  [#17169](https://github.com/rust-lang/cargo/pull/17169)
  [#17176](https://github.com/rust-lang/cargo/pull/17176)
  [#17177](https://github.com/rust-lang/cargo/pull/17177)
  [#17178](https://github.com/rust-lang/cargo/pull/17178)
  [#17180](https://github.com/rust-lang/cargo/pull/17180)
  [#17301](https://github.com/rust-lang/cargo/pull/17301)
- Git fetch transports are now initialized only when used.
  This speeds up Cargo startup.
  [#17226](https://github.com/rust-lang/cargo/pull/17226)
- When fetching with `net.git-fetch-with-cli` fails,
  Cargo now suggests disabling it to fall back to built-in git support.
  [#17252](https://github.com/rust-lang/cargo/pull/17252)
- Make Git dependency checkout names independent of the user's `core.abbrev` git config.
  [#17289](https://github.com/rust-lang/cargo/pull/17289)
- When `net.git-fetch-with-cli` is set,
  git's fetch output is now hidden unless progress is being shown.
  [#17243](https://github.com/rust-lang/cargo/pull/17243)
- Add a suggestion when adding `[lints]` to a virtual workspace to use `[workspace.lints]` instead
  [#17300](https://github.com/rust-lang/cargo/pull/17300)
- Cargo now uses the more accurate 'highest' rather than 'latest'
  when reporting dependency changes.
  [#17317](https://github.com/rust-lang/cargo/pull/17317)
- Clarify the error message when a path dependency has a wrong or missing package
  [#16927](https://github.com/rust-lang/cargo/pull/16927)
- Reduce rustc command-line length pressure by no longer passing lint rustflags
  when `--cap-lints=allow` is set.
  [#17174](https://github.com/rust-lang/cargo/pull/17174)

## Fixed

- Add `-p` and `--package` flags for `cargo add` zsh completion
  [#17247](https://github.com/rust-lang/cargo/pull/17247)
- Avoid use of git's `core.fsmonitor` when `net.git-fetch-with-cli` is set.
  [#17306](https://github.com/rust-lang/cargo/pull/17306)
- Cargo timing only reports units the job queue actually ran.
  [#17238](https://github.com/rust-lang/cargo/pull/17238)
- Prevent panic when `package.build` is empty
  [#17268](https://github.com/rust-lang/cargo/pull/17268)
- Prevent incorrect duplicate package warning
  when `CARGO_HOME` contains relative `..` path segments.
  [#17204](https://github.com/rust-lang/cargo/pull/17204)
- cargo-clean: Fixed `cargo clean --doc` not cleaning `target/<triple>/doc/`
  directory when a target platform is explicitly requested.
  [#17322](https://github.com/rust-lang/cargo/pull/17322)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-199-2026-10-01).
