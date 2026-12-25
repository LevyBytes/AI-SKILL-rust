# `std::ops::FnPtr` trait and the `Code` type

## `FnPtr` trait

```rust
pub trait FnPtr: Copy
```

`std::ops::FnPtr`, also `core::ops::FnPtr`. Nightly-only: `fn_static`.

A common trait implemented by all function pointers.

### `addr`

```rust
fn addr(self) -> usize
```

Provided. Nightly-only: `fn_static`.

Returns the address of the function pointer.

### `as_ptr`

```rust
fn as_ptr(self) -> NonNull<Code>
```

Required. Nightly-only: `fn_static`.

Returns the function pointer as a [`NonNull<Code>`](../../ptr/non-null-struct/non-null-struct.md).

### `from_ptr`

```rust
unsafe fn from_ptr(ptr: NonNull<Code>) -> Self
```

Required. Nightly-only: `fn_static`.

Constructs a function pointer from a `NonNull` pointer.

#### Safety

The function pointer must have been obtained
from an [`FnPtr::as_ptr`](#as_ptr) call from a function
pointer type that is ABI compatible.

## `Code` foreign type

`std::ops::Code`, also `core::ops::Code`. Nightly-only: `fn_static`.

A type representing a pointer to a function pointer.

Source: [`function.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/function.rs#L328).
