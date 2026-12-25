# Cargo 1.85 (2025-02-20): Nightly only

- `path-bases`: Support bases in `[patch]`es in virtual manifests
  [#14931](https://github.com/rust-lang/cargo/pull/14931)
- `unit-graph`: Use the configured shell to print output.
  [#14926](https://github.com/rust-lang/cargo/pull/14926)
- `-Zbuild-std`: Check if the build target supports `std`
  by probing the `metadata.std` field in the target spec JSON.
  [#14183](https://github.com/rust-lang/cargo/pull/14183)
  [#14938](https://github.com/rust-lang/cargo/pull/14938)
  [#14899](https://github.com/rust-lang/cargo/pull/14899)
- `-Zbuild-std`: always link to std when testing proc-macros.
  [#14850](https://github.com/rust-lang/cargo/pull/14850)
  [#14861](https://github.com/rust-lang/cargo/pull/14861)
- `-Zbuild-std`: clean up build-std tests
  [#14943](https://github.com/rust-lang/cargo/pull/14943)
  [#14933](https://github.com/rust-lang/cargo/pull/14933)
  [#14896](https://github.com/rust-lang/cargo/pull/14896)
- `-Zbuild-std`: Hash relative paths to std workspace instead of absolute paths.
  [#14951](https://github.com/rust-lang/cargo/pull/14951)
- `-Zpackage-workspace`: Allow dry-run of a non-bumped workspace.
  [#14847](https://github.com/rust-lang/cargo/pull/14847)
- `-Zscript`: Allow adding/removing dependencies from cargo scripts
  [#14857](https://github.com/rust-lang/cargo/pull/14857)
- `-Zscript`: Migrate cargo script manifests across editions
  [#14864](https://github.com/rust-lang/cargo/pull/14864)
- `-Zscript`: Don't override the release profile.
  [#14925](https://github.com/rust-lang/cargo/pull/14925)
- `-Ztrim-paths`: Use `Path::push` to construct the `remap-path-prefix` flag.
  [#14908](https://github.com/rust-lang/cargo/pull/14908)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
