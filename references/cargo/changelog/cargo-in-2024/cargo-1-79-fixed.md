# Cargo 1.79 (2024-06-13): fixes

## Fixed

- Ensure `--config net.git-fetch-with-cli=true` is respected.
  [#13992](https://github.com/rust-lang/cargo/pull/13992)
  [#13997](https://github.com/rust-lang/cargo/pull/13997)
- Dont panic when resolving an empty alias.
  [#13613](https://github.com/rust-lang/cargo/pull/13613)
- When using `--target`, the default debuginfo strip rule also applies.
  Note that on Windows MSVC Cargo no longer strips by default.
  [#13618](https://github.com/rust-lang/cargo/pull/13618)
- Don't crash on Cargo.toml parse errors that point to multi-byte character
  [#13780](https://github.com/rust-lang/cargo/pull/13780)
- Don't emit deprecation warning if one of `.cargo/{config,config.toml}` is
  a symlink to the other.
  [#13793](https://github.com/rust-lang/cargo/pull/13793)
- Follow HTTP redirections when checking if a repo on GitHub is up-to-date.
  [#13718](https://github.com/rust-lang/cargo/pull/13718)
- Bash completion fallback in `nounset` mode.
  [#13686](https://github.com/rust-lang/cargo/pull/13686)
- Rerun build script when rustflags changed and `--target` was passed.
  [#13560](https://github.com/rust-lang/cargo/pull/13560)
- Fix doc collision for lib/bin with a dash in the inferred name.
  [#13640](https://github.com/rust-lang/cargo/pull/13640)
- cargo-add: Maintain sorting of dependency features.
  [#13682](https://github.com/rust-lang/cargo/pull/13682)
- cargo-add: Preserve comments when updating simple deps
  [#13655](https://github.com/rust-lang/cargo/pull/13655)
- cargo-fix: dont apply same suggestion twice.
  [#13728](https://github.com/rust-lang/cargo/pull/13728)
- cargo-package: error when the package specified via `--package` cannot be found
  [#13735](https://github.com/rust-lang/cargo/pull/13735)
- credential-provider: trim newlines in tokens from stdin.
  [#13770](https://github.com/rust-lang/cargo/pull/13770)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#fixed).
