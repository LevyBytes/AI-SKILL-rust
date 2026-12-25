# Example: getting diagnostics through `rustc_interface`

## Example: Getting diagnostic through `rustc_interface`

The [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html) allows you to intercept diagnostics that would
otherwise be printed to stderr.

### Getting diagnostics

To get diagnostics from the compiler,
configure [`rustc_interface::Config`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/interface/struct.Config.html) to output diagnostic to a buffer,
and run [`TyCtxtEnsureOk::typeck`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/query/struct.TyCtxtEnsureOk.html#method.typeck) for each item.

The full example is in [example-getting-diagnostics-example.rs](../../../../assets/compiler-development/example-getting-diagnostics-example.rs), 100 lines.

Source: [`getting-diagnostics`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/rustc-driver/getting-diagnostics.md).
