# Cargo 1.87 (2025-05-15): docs and internal changes

## Documentation

- Note that target-edition is deprecated
  [#15292](https://github.com/rust-lang/cargo/pull/15292)
- Mention wrong URLs as a cause of git authentication errors
  [#15304](https://github.com/rust-lang/cargo/pull/15304)
- Shift focus to resolver v3
  [#15213](https://github.com/rust-lang/cargo/pull/15213)
- Lockfile is always included since 1.84
  [#15257](https://github.com/rust-lang/cargo/pull/15257)
- Remove `Cargo.toml` from `package.include` in example
  [#15253](https://github.com/rust-lang/cargo/pull/15253)
- Make it clearer that `rust_version` is enforced during compile
  [#15303](https://github.com/rust-lang/cargo/pull/15303)
- Fix `[env]` `relative` description in reference
  [#15332](https://github.com/rust-lang/cargo/pull/15332)
- Add `unsafe` to `extern` while using build scripts in Cargo Book
  [#15294](https://github.com/rust-lang/cargo/pull/15294)
- Mention `x.y.*` as a kind of version requirement to avoid.
  [#15310](https://github.com/rust-lang/cargo/pull/15310)
- contrib: Expand the description of team meetings
  [#15349](https://github.com/rust-lang/cargo/pull/15349)

## Internal

- Show extra build description from bootstrap via the `CFG_VER_DESCRIPTION` env var.
  [#15269](https://github.com/rust-lang/cargo/pull/15269)
- Control byte display precision with `std::fmt` options.
  [#15246](https://github.com/rust-lang/cargo/pull/15246)
- Replace humantime crate with jiff.
  [#15290](https://github.com/rust-lang/cargo/pull/15290)
- Dont check cargo-util semver until 1.86 is released
  [#15222](https://github.com/rust-lang/cargo/pull/15222)
- Redox OS is part of the unix family
  [#15307](https://github.com/rust-lang/cargo/pull/15307)
- cargo-tree: Abstract the concept of a NodeId
  [#15237](https://github.com/rust-lang/cargo/pull/15237)
- cargo-tree: Abstract the concept of an edge
  [#15233](https://github.com/rust-lang/cargo/pull/15233)
- ci: Auto-update cargo-semver-checks
  [#15212](https://github.com/rust-lang/cargo/pull/15212)
- ci: Visually group output in Github
  [#15218](https://github.com/rust-lang/cargo/pull/15218)
- manifest: Centralize Cargo target descriptions
  [#15291](https://github.com/rust-lang/cargo/pull/15291)
- Update dependencies.
  [#15250](https://github.com/rust-lang/cargo/pull/15250)
  [#15249](https://github.com/rust-lang/cargo/pull/15249)
  [#15245](https://github.com/rust-lang/cargo/pull/15245)
  [#15224](https://github.com/rust-lang/cargo/pull/15224)
  [#15282](https://github.com/rust-lang/cargo/pull/15282)
  [#15211](https://github.com/rust-lang/cargo/pull/15211)
  [#15217](https://github.com/rust-lang/cargo/pull/15217)
  [#15268](https://github.com/rust-lang/cargo/pull/15268)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
