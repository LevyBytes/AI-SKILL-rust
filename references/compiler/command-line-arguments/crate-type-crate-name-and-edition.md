# `--crate-type`, `--crate-name` and `--edition`: describing the crate being built

## `--crate-type`: a list of types of crates for the compiler to emit

This instructs `rustc` on which crate type to build. This flag accepts a
comma-separated list of values, and may be specified multiple times. The valid
crate types are:

- `lib` - Generates a library kind preferred by the compiler, currently
  defaults to `rlib`.
- `rlib` - A Rust static library.
- `staticlib` - A native static library.
- `dylib` - A Rust dynamic library.
- `cdylib` - A native dynamic library.
- `bin` - A runnable executable program.
- `proc-macro` - Generates a format suitable for a procedural macro library
  that may be loaded by the compiler.

The crate type may be specified with the [`crate_type` attribute](../../language/crate-types-and-linkage.md).
The `--crate-type` command-line value will override the `crate_type`
attribute.

More details may be found in the [linkage chapter](../../language/crate-types-and-linkage.md) of the reference.

## `--crate-name`: specify the name of the crate being built

This informs `rustc` of the name of your crate.

## `--edition`: specify the edition to use

This flag takes a value of `2015`, `2018`,`2021`, or `2024`. The default is `2015`. More
information about editions may be found in the [edition guide](../../editions/about-the-edition-guide.md).

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments.html#--crate-type-a-list-of-types-of-crates-for-the-compiler-to-emit).
