# `RefCell`: shared access with `borrow` and `try_borrow`, and `BorrowError`

## `borrow`

```rust
pub fn borrow(&self) -> Ref<'_, T>
```

`impl<T: ?Sized> RefCell<T>`. Stable since 1.0.0; const is nightly-only: `const_ref_cell`.

Immutably borrows the wrapped value.

The borrow lasts until the returned `Ref` exits scope. Multiple
immutable borrows can be taken out at the same time.

### Panics

Panics if the value is currently mutably borrowed. For a non-panicking variant, use
[`try_borrow`](#try_borrow).

### Examples

```rust
use std::cell::RefCell;

let c = RefCell::new(5);

let borrowed_five = c.borrow();
let borrowed_five2 = c.borrow();
```

An example of panic:

```rust,should_panic
use std::cell::RefCell;

let c = RefCell::new(5);

let m = c.borrow_mut();
let b = c.borrow(); // this causes a panic
```

## `try_borrow`

```rust
pub fn try_borrow(&self) -> Result<Ref<'_, T>, BorrowError>
```

`impl<T: ?Sized> RefCell<T>`. Stable since 1.13.0; const is nightly-only: `const_ref_cell`.

Immutably borrows the wrapped value, returning an error if the value is currently mutably
borrowed.

The borrow lasts until the returned `Ref` exits scope. Multiple immutable borrows can be
taken out at the same time.

This is the non-panicking variant of [`borrow`](#borrow).

### Examples

```rust
use std::cell::RefCell;

let c = RefCell::new(5);

{
    let m = c.borrow_mut();
    assert!(c.try_borrow().is_err());
}

{
    let m = c.borrow();
    assert!(c.try_borrow().is_ok());
}
```

## `BorrowError` struct

```rust
#[non_exhaustive]
pub struct BorrowError {}
```

`std::cell::BorrowError`, also `core::cell::BorrowError`. Stable since 1.13.0.

An error returned by [`RefCell::try_borrow`](#try_borrow).

### Trait implementations

```rust
impl Error for BorrowError
impl Debug for BorrowError
impl Display for BorrowError
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1124).
