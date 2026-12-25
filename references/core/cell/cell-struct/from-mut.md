# `Cell`: `from_mut`

```rust
pub const fn from_mut(t: &mut T) -> &Cell<T>
```

`impl<T: ?Sized> Cell<T>`. Stable since 1.37.0; const since 1.88.0.

Returns a `&Cell<T>` from a `&mut T`

## Examples

```rust
use std::cell::Cell;

let slice: &mut [i32] = &mut [1, 2, 3];
let cell_slice: &Cell<[i32]> = Cell::from_mut(slice);
let slice_cell: &[Cell<i32>] = cell_slice.as_slice_of_cells();

assert_eq!(slice_cell.len(), 3);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L652).
