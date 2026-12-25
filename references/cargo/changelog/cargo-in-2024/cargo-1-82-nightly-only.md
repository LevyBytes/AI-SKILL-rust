# Cargo 1.82 (2024-10-17): Nightly only

- 🔥 `lockfile-path`: Added `--lockfile-path` flag that allows specifying a path
  to the lockfile other than the default path `<workspace_root>/Cargo.lock`.
  ([docs](../../cargo-reference/unstable-features/stabilized-and-removed/features-and-resolution.md#lockfile-path))
  [#14326](https://github.com/rust-lang/cargo/pull/14326)
  [#14417](https://github.com/rust-lang/cargo/pull/14417)
  [#14423](https://github.com/rust-lang/cargo/pull/14423)
  [#14424](https://github.com/rust-lang/cargo/pull/14424)
- 🔥 `path-bases`: Introduced a table of path "bases" in Cargo configuration files
  that can be used to prefix the paths of path dependencies and patch entries.
  ([RFC 3529](https://github.com/rust-lang/rfcs/blob/master/text/3529-cargo-path-bases.md))
  ([docs](../../cargo-reference/unstable-features/dependencies-and-features/path-bases.md))
  [#14360](https://github.com/rust-lang/cargo/pull/14360)
- 🔥 `-Zpackage-workspace`: Enhanced the experience of `cargo package --workspace`
  when there are dependencies between crates in the workspace.
  Crates in a workspace are no longer required to publish to actual registries.
  This is a step toward supporting `cargo publish --workspace`.
  [#13947](https://github.com/rust-lang/cargo/pull/13947)
  [#14408](https://github.com/rust-lang/cargo/pull/14408)
  [#14340](https://github.com/rust-lang/cargo/pull/14340)
- cargo-update: Limit pre-release match semantics to use only on `OptVersionReq::Req`
  [#14412](https://github.com/rust-lang/cargo/pull/14412)
- `edition2024`: Revert "fix: Ensure dep/feature activates the dependency on 2024".
  [#14295](https://github.com/rust-lang/cargo/pull/14295)
- `update-breaking`: Improved error message when `update --breaking` has an invalid spec
  [#14279](https://github.com/rust-lang/cargo/pull/14279)
- `update-breaking`: Don’t downgrade on prerelease `VersionReq` when updating with `--breaking`
  [#14250](https://github.com/rust-lang/cargo/pull/14250)
- `-Zbuild-std`: remove hack on creating virtual std workspace
  [#14358](https://github.com/rust-lang/cargo/pull/14358)
  [#14370](https://github.com/rust-lang/cargo/pull/14370)
- `-Zmsrv-policy`: Adjust MSRV resolve config field name / values.
  The previous placeholder `resolver.something-like-precedence`
  is now renamed to `resolver.incompatible-rust-versions`.
  [#14296](https://github.com/rust-lang/cargo/pull/14296)
- `-Zmsrv-policy`: : Report when incompatible-rust-version packages are selected
  [#14401](https://github.com/rust-lang/cargo/pull/14401)
- `-Ztarget-applies-to-host`: Fixed passing of links-overrides with
  target-applies-to-host and an implicit target
  [#14205](https://github.com/rust-lang/cargo/pull/14205)
- `-Ztarget-applies-to-host`: `-Cmetadata` includes whether extra rustflags is same as host
  [#14432](https://github.com/rust-lang/cargo/pull/14432)
- `-Ztrim-paths`: rustdoc supports trim-paths for diagnostics
  [#14389](https://github.com/rust-lang/cargo/pull/14389)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
