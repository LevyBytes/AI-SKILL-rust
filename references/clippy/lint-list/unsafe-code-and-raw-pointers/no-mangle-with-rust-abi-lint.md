# `clippy::no_mangle_with_rust_abi` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.69.0.

Message: convert Rust ABI functions to C ABI

## What it does

Checks for Rust ABI functions with the `#[no_mangle]` attribute.

## Why is this bad?

The Rust ABI is not stable, but in many simple cases matches
enough with the C ABI that it is possible to forget to add
`extern "C"` to a function called from C. Changes to the
Rust ABI can break this at any point.

## Example

```rust,ignore
 #[no_mangle]
 fn example(arg_one: u32, arg_two: usize) {}
```

Use instead:

```rust,ignore
 #[no_mangle]
 extern "C" fn example(arg_one: u32, arg_two: usize) {}
```

Source: [`no_mangle_with_rust_abi.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/no_mangle_with_rust_abi.rs#L10).
