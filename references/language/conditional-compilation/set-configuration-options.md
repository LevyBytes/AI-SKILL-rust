# Set configuration options: compiler-set and `--cfg` options

r[cfg.options.set]

r[cfg.options.intro]
Which configuration options are set is determined statically during the compilation of the crate.

r[cfg.options.target]
Some options are _compiler-set_ based on data about the compilation.

r[cfg.options.other]
Other options are _arbitrarily-set_ based on input passed to the compiler outside of the code.

r[cfg.options.crate]
It is not possible to set a configuration option from within the source code of the crate being compiled.

> [!NOTE]
> For `rustc`, arbitrary-set configuration options are set using the [`--cfg`](../../compiler/command-line-arguments/cfg-and-check-cfg.md#--cfg-configure-the-compilation-environment) flag. Configuration values for a specified target can be displayed with `rustc --print cfg --target $TARGET`.

> [!NOTE]
> Configuration options with the key `feature` are a convention used by [Cargo](../../cargo/cargo-reference/features/defining-features.md) for specifying compile-time options and optional dependencies.

Source: [`conditional-compilation`](https://doc.rust-lang.org/1.100.1/reference/conditional-compilation.html#set-configuration-options).
