# Profile `trim-paths` option: values and limitations

## Profile `trim-paths` option

* Tracking Issue: [rust-lang/cargo#12137](https://github.com/rust-lang/cargo/issues/12137)
* Tracking Rustc Issue: [rust-lang/rust#111540](https://github.com/rust-lang/rust/issues/111540)

This adds a new profile setting to control how paths are sanitized in the resulting binary.
This can be enabled like so:

```toml
cargo-features = ["trim-paths"]

[package]
# ...

[profile.release]
trim-paths = "object"
```

To set this in a profile in Cargo configuration,
you need to use either `-Z trim-paths` or `[unstable]` table to enable it.
For example,

```toml
# .cargo/config.toml
[unstable]
trim-paths = true

[profile.release]
trim-paths = "object"
```

## Documentation updates: trim-paths

*as a new ["Profiles settings" entry](../../profiles/opt-level-lto-and-codegen-units.md#profile-settings)*

The `trim-paths` option controls the scope of path sanitization in build outputs
Paths are sanitized according to these [remapping rules](trim-paths-remapping-and-build-scripts.md#remapping-rules).

The valid options are:

- `"none"` --- disables path sanitization.
- `"object"` --- sanitizes paths embedded in compiled executables and libraries.
  Useful for improving artifact reproducibility
  with less impact on local development.
- `"all"` --- sanitizes paths in all supported locations.
  Useful for hermetic or remote builds that need artifacts and diagnostics
  to be independent of the build environment.

> [!WARNING]
> The `"all"` option remaps compiler diagnostics,
> including [compiler JSON messages](../../external-tools/json-messages-from-a-build.md#json-messages).
> Some remapped paths may not resolve to files on the local filesystem,
> which can affect editors and other tools that consume the diagnostic output.

For details about each scope,
see rustc's [`--remap-path-scope`](../../../../compiler/remap-source-paths/remap-path-scope.md) documentation.

By default, `trim-paths` is `"none"` and path sanitization is disabled for all profiles.
You can enable it by specifying this option in `Cargo.toml`:

```toml
[profile.dev]
trim-paths = "all"

[profile.release]
trim-paths = "object"
```

## Limitations

`trim-paths` supports remapping source path prefixes as a best effort.
Linkers may add paths that rustc cannot remap.
See [the limitations section](../../../../compiler/remap-source-paths/caveats-and-limitations.md) on rustc's documentation for more.

For example, on macOS,
linkers generate OSO entries containing absolute paths to object files
when debuginfo is enabled.
The following profile settings keep these paths out of the executable
while preserving debuginfo in a separate dSYM bundle:

```toml
[profile.release]
debug = true
trim-paths = "object"
split-debuginfo = "packed"
strip = "debuginfo"
```

The dSYM bundle can be used for debugging,
but it still contains absolute paths.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#profile-trim-paths-option).
