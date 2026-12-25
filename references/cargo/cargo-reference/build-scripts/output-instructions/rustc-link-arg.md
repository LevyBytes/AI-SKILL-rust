# `cargo::rustc-link-arg` and its `-cdylib`, `-bin`, `-bins`, `-tests`, `-examples` and `-benches` forms

## `cargo::rustc-link-arg=FLAG`

The `rustc-link-arg` instruction tells Cargo to pass the [`-C link-arg=FLAG`
option](../../../../compiler/command-line-arguments/codegen-options/link-args-self-contained-and-default-libraries.md#link-arg) to the compiler, but only when building supported targets
(benchmarks, binaries, `cdylib` crates, examples, and tests). Its usage is
highly platform specific. It is useful to set the shared library version or
linker script.

## `cargo::rustc-link-arg-cdylib=FLAG`

The `rustc-link-arg-cdylib` instruction tells Cargo to pass the [`-C link-arg=FLAG` option](../../../../compiler/command-line-arguments/codegen-options/link-args-self-contained-and-default-libraries.md#link-arg) to the compiler, but only when building a
`cdylib` library target. Its usage is highly platform specific. It is useful
to set the shared library version or the runtime-path.

For historical reasons, the `cargo::rustc-cdylib-link-arg` form is an alias
for `cargo::rustc-link-arg-cdylib`, and has the same meaning.

## `cargo::rustc-link-arg-bin=BIN=FLAG`

The `rustc-link-arg-bin` instruction tells Cargo to pass the [`-C link-arg=FLAG` option](../../../../compiler/command-line-arguments/codegen-options/link-args-self-contained-and-default-libraries.md#link-arg) to the compiler, but only when building
the binary target with name `BIN`. Its usage is highly platform specific. It is useful
to set a linker script or other linker options.

## `cargo::rustc-link-arg-bins=FLAG`

The `rustc-link-arg-bins` instruction tells Cargo to pass the [`-C link-arg=FLAG` option](../../../../compiler/command-line-arguments/codegen-options/link-args-self-contained-and-default-libraries.md#link-arg) to the compiler, but only when building a
binary target. Its usage is highly platform specific. It is useful
to set a linker script or other linker options.

## `cargo::rustc-link-arg-tests=FLAG`

The `rustc-link-arg-tests` instruction tells Cargo to pass the [`-C link-arg=FLAG` option](../../../../compiler/command-line-arguments/codegen-options/link-args-self-contained-and-default-libraries.md#link-arg) to the compiler, but only when building a
tests target.

## `cargo::rustc-link-arg-examples=FLAG`

The `rustc-link-arg-examples` instruction tells Cargo to pass the [`-C link-arg=FLAG` option](../../../../compiler/command-line-arguments/codegen-options/link-args-self-contained-and-default-libraries.md#link-arg) to the compiler, but only when building an examples
target.

## `cargo::rustc-link-arg-benches=FLAG`

The `rustc-link-arg-benches` instruction tells Cargo to pass the [`-C link-arg=FLAG` option](../../../../compiler/command-line-arguments/codegen-options/link-args-self-contained-and-default-libraries.md#link-arg) to the compiler, but only when building a benchmark
target.

Source: [`build-scripts`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-scripts.html#rustc-link-arg).
