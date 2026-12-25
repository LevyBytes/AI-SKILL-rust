# `Box`: allocating a value with `new` and `try_new`

## `new`

```rust
#[must_use]
pub fn new(x: T) -> Self
```

`impl<T> Box<T>`. Stable since 1.0.0.

Allocates memory on the heap and then places `x` into it.

This doesn't actually allocate if `T` is zero-sized.
See the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section for more details.

### Examples

```rust
let five = Box::new(5);
```

## `try_new`

```rust
pub fn try_new(x: T) -> Result<Self, AllocError>
```

`impl<T> Box<T>`. Nightly-only: `allocator_ext`.

Allocates memory on the heap then places `x` into it,
returning an error if the allocation fails

This doesn't actually allocate if `T` is zero-sized.
See the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) section for more details.

### Examples

```rust
#![feature(allocator_ext)]

let five = Box::try_new(5)?;
# Ok::<(), std::alloc::AllocError>(())
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L300).
