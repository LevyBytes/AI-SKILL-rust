# `SliceIndex`: access with `get`, `get_mut`, `get_unchecked`, `get_unchecked_mut`, `index` and `index_mut`

## `get`

```rust
fn get(self, slice: &T) -> Option<&Self::Output>
```

Required. Nightly-only: `slice_index_methods`; const is nightly-only: `const_index`.

Returns a shared reference to the output at this location, if in
bounds.

## `get_mut`

```rust
fn get_mut(self, slice: &mut T) -> Option<&mut Self::Output>
```

Required. Nightly-only: `slice_index_methods`; const is nightly-only: `const_index`.

Returns a mutable reference to the output at this location, if in
bounds.

## `get_unchecked`

```rust
unsafe fn get_unchecked(self, slice: *const T) -> *const Self::Output
```

Required. Nightly-only: `slice_index_methods`; const is nightly-only: `const_index`.

Returns a pointer to the output at this location, without
performing any bounds checking.

### Safety

Calling this method with an out-of-bounds index or a dangling `slice` pointer
is *[undefined behavior](../../language/unsafety/behavior-considered-undefined.md)* even if the resulting pointer is not used.

## `get_unchecked_mut`

```rust
unsafe fn get_unchecked_mut(self, slice: *mut T) -> *mut Self::Output
```

Required. Nightly-only: `slice_index_methods`; const is nightly-only: `const_index`.

Returns a mutable pointer to the output at this location, without
performing any bounds checking.

### Safety

Calling this method with an out-of-bounds index or a dangling `slice` pointer
is *[undefined behavior](../../language/unsafety/behavior-considered-undefined.md)* even if the resulting pointer is not used.

## `index`

```rust
fn index(self, slice: &T) -> &Self::Output
```

Required. Nightly-only: `slice_index_methods`; const is nightly-only: `const_index`.

Returns a shared reference to the output at this location, panicking
if out of bounds.

## `index_mut`

```rust
fn index_mut(self, slice: &mut T) -> &mut Self::Output
```

Required. Nightly-only: `slice_index_methods`; const is nightly-only: `const_index`.

Returns a mutable reference to the output at this location, panicking
if out of bounds.

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L132).
