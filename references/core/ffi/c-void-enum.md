# `std::ffi::c_void` enum

```rust
#[repr(u8)]
pub enum c_void {
    // some variants omitted
}
```

`std::ffi::c_void`, also `core::ffi::c_void`. Stable since 1.30.0.

Equivalent to C's `void` type when used as a [pointer](../primitive-types/pointer-type/pointer-type.md).

In essence, `*const c_void` is equivalent to C's `const void*`
and `*mut c_void` is equivalent to C's `void*`. That said, this is
*not* the same as C's `void` return type, which is Rust's `()` type.

To model pointers to opaque types in FFI, until `extern type` is
stabilized, it is recommended to use a newtype wrapper around an empty
byte array. See the [Nomicon](../../unsafe-rust/ffi/representing-opaque-structs.md#representing-opaque-structs) for details.

One could use `std::os::raw::c_void` if they want to support old Rust
compilers down to 1.1.0. After Rust 1.30.0, it was re-exported by
this definition. For more information, please read [RFC 2521](https://rust-lang.github.io/rfcs/2521-c_void-reunification.html).

## Trait implementations

```rust
impl Debug for c_void
```

Source: [`ffi`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/mod.rs#L51).
