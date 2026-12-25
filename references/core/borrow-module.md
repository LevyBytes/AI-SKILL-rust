# `std::borrow` module and the `BorrowMut` trait

## `borrow` module

Module `std::borrow`, also `core::borrow`. Stable since 1.0.0.

Utilities for working with borrowed data.

## `BorrowMut` trait

```rust
pub trait BorrowMut<Borrowed: ?Sized>: Borrow<Borrowed>
```

`std::borrow::BorrowMut`, also `core::borrow::BorrowMut`. Stable since 1.0.0; const is nightly-only: `const_convert`.

A trait for mutably borrowing data.

As a companion to [`Borrow<T>`](borrow-trait/borrow-trait-and-method.md#borrow) this trait allows a type to borrow as
an underlying type by providing a mutable reference. See [`Borrow<T>`](borrow-trait/borrow-trait-and-method.md#borrow)
for more information on borrowing as another type.

### `borrow_mut`

```rust
fn borrow_mut(&mut self) -> &mut Borrowed
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

Mutably borrows from an owned value.

#### Examples

```rust
use std::borrow::BorrowMut;

fn check<T: BorrowMut<[i32]>>(mut v: T) {
    assert_eq!(&mut [1, 2, 3], v.borrow_mut());
}

let v = vec![1, 2, 3];

check(v);
```

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/borrow.rs).
