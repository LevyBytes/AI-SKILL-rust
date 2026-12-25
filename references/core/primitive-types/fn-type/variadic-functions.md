# Primitive type `fn`: variadic functions

## Variadic functions

Extern function declarations with the "C" or "cdecl" ABIs can also be *variadic*, allowing them
to be called with a variable number of arguments. Normal Rust functions, even those with an
`extern "ABI"`, cannot be variadic. For more information, see [the nomicon's section on
variadic functions](../../../unsafe-rust/ffi/variadic-functions.md).

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1921).
