# `CovariantUnsafeCell`: `new` and `into_inner`

## `new`

```rust
pub const fn new(value: T) -> CovariantUnsafeCell<T>
```

`impl<T> CovariantUnsafeCell<T>`. Nightly-only: `covariant_unsafe_cell`; const is nightly-only: `covariant_unsafe_cell`.

Constructs a new instance of `CovariantUnsafeCell` which will wrap the specified value.

All access to the inner value through `&CovariantUnsafeCell<T>` requires `unsafe` code.

### Examples

```rust
#![feature(covariant_unsafe_cell)]
use std::cell::CovariantUnsafeCell;

let uc = CovariantUnsafeCell::new(5);
```

## `into_inner`

```rust
pub const fn into_inner(self) -> T
```

`impl<T> CovariantUnsafeCell<T>`. Nightly-only: `covariant_unsafe_cell`; const is nightly-only: `covariant_unsafe_cell`.

Unwraps the value, consuming the cell.

### Examples

```rust
#![feature(covariant_unsafe_cell)]
use std::cell::CovariantUnsafeCell;

let uc = CovariantUnsafeCell::new(5);

let five = uc.into_inner();
```

Source: [`covariant_unsafe_cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/covariant_unsafe_cell.rs#L41).
