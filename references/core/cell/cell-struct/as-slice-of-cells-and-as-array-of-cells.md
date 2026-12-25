# `Cell`: `as_slice_of_cells` and `as_array_of_cells`

## `as_slice_of_cells`

```rust
pub const fn as_slice_of_cells(&self) -> &[Cell<T>]
```

`impl<T> Cell<[T]>`. Stable since 1.37.0; const since 1.88.0.

Returns a `&[Cell<T>]` from a `&Cell<[T]>`

### Examples

```rust
use std::cell::Cell;

let slice: &mut [i32] = &mut [1, 2, 3];
let cell_slice: &Cell<[i32]> = Cell::from_mut(slice);
let slice_cell: &[Cell<i32>] = cell_slice.as_slice_of_cells();

assert_eq!(slice_cell.len(), 3);
```

## `as_array_of_cells`

```rust
pub const fn as_array_of_cells(&self) -> &[Cell<T>; N]
```

`impl<T, const N: usize> Cell<[T; N]>`. Stable since 1.91.0; const since 1.91.0.

Returns a `&[Cell<T>; N]` from a `&Cell<[T; N]>`

### Examples

```rust
use std::cell::Cell;

let mut array: [i32; 3] = [1, 2, 3];
let cell_array: &Cell<[i32; 3]> = Cell::from_mut(&mut array);
let array_cell: &[Cell<i32>; 3] = cell_array.as_array_of_cells();
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L735).
