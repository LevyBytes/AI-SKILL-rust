# `Vec`: taking a vector apart with `into_raw_parts` and `into_parts`

## `into_raw_parts`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_raw_parts(self) -> (*mut T, usize, usize)
```

`impl<T> Vec<T>`. Stable since 1.93.0; const is nightly-only: `const_heap`.

Decomposes a `Vec<T>` into its raw components: `(pointer, length, capacity)`.

Returns the raw pointer to the underlying data, the length of
the vector (in elements), and the allocated capacity of the
data (in elements). These are the same arguments in the same
order as the arguments to [`from_raw_parts`](from-raw-parts.md).

After calling this function, the caller is responsible for the
memory previously managed by the `Vec`. Most often, one does
this by converting the raw pointer, length, and capacity back
into a `Vec` with the [`from_raw_parts`](from-raw-parts.md) function; more generally,
if `T` is non-zero-sized and the capacity is nonzero, one may use
any method that calls [`dealloc`](../../../../core/alloc/global-alloc-trait/dealloc.md) with a layout of
`Layout::array::<T>(capacity)`; if `T` is zero-sized or the
capacity is zero, nothing needs to be done.

### Examples

```rust
let v: Vec<i32> = vec![-1, 0, 1];

let (ptr, len, cap) = v.into_raw_parts();

let rebuilt = unsafe {
    // We can now make changes to the components, such as
    // transmuting the raw pointer to a compatible type.
    let ptr = ptr as *mut u32;

    Vec::from_raw_parts(ptr, len, cap)
};
assert_eq!(rebuilt, [4294967295, 0, 1]);
```

## `into_parts`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_parts(self) -> (NonNull<T>, usize, usize)
```

`impl<T> Vec<T>`. Stable since 1.99.0; const is nightly-only: `const_heap`.

Decomposes a `Vec<T>` into its raw components: `(NonNull pointer, length, capacity)`.

Returns the `NonNull` pointer to the underlying data, the length of
the vector (in elements), and the allocated capacity of the
data (in elements). These are the same arguments in the same
order as the arguments to [`from_parts`](from-parts.md).

After calling this function, the caller is responsible for the
memory previously managed by the `Vec`. The only way to do
this is to convert the `NonNull` pointer, length, and capacity back
into a `Vec` with the [`from_parts`](from-parts.md) function, allowing
the destructor to perform the cleanup.

### Examples

```rust
let v: Vec<i32> = vec![-1, 0, 1];

let (ptr, len, cap) = v.into_parts();

let rebuilt = unsafe {
    // We can now make changes to the components, such as
    // transmuting the raw pointer to a compatible type.
    let ptr = ptr.cast::<u32>();

    Vec::from_parts(ptr, len, cap)
};
assert_eq!(rebuilt, [4294967295, 0, 1]);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L801).
