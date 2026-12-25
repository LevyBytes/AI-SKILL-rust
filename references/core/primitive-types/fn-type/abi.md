# Primitive type `fn`: the ABI in a function pointer type

## ABI

On top of that, function pointers can vary based on what ABI they use. This
is achieved by adding the `extern` keyword before the type, followed by the
ABI in question. The default ABI is "Rust", i.e., `fn()` is the exact same
type as `extern "Rust" fn()`. A pointer to a function with C ABI would have
type `extern "C" fn()`.

`extern "ABI" { ... }` blocks declare functions with ABI "ABI". The default
here is "C", i.e., functions declared in an `extern {...}` block have "C"
ABI.

For more information and a list of supported ABIs, see [the nomicon's
section on foreign calling conventions](../../../unsafe-rust/ffi/foreign-calling-conventions.md#foreign-calling-conventions).

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1921).
