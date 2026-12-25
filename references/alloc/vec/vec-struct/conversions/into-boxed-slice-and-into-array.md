# `Vec`: conversion into boxed slices and arrays with `into_boxed_slice` and `into_array`

## `into_boxed_slice`

```rust
pub fn into_boxed_slice(self) -> Box<[T], A>
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Converts the vector into [`Box<[T]>`](../../../boxed/box-struct/box-struct.md).

Before doing the conversion, this method discards excess capacity like [`shrink_to_fit`](../capacity/shrink-to-fit-and-shrink-to.md#shrink_to_fit).

### Examples

```rust
let v = vec![1, 2, 3];

let slice = v.into_boxed_slice();
```

Any excess capacity is removed:

```rust
let mut vec = Vec::with_capacity(10);
vec.extend([1, 2, 3]);

assert!(vec.capacity() >= 10);
let slice = vec.into_boxed_slice();
assert_eq!(slice.into_vec().capacity(), 3);
```

## `into_array`

```rust
pub fn into_array<const N: usize>(self) -> Result<Box<[T; N], A>, Self>
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `alloc_slice_into_array`.

Converts the Vec into a boxed array. This conversion will discard any spare capacity,
if there is any, see [`Vec::shrink_to_fit`](../capacity/shrink-to-fit-and-shrink-to.md#shrink_to_fit).
If you merely wish for a reference to an array, use [`as_array`](../../../../core/primitive-types/slice-type/views-and-pointers/as-array-and-as-mut-array.md#as_array).

### Errors

Returns the original `Vec<T>` in the `Err` variant if [`Vec::len`](../len-and-is-empty.md#len) does not equal `N`.

### Examples

```rust
#![feature(alloc_slice_into_array)]
let vec: Vec<i32> = vec![1, 2, 3];
let box_array: Box<[i32; 3]> = vec.clone().into_array().unwrap();
let not_enough_elements: Result<Box<[i32; 4]>, Vec<i32>> = vec.into_array::<4>();
assert_eq!(not_enough_elements, Err(vec![1, 2, 3]));
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1643).
