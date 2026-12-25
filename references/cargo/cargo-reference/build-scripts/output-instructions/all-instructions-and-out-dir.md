# Outputs of the build script: every `cargo::` instruction and `OUT_DIR`

Build scripts may save any output files or intermediate artifacts in the
directory specified in the [`OUT_DIR` environment variable](../../environment-variables/how-to-read-build-script-variables.md). Scripts
should not modify any files outside of that directory.

> [!IMPORTANT]
> Cargo does not clean or reset `OUT_DIR` between builds. The contents
> of this directory may persist across rebuilds, even if the build script is
> re-run. This behavior is intentional to support incremental builds, such as
> native code compilation.
>
>Build scripts should not rely on `OUT_DIR` being empty, as its contents may
>persist across rebuilds. If a script requires a clean directory, it is currently
>responsible for managing or cleaning up any files or subdirectories it creates.
>Future improvements in this area are being discussed (see
>[#16427](https://github.com/rust-lang/cargo/issues/16427) and
>[#9661](https://github.com/rust-lang/cargo/issues/9661)).

Build scripts communicate with Cargo by printing to stdout. Cargo will
interpret each line that starts with `cargo::` as an instruction that will
influence compilation of the package. All other lines are ignored.

> The order of `cargo::` instructions printed by the build script *may*
> affect the order of arguments that `cargo` passes to `rustc`. In turn, the
> order of arguments passed to `rustc` may affect the order of arguments passed
> to the linker. Therefore, you will want to pay attention to the order of the
> build script's instructions. For example, if object `foo` needs to link against
> library `bar`, you may want to make sure that library `bar`'s
> [`cargo::rustc-link-lib`](rustc-link-lib-link-search-and-flags.md) instruction appears *after*
> instructions to link object `foo`.

The output of the script is hidden from the terminal during normal
compilation. If you would like to see the output directly in your terminal,
invoke Cargo as "very verbose" with the `-vv` flag. This only happens when the
build script is run. If Cargo determines nothing has changed, it will not
re-run the script, see [change detection](../change-detection.md) below for more.

All the lines printed to stdout by a build script are written to a file like
`target/debug/build/<pkg>/output` (the precise location may depend on your
configuration). The stderr output is also saved in that same directory.

The following is a summary of the instructions that Cargo recognizes, with each
one detailed below.

* [`cargo::rerun-if-changed=PATH`](../change-detection.md) --- Tells Cargo when to
  re-run the script.
* [`cargo::rerun-if-env-changed=VAR`](../change-detection.md) --- Tells Cargo when
  to re-run the script.
* [`cargo::rustc-link-arg=FLAG`](rustc-link-arg.md) --- Passes custom flags to a
  linker for benchmarks, binaries, `cdylib` crates, examples, and tests.
* [`cargo::rustc-link-arg-cdylib=FLAG`](rustc-link-arg.md) --- Passes custom
  flags to a linker for cdylib crates.
* [`cargo::rustc-link-arg-bin=BIN=FLAG`](rustc-link-arg.md) --- Passes custom
  flags to a linker for the binary `BIN`.
* [`cargo::rustc-link-arg-bins=FLAG`](rustc-link-arg.md) --- Passes custom
  flags to a linker for binaries.
* [`cargo::rustc-link-arg-tests=FLAG`](rustc-link-arg.md) --- Passes custom
  flags to a linker for tests.
* [`cargo::rustc-link-arg-examples=FLAG`](rustc-link-arg.md) --- Passes custom
  flags to a linker for examples.
* [`cargo::rustc-link-arg-benches=FLAG`](rustc-link-arg.md) --- Passes custom
  flags to a linker for benchmarks.
* [`cargo::rustc-link-lib=LIB`](rustc-link-lib-link-search-and-flags.md) --- Adds a library to
  link.
* [`cargo::rustc-link-search=[KIND=]PATH`](rustc-link-lib-link-search-and-flags.md) --- Adds to the
  library search path.
* [`cargo::rustc-flags=FLAGS`](rustc-link-lib-link-search-and-flags.md) --- Passes certain flags to the
  compiler.
* [`cargo::rustc-cfg=KEY[="VALUE"]`](rustc-cfg-and-rustc-check-cfg.md) --- Enables compile-time `cfg`
  settings.
* [`cargo::rustc-check-cfg=CHECK_CFG`](rustc-cfg-and-rustc-check-cfg.md) -- Register custom `cfg`s as
  expected for compile-time checking of configs.
* [`cargo::rustc-env=VAR=VALUE`](rustc-env.md) --- Sets an environment variable.

- [`cargo::error=MESSAGE`](error-and-warning-messages.md) --- Displays an error on the terminal.

* [`cargo::warning=MESSAGE`](error-and-warning-messages.md) --- Displays a warning on the
  terminal.
* [`cargo::metadata=KEY=VALUE`](../links-key-and-metadata.md) --- Metadata, used by `links`
  scripts.

> **MSRV:** 1.77 is required for `cargo::KEY=VALUE` syntax.
> To support older versions, use the `cargo:KEY=VALUE` syntax.

Source: [`build-scripts`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-scripts.html#outputs-of-the-build-script).
