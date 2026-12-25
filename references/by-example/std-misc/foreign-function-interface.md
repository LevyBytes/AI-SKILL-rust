# Foreign Function Interface with `libm`

Rust provides a Foreign Function Interface (FFI) to C libraries. Foreign
functions must be declared inside an `extern` block annotated with a `#[link]`
attribute containing the name of the foreign library.

The full example is in [foreign-function-interface-example.rs](../../../assets/by-example/foreign-function-interface-example.rs), 58 lines. It is marked `ignore` upstream.

Source: [`ffi`](https://doc.rust-lang.org/1.100.1/rust-by-example/std_misc/ffi.html).
