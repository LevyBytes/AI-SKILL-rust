# `rustc_driver` and `rustc_interface`: running the compiler as a library

## `rustc_driver`

The [`rustc_driver`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/) is essentially `rustc`'s `main` function.
It acts as the glue for running the various phases of the compiler in the correct order,
using the interface defined in the [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html) crate. Where possible, using [`rustc_driver`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/) rather than [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html) is recommended.

The main entry point of [`rustc_driver`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/) is [`rustc_driver::run_compiler`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/fn.run_compiler.html).
This builder accepts the same command-line args as rustc as well as an implementation of [`Callbacks`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/trait.Callbacks.html) and a couple of other optional options.
[`Callbacks`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/trait.Callbacks.html) is a `trait` that allows for custom compiler configuration,
as well as allowing custom code to run after different phases of the compilation.

## `rustc_interface`

The [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html) crate provides a low level API to external users for manually driving the compilation process,
allowing third parties to effectively use `rustc`'s internals as a library for analyzing a crate or for ad hoc emulating of the compiler for cases where [`rustc_driver`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/) is not flexible enough (i.e. `rustdoc` compiling code and serving output).

The main entry point of [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html) ([`rustc_interface::run_compiler`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/interface/fn.run_compiler.html)) takes a configuration variable for the compiler
and a `closure` taking a yet unresolved [`Compiler`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/interface/struct.Compiler.html).
[`run_compiler`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/interface/fn.run_compiler.html) creates a `Compiler` from the configuration and passes it to the `closure`.
Inside the `closure` you can use the `Compiler` to call various functions to compile a crate and get the results.
You can see a minimal example of how to use [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html) [here](https://github.com/rust-lang/rustc-dev-guide/blob/main/examples/rustc-interface-example.rs).

You can see an example of how to use the various functions using [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html) needs by looking at the `rustc_driver` implementation,
specifically [`rustc_driver_impl::run_compiler`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver_impl/fn.run_compiler.html)
(not to be confused with [`rustc_interface::run_compiler`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/interface/fn.run_compiler.html)).

> **Warning:** By its very nature, the internal compiler APIs are always going
> to be unstable. That said, we do try not to break things unnecessarily.

Source: [`intro`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/rustc-driver/intro.md).
