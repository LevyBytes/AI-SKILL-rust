# `RefCell`: exclusive access with `borrow_mut` and `try_borrow_mut`, and `BorrowMutError`

## `borrow_mut`

```rust
pub fn borrow_mut(&self) -> RefMut<'_, T>
```

`impl<T: ?Sized> RefCell<T>`. Stable since 1.0.0; const is nightly-only: `const_ref_cell`.

Mutably borrows the wrapped value.

The borrow lasts until the returned `RefMut` or all `RefMut`s derived
from it exit scope. The value cannot be borrowed while this borrow is
active.

### Panics

Panics if the value is currently borrowed. For a non-panicking variant, use
[`try_borrow_mut`](#try_borrow_mut).

### Examples

```rust
use std::cell::RefCell;

let c = RefCell::new("hello".to_owned());

*c.borrow_mut() = "bonjour".to_owned();

assert_eq!(&*c.borrow(), "bonjour");
```

An example of panic:

```rust,should_panic
use std::cell::RefCell;

let c = RefCell::new(5);
let m = c.borrow();

let b = c.borrow_mut(); // this causes a panic
```

## `try_borrow_mut`

```rust
pub fn try_borrow_mut(&self) -> Result<RefMut<'_, T>, BorrowMutError>
```

`impl<T: ?Sized> RefCell<T>`. Stable since 1.13.0; const is nightly-only: `const_ref_cell`.

Mutably borrows the wrapped value, returning an error if the value is currently borrowed.

The borrow lasts until the returned `RefMut` or all `RefMut`s derived
from it exit scope. The value cannot be borrowed while this borrow is
active.

This is the non-panicking variant of [`borrow_mut`](#borrow_mut).

### Examples

```rust
use std::cell::RefCell;

let c = RefCell::new(5);

{
    let m = c.borrow();
    assert!(c.try_borrow_mut().is_err());
}

assert!(c.try_borrow_mut().is_ok());
```

## `BorrowMutError` struct

```rust
#[non_exhaustive]
pub struct BorrowMutError {}
```

`std::cell::BorrowMutError`, also `core::cell::BorrowMutError`. Stable since 1.13.0.

An error returned by [`RefCell::try_borrow_mut`](#try_borrow_mut).

### Trait implementations

```rust
impl Error for BorrowMutError
impl Debug for BorrowMutError
impl Display for BorrowMutError
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1224).
