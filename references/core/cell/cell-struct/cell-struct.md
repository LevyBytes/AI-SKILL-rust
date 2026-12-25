# `std::cell::Cell` struct

`std::cell::Cell`, also `core::cell::Cell`.

```rust
#[repr(transparent)]
pub struct Cell<T: ?Sized> { /* private fields */ }
```

Stable since 1.0.0.

A mutable memory location.

## Memory layout

`Cell<T>` has the same [memory layout and caveats as
`UnsafeCell<T>`](../unsafe-cell-struct/memory-layout.md#memory-layout). In particular, this means that
`Cell<T>` has the same in-memory representation as its inner type `T`.

## Examples

In this example, you can see that `Cell<T>` enables mutation inside an
immutable struct. In other words, it enables "interior mutability".

```rust
use std::cell::Cell;

struct SomeStruct {
    regular_field: u8,
    special_field: Cell<u8>,
}

let my_struct = SomeStruct {
    regular_field: 0,
    special_field: Cell::new(1),
};

let new_value = 100;

// ERROR: `my_struct` is immutable
// my_struct.regular_field = new_value;

// WORKS: although `my_struct` is immutable, `special_field` is a `Cell`,
// which can always be mutated
my_struct.special_field.set(new_value);
assert_eq!(my_struct.special_field.get(), new_value);
```

See the [module-level documentation](../cell-module.md) for more.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L315).
