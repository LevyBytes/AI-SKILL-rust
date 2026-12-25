# Cargo 1.78 (2024-05-02): new features and changes

[7bb7b539...rust-1.78.0](https://github.com/rust-lang/cargo/compare/7bb7b539...rust-1.78.0)

## Added

- Stabilize global cache data tracking. The `-Zgc` flag is still unstable.
  This is only for Cargo to start data collection, so that when automatic gc
  is stabilized, it's less likely to see cache misses.
  [#13492](https://github.com/rust-lang/cargo/pull/13492)
  [#13467](https://github.com/rust-lang/cargo/pull/13467)
- Stabilize lockfile format v4. Lockfile v3 is still the default version.
  [#12852](https://github.com/rust-lang/cargo/pull/12852)
- Auto-detecting whether output can be rendered using non-ASCII Unicode characters.
  A configuration value `term.unicode` is added to control the behavior manually.
  [docs](../../cargo-reference/configuration/term.md#termunicode)
  [#13337](https://github.com/rust-lang/cargo/pull/13337)
- Support `target.<triple>.rustdocflags` in Cargo configuration.
  [docs](../../cargo-reference/configuration/config-files-and-precedence.md)
  [#13197](https://github.com/rust-lang/cargo/pull/13197)

## Changed

- cargo-add: Print a status when a dep feature is being created
  [#13434](https://github.com/rust-lang/cargo/pull/13434)
- cargo-add: improve the error message when adding a package from a replaced source.
  [#13281](https://github.com/rust-lang/cargo/pull/13281)
- cargo-doc: Collapse down `Generated` statuses without `--verbose`.
  [#13557](https://github.com/rust-lang/cargo/pull/13557)
- cargo-new: Print a 'Creating', rather than 'Created' status
  [#13367](https://github.com/rust-lang/cargo/pull/13367)
- cargo-new: Print a note, rather than a comment, for more information
  [#13371](https://github.com/rust-lang/cargo/pull/13371)
- cargo-new: Print a hint when adding members to workspace
  [#13411](https://github.com/rust-lang/cargo/pull/13411)
- cargo-test: Suggest `--` for libtest arguments
  [#13448](https://github.com/rust-lang/cargo/pull/13448)
- cargo-update: Tell users when some dependencies are still behind latest.
  [#13372](https://github.com/rust-lang/cargo/pull/13372)
- Deprecate non-extension `.cargo/config` files.
  [#13349](https://github.com/rust-lang/cargo/pull/13349)
- Don't print rustdoc command lines on failure by default
  [#13387](https://github.com/rust-lang/cargo/pull/13387)
- Respect `package.rust-version` when generating new lockfiles.
  [#12861](https://github.com/rust-lang/cargo/pull/12861)
- Send `User-Agent: cargo/1.2.3` header when communicating with remote registries.
  Previously it was `cargo 1.2.3`, which didn't follow the HTTP specifications.
  [#13548](https://github.com/rust-lang/cargo/pull/13548)
- Emit a warning when `package.edition` field is missing in Cargo.toml.
  [#13499](https://github.com/rust-lang/cargo/pull/13499)
  [#13504](https://github.com/rust-lang/cargo/pull/13504)
  [#13505](https://github.com/rust-lang/cargo/pull/13505)
  [#13533](https://github.com/rust-lang/cargo/pull/13533)
- Emit warnings from parsing virtual manifests.
  [#13589](https://github.com/rust-lang/cargo/pull/13589)
- Mention the workspace root location in the error message when collecting
  workspace members.
  [#13480](https://github.com/rust-lang/cargo/pull/13480)
- Clarify the profile in use in `Finished` status message.
  [#13422](https://github.com/rust-lang/cargo/pull/13422)
- Switched more notes/warnings to lowercase.
  [#13410](https://github.com/rust-lang/cargo/pull/13410)
- Report all packages incompatible with `package.rust-version.`, not just a random one.
  [#13514](https://github.com/rust-lang/cargo/pull/13514)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-178-2024-05-02).
