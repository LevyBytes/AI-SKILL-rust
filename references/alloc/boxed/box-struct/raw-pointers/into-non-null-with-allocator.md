# `Box`: `into_non_null_with_allocator`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_non_null_with_allocator(b: Self) -> (NonNull<T>, A)
```

`impl<T: ?Sized, A: Allocator> Box<T, A>`. Stable since 1.100.0.

Consumes the `Box`, returning a wrapped `NonNull` pointer and the allocator.

The pointer will be properly aligned.

After calling this function, the caller is responsible for the
memory previously managed by the `Box`. In particular, the
caller should properly destroy `T` and release the memory, taking
into account the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) used by `Box`. The easiest way to
do this is to convert the `NonNull` pointer back into a `Box` with the
[`Box::from_non_null_in`](from-non-null-in.md) function, allowing the `Box` destructor to
perform the cleanup.

[When the pointer may be passed to `deallocate` by hand](into-raw.md).

Note: this is an associated function, which means that you have
to call it as `Box::into_non_null_with_allocator(b)` instead of
`b.into_non_null_with_allocator()`. This is so that there is no
conflict with a method on the inner type.

## Examples

Converting the `NonNull` pointer back into a `Box` with
[`Box::from_non_null_in`](from-non-null-in.md) for automatic cleanup:

```rust
use std::alloc::System;

let x = Box::new_in(String::from("Hello"), System);
let (non_null, alloc) = Box::into_non_null_with_allocator(x);
let x = unsafe { Box::from_non_null_in(non_null, alloc) };
```

Manual cleanup by explicitly running the destructor and deallocating
the memory:

```rust
use std::alloc::{Allocator, Layout, System};

let x = Box::new_in(String::from("Hello"), System);
let (non_null, alloc) = Box::into_non_null_with_allocator(x);
unsafe {
    non_null.drop_in_place();
    alloc.deallocate(non_null.cast::<u8>(), Layout::new::<String>());
}
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1809).
