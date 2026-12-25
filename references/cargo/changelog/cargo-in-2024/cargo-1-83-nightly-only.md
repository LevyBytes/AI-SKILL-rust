# Cargo 1.83 (2024-11-28): Nightly only

- ❗️ cargo-rustc: give trailing flags higher precedence on nightly.
  The nightly gate will be removed after a few releases.
  Please give feedback if it breaks any workflow.
  A temporary environment variable `__CARGO_RUSTC_ORIG_ARGS_PRIO=1` is provided
  to opt-out of the behavior.
  [#14587](https://github.com/rust-lang/cargo/pull/14587)
- 🔥 cargo-install: a new `--dry-run` flag without actually installing binaries.
  [#14280](https://github.com/rust-lang/cargo/pull/14280)
- 🔥 `native-completions`: moves the handwritten shell completion scripts to
  Rust native, making it easier for us to add, extend, and test new completions.
  ([docs](../../cargo-reference/unstable-features/native-completions.md))
  [#14493](https://github.com/rust-lang/cargo/pull/14493)
  [#14531](https://github.com/rust-lang/cargo/pull/14531)
  [#14532](https://github.com/rust-lang/cargo/pull/14532)
  [#14533](https://github.com/rust-lang/cargo/pull/14533)
  [#14534](https://github.com/rust-lang/cargo/pull/14534)
  [#14535](https://github.com/rust-lang/cargo/pull/14535)
  [#14536](https://github.com/rust-lang/cargo/pull/14536)
  [#14546](https://github.com/rust-lang/cargo/pull/14546)
  [#14547](https://github.com/rust-lang/cargo/pull/14547)
  [#14548](https://github.com/rust-lang/cargo/pull/14548)
  [#14552](https://github.com/rust-lang/cargo/pull/14552)
  [#14557](https://github.com/rust-lang/cargo/pull/14557)
  [#14558](https://github.com/rust-lang/cargo/pull/14558)
  [#14563](https://github.com/rust-lang/cargo/pull/14563)
  [#14564](https://github.com/rust-lang/cargo/pull/14564)
  [#14573](https://github.com/rust-lang/cargo/pull/14573)
  [#14590](https://github.com/rust-lang/cargo/pull/14590)
  [#14592](https://github.com/rust-lang/cargo/pull/14592)
  [#14653](https://github.com/rust-lang/cargo/pull/14653)
  [#14656](https://github.com/rust-lang/cargo/pull/14656)
- 🔥 `-Zchecksum-freshness`: replace the use of file mtimes in cargo’s rebuild
  detection with a file checksum algorithm. This is most useful on systems with
  a poor mtime implementation, or in CI/CD.
  ([docs](../../cargo-reference/unstable-features/checksum-freshness-and-dependency-tracking.md#checksum-freshness))
  [#14137](https://github.com/rust-lang/cargo/pull/14137)
- cargo-update: Add `matches_prerelease` semantic
  [#14305](https://github.com/rust-lang/cargo/pull/14305)
- `build-plan`: document it as being deprecated.
  [#14657](https://github.com/rust-lang/cargo/pull/14657)
- `edition2024`: Remove implicit feature removal from 2024 edition.
  [#14630](https://github.com/rust-lang/cargo/pull/14630)
- `lockfile-path`: implies `--locked` on `cargo install`.
  [#14556](https://github.com/rust-lang/cargo/pull/14556)
- `open-namespaces`: Allow open namespaces in `PackageIdSpec`s
  [#14467](https://github.com/rust-lang/cargo/pull/14467)
- `path-bases`: `cargo [add|remove|update]` support
  [#14427](https://github.com/rust-lang/cargo/pull/14427)
- `-Zmsrv-policy`: determine the workspace's MSRV by the most number of MSRVs within it.
  [#14569](https://github.com/rust-lang/cargo/pull/14569)
- `-Zpackage-workspace`: allows to publish multiple crates in a workspace,
  even if they have inter-dependencies.
  ([docs](../../cargo-reference/unstable-features/stabilized-and-removed/registries-and-publishing.md#package-workspace))
  [#14433](https://github.com/rust-lang/cargo/pull/14433)
  [#14496](https://github.com/rust-lang/cargo/pull/14496)
- `-Zpublic-dependency`: Include public/private dependency status in `cargo metadata`
  [#14504](https://github.com/rust-lang/cargo/pull/14504)
- `-Zpublic-dependency`: Don't require MSRV bump
  [#14507](https://github.com/rust-lang/cargo/pull/14507)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
