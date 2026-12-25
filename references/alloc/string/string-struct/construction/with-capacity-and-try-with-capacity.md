# `String`: preallocating with `with_capacity` and `try_with_capacity`

## `with_capacity`

```rust
#[must_use]
pub fn with_capacity(capacity: usize) -> String
```

`impl String`. Stable since 1.0.0.

Creates a new empty `String` with at least the specified capacity.

`String`s have an internal buffer to hold their data. The capacity is
the length of that buffer, and can be queried with the [`capacity`](../capacity/capacity.md)
method. This method creates an empty `String`, but one with an initial
buffer that can hold at least `capacity` bytes. This is useful when you
may be appending a bunch of data to the `String`, reducing the number of
reallocations it needs to do.

If the given capacity is `0`, no allocation will occur, and this method
is identical to the [`new`](new-and-default.md#new) method.

### Panics

Panics if the capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut s = String::with_capacity(10);

// The String contains no chars, even though it has capacity for more
assert_eq!(s.len(), 0);

// These are all done without reallocating...
let cap = s.capacity();
for _ in 0..10 {
    s.push('a');
}

assert_eq!(s.capacity(), cap);

// ...but this may make the string reallocate
s.push('a');
```

## `try_with_capacity`

```rust
pub fn try_with_capacity(capacity: usize) -> Result<String, TryReserveError>
```

`impl String`. Nightly-only: `try_with_capacity`.

Creates a new empty `String` with at least the specified capacity.

### Errors

Returns [`Err`](../../../../core/result/result-enum/result-enum.md) if the capacity exceeds `isize::MAX` bytes,
or if the memory allocator reports failure.

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L493).
