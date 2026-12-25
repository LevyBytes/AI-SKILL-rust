# `std::mem::type_info::Abi` enum

```rust
#[non_exhaustive]
pub enum Abi {
    Named(&'static str),
    ExternRust,
    ExternC,
}
```

`std::mem::type_info::Abi`, also `core::mem::type_info::Abi`. Nightly-only: `type_info`.

Abi of [FnPtr](fn-ptr-struct.md)

## Variants

- **`Named`**: Named abi, e.g. extern "custom", "stdcall" etc.
- **`ExternRust`**: Default
- **`ExternC`**: C-calling convention

## Trait implementations

```rust
impl Debug for Abi
impl Default for Abi
impl Copy for Abi
impl Clone for Abi
impl StructuralPartialEq for Abi
impl PartialEq for Abi
impl Eq for Abi
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L244).
