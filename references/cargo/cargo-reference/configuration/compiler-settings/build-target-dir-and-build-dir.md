# `build.target-dir` and `build.build-dir`: where output is written

## `build.target-dir`

* Type: string (path)
* Default: `"target"`
* Environment: `CARGO_BUILD_TARGET_DIR` or `CARGO_TARGET_DIR`

The path to where all compiler output is placed. The default if not specified
is a directory named `target` located at the root of the workspace.

Can be overridden with the `--target-dir` CLI option.

For more information see the [build cache documentation](../../build-cache.md).

## `build.build-dir`

* Type: string (path)
* Default: Defaults to the value of `build.target-dir`
* Environment: `CARGO_BUILD_BUILD_DIR`

The directory where intermediate build artifacts will be stored.
Intermediate artifacts are produced by Rustc/Cargo during the build process.

This option supports path templating.

Available template variables:

* `{workspace-root}` resolves to root of the current workspace.
* `{cargo-cache-home}` resolves to `CARGO_HOME`
* `{workspace-path-hash}` resolves to a hash of the manifest path

For more information see the [build cache documentation](../../build-cache.md).

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#buildtarget-dir).
