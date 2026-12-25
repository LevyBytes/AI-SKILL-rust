# Unremap files of `trim-paths` for GDB and LLDB

When the `object` scope is active and debuginfo is enabled,
Cargo writes an unremap file beside each final artifact.
The file is aimed at helping debuggers substitute sanitized paths back to local ones,
e.g., via GDB's `set substitute-path` or LLDB's `target.source-map`.

The Rust toolchain provides `rust-gdb` and `rust-lldb` wrappers,
which can load unremap files automatically.
This integration is currently unstable and available only in nightly toolchains.
To enable it,
set `RUST_GDB_TRIM_PATHS=unstable` or `RUST_LLDB_TRIM_PATHS=unstable` respectively.

The unremap file name ends with `.trim-paths.json`.
For example,
your `my-app` executable would come with an unremap file named
`my-app.trim-paths.json` beside it.

The unremap file is in JSON format:

* `v` carries the format version.
* `rust_version` and `workspace_root` are file-level metadata,
  namely the toolchain version and the workspace root.
* `remaps` is an array of records.
  Each record maps a sanitized path prefix in the artifact
  (`from`) back to the local path it replaced (`to`),
  ordered by the `from` prefix.
  Note that this follows the debugger substitution direction,
  which is the inverse of `--remap-path-prefix`.

An example of the unremap file:

```json
{
  "v": 1,
  "rust_version": "1.96.0-nightly",
  "workspace_root": "/home/me/app",
  "remaps": [
    { "from": ".", "to": "/home/me/app" },
    { "from": "/cargo/build-dir", "to": "/home/me/app/target" },
    { "from": "/cargo/registry/6f17d22d3f0a95d1", "to": "/home/me/.cargo/registry/src/index.crates.io-6f17d22d3f0a95d1" },
    { "from": "/rustc/abc123", "to": "/home/me/.rustup/toolchains/nightly/lib/rustlib/src/rust" }
  ]
}
```

Since it is meant to be a debugging aid,
it includes absolute paths of your system,
so there is no artifact privacy guarantee.
You might want to exclude `*.trim-paths.json` files when distributing artifacts.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#unremap-files).
