# Inputs to the build script: environment variables and the working directory

When the build script is run, there are a number of inputs to the build script,
all passed in the form of [environment variables](../environment-variables/how-to-read-build-script-variables.md).

In addition to environment variables, the build script’s current directory is
the root directory of the build script’s package.

> [!WARNING]
> When checking [configuration options](../../../language/conditional-compilation/configuration-predicates.md) like `target_os` or `target_arch`
> in a build script, do not use the `cfg!` macro or `#[cfg]` attribute, these
> check the **host** machine (where the build script runs), not the **target**
> platform you're compiling for. This distinction matters when cross-compiling.
>
> Instead, read the corresponding [`CARGO_CFG_*`](../environment-variables/how-to-read-build-script-variables.md) environment variables,
> which correctly reflect the target's configuration. For a typed API, consider
> using the [`build-rs`](https://crates.io/crates/build-rs) crate. See the [build script examples](examples/conditional-compilation.md) for more details.

Source: [`build-scripts`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-scripts.html#inputs-to-the-build-script).
