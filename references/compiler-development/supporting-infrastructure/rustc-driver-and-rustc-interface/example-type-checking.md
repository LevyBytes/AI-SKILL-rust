# Example: type checking through `rustc_driver`

[`rustc_driver`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver) allows you to interact with Rust code at various stages of compilation.

## Getting the type of an expression

To get the type of an expression, use the [`after_analysis`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/trait.Callbacks.html#method.after_analysis) callback to get a [`TyCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/context/struct.TyCtxt.html).

The full example is in [example-type-checking-example.rs](../../../../assets/compiler-development/example-type-checking-example.rs), 106 lines.

Source: [`interacting-with-the-ast`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/rustc-driver/interacting-with-the-ast.md).
