# `Box`: `into_non_null`

```rust
#[must_use = "losing the pointer will leak memory"]
pub fn into_non_null(b: Self) -> NonNull<T>
```

`impl<T: ?Sized> Box<T>`. Stable since 1.99.0.

Consumes the `Box`, returning a wrapped `NonNull` pointer.

The pointer will be properly aligned.

After calling this function, the caller is responsible for the
memory previously managed by the `Box`. In particular, the
caller should properly destroy `T` and release the memory, taking
into account the [memory layout](../../memory-layout-and-c-compatibility.md#memory-layout) used by `Box`. The easiest way to
do this is to convert the `NonNull` pointer back into a `Box` with the
[`Box::from_non_null`](from-non-null.md) function, allowing the `Box` destructor to
perform the cleanup.

[When the pointer may be passed to `deallocate` by hand](into-raw.md).

Note: this is an associated function, which means that you have
to call it as `Box::into_non_null(b)` instead of `b.into_non_null()`.
This is so that there is no conflict with a method on the inner type.

## Examples

Converting the `NonNull` pointer back into a `Box` with [`Box::from_non_null`](from-non-null.md)
for automatic cleanup:

```rust
let x = Box::new(String::from("Hello"));
let non_null = Box::into_non_null(x);
let x = unsafe { Box::from_non_null(non_null) };
```

Manual cleanup by explicitly running the destructor and deallocating
the memory:

```rust
use std::alloc::{dealloc, Layout};

let x = Box::new(String::from("Hello"));
let non_null = Box::into_non_null(x);
unsafe {
    non_null.drop_in_place();
    dealloc(non_null.as_ptr().cast::<u8>(), Layout::new::<String>());
}
```

Note: This is equivalent to the following:

```rust
let x = Box::new(String::from("Hello"));
let non_null = Box::into_non_null(x);
unsafe {
    drop(Box::from_non_null(non_null));
}
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1562).
