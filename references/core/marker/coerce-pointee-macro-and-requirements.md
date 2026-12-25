# `CoercePointee` derive macro: purpose, requirements and an example

## `core::marker::CoercePointee` macro

```rust
#[derive(CoercePointee)]
```

`core::marker::CoercePointee`. Nightly-only: `derive_coerce_pointee`.

Derive macro that makes a smart pointer usable with trait objects.

## What this macro does

This macro is intended to be used with user-defined pointer types, and makes it possible to
perform coercions on the pointee of the user-defined pointer. There are two aspects to this:

## Requirements for using the macro

This macro can only be used if:

* The type is a `#[repr(transparent)]` struct.
* The type of its non-zero-sized field must either be a standard library pointer type
  (reference, raw pointer, `NonNull`, `Box`, `Rc`, `Arc`, etc.) or another user-defined type
  also using the `#[derive(CoercePointee)]` macro.
* Zero-sized fields must not mention any generic parameters unless the zero-sized field has
  type [`PhantomData`](phantom-data-struct/phantom-data-struct-and-layout.md).

### Multiple type parameters

If the type has multiple type parameters, then you must explicitly specify which one should be
used for dynamic dispatch. For example:

```rust
# #![feature(derive_coerce_pointee)]
# use std::marker::{CoercePointee, PhantomData};
#[derive(CoercePointee)]
#[repr(transparent)]
struct MySmartPointer<#[pointee] T: ?Sized, U> {
    ptr: Box<T>,
    _phantom: PhantomData<U>,
}
```

Specifying `#[pointee]` when the struct has only one type parameter is allowed, but not required.

## Examples

A custom implementation of the `Rc` type:

The full example is in [coerce-pointee-macro-and-requirements-example.rs](../../../assets/core/coerce-pointee-macro-and-requirements-example.rs), 53 lines.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L1332).
