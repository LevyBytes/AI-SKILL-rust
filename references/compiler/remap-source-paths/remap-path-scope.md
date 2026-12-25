# `--remap-path-scope`: where remapping applies

Defines which scopes of paths should be remapped by `--remap-path-prefix`.

This flag accepts a comma-separated list of values and may be specified multiple times, in which case the scopes are aggregated together.

The valid scopes are:

- `macro` - apply remappings to the expansion of `std::file!()` macro. This is where paths in embedded panic messages come from
- `diagnostics` - apply remappings to printed compiler diagnostics
- `debuginfo` - apply remappings to debug information
- `coverage` - apply remappings to coverage information
- `object` - apply remappings to all paths in compiled executables and libraries, but not elsewhere.
   - Currently an alias for `macro,coverage,debuginfo`.
   - Does not apply to `rustc` generated metadata (see below for more details).
- `all` (default) - an alias for all of the above (and unstable scopes), also equivalent to supplying only `--remap-path-prefix` without `--remap-path-scope`.

The scopes accepted by `--remap-path-scope` are not exhaustive - new scopes may be added in future releases for eventual stabilisation.
This implies that the `all` scope can correspond to different scopes between releases.

## Metadata impact

Scopes do not apply to `rustc` generated metadata, as having the local paths is required for correctness.

As a result, any artifacts that contain `rustc` metadata, such as `.rmeta`, `.rlib`, dylib, and proc-macro will retain the local paths.

Only the `all` scope applies (on a best-effort basis) path remapping to `rustc` metadata. If your goal is reproducible builds (including metadata) use the `all` scope (or omit `--remap-path-scope` entirely).

## Example

```sh
# With `object` scope only the build outputs will be remapped, the diagnostics won't be remapped.
rustc --remap-path-prefix=$(PWD)=/remapped --remap-path-scope=object main.rs
```

Source: [`remap-source-paths`](https://doc.rust-lang.org/1.100.1/rustc/remap-source-paths.html#--remap-path-scope).
