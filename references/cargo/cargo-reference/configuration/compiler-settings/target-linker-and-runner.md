# `[target]` table: `linker`, `runner` and the unused `ar`, per tuple or `cfg`

The `[target]` table is used for specifying settings for specific platform
targets. It consists of a sub-table which is either a [platform tuple](../../../appendix-glossary/target-and-test-targets.md#target)
or a [`cfg()` expression](../../../../language/conditional-compilation/configuration-predicates.md). The given values will be used if the target platform
matches either the `<tuple>` value or the `<cfg>` expression.

```toml
[target.thumbv7m-none-eabi]
linker = "arm-none-eabi-gcc"
runner = "my-emulator"
rustflags = ["…", "…"]

[target.'cfg(all(target_arch = "arm", target_os = "none"))']
runner = "my-arm-wrapper"
rustflags = ["…", "…"]
```

`cfg` values come from those built-in to the compiler (run `rustc --print=cfg`
to view) and extra `--cfg` flags passed to `rustc` (such as those defined in
`RUSTFLAGS`). Do not try to match on `debug_assertions`, `test`, Cargo features
like `feature="foo"`, or values set by [build scripts](../../build-scripts/overview-and-life-cycle.md).

If using a target spec JSON file, the [`<tuple>`](../../../appendix-glossary/target-and-test-targets.md#target) value is the filename stem.
For example `--target foo/bar.json` would match `[target.bar]`.

## `target.<tuple>.ar`

This option is deprecated and unused.

## `target.<tuple>.linker`

* Type: string (program path)
* Default: none
* Environment: `CARGO_TARGET_<tuple>_LINKER`

Specifies the linker which is passed to `rustc` (via [`-C linker`](../../../../compiler/command-line-arguments/codegen-options/linker-linker-flavor-and-linker-features.md#linker)) when the
[`<tuple>`](../../../appendix-glossary/target-and-test-targets.md#target) is being compiled for. By default, the linker is not overridden.

## `target.<cfg>.linker`

This is similar to the [target linker](#targettuplelinker), but using
a [`cfg()` expression](../../../../language/conditional-compilation/configuration-predicates.md). If both a [`<tuple>`](../../../appendix-glossary/target-and-test-targets.md#target) and `<cfg>` linker match,
the `<tuple>` will take precedence. It is an error if more than one
`<cfg>` linker matches the current target.

## `target.<tuple>.runner`

* Type: string or array of strings ([program path with args](../paths-and-executables-in-values.md#executable-paths-with-arguments))
* Default: none
* Environment: `CARGO_TARGET_<tuple>_RUNNER`

If a runner is provided, executables for the target [`<tuple>`](../../../appendix-glossary/target-and-test-targets.md#target) will be
executed by invoking the specified runner with the actual executable passed as
an argument. This applies to [`cargo run`](../../../cargo-commands/build-commands/cargo-run/cargo-run-description.md), [`cargo test`](../../../cargo-commands/build-commands/cargo-test/cargo-test-description.md) and [`cargo bench`](../../../cargo-commands/build-commands/cargo-bench/cargo-bench-description.md)
commands. By default, compiled executables are executed directly.

## `target.<cfg>.runner`

This is similar to the [target runner](#targettuplerunner), but using
a [`cfg()` expression](../../../../language/conditional-compilation/configuration-predicates.md). If both a [`<tuple>`](../../../appendix-glossary/target-and-test-targets.md#target) and `<cfg>` runner match,
the `<tuple>` will take precedence. It is an error if more than one
`<cfg>` runner matches the current target.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#target).
