# `std::ptr::copy_nonoverlapping` function

```rust
pub const unsafe fn copy_nonoverlapping<T>(src: *const T, dst: *mut T, count: usize)
```

`std::ptr::copy_nonoverlapping`, also `core::ptr::copy_nonoverlapping`. Stable since 1.0.0; const since 1.83.0.

Copies `count * size_of::<T>()` bytes from `src` to `dst`. The source
and destination must *not* overlap.

For regions of memory which might overlap, use [`copy`](copy-function.md) instead.

`copy_nonoverlapping` is semantically equivalent to C's [`memcpy`](https://en.cppreference.com/w/c/string/byte/memcpy), but
with the source and destination arguments swapped,
and `count` counting the number of `T`s instead of bytes.

The copy is "untyped" in the sense that data may be uninitialized or otherwise violate the
requirements of `T`. The initialization state is preserved exactly.

## Safety

Behavior is undefined if any of the following conditions are violated:

* `src` must be [valid](ptr-module-validity-and-alignment.md#safety) for reads of `count * size_of::<T>()` bytes or that number must be 0.

* `dst` must be [valid](ptr-module-validity-and-alignment.md#safety) for writes of `count * size_of::<T>()` bytes or that number must be 0.

* Both `src` and `dst` must be properly aligned.

* The region of memory beginning at `src` with a size of `count * size_of::<T>()` bytes must *not* overlap with the region of memory
  beginning at `dst` with the same size.

Like [`read`](read-function.md), `copy_nonoverlapping` creates a bitwise copy of `T`, regardless of
whether `T` is [`Copy`](../marker/copy-trait/copy-trait.md). If `T` is not [`Copy`](../marker/copy-trait/copy-trait.md), using *both* the values
in the region beginning at `*src` and the region beginning at `*dst` can
[violate memory safety](read-ownership-and-examples.md#ownership-of-the-returned-value).

Note that even if the effectively copied size (`count * size_of::<T>()`) is
`0`, the pointers must be properly aligned.

## Examples

Manually implement [`Vec::append`](../../alloc/vec/vec-struct/adding-elements/append.md):

```rust
use std::ptr;

/// Moves all the elements of `src` into `dst`, leaving `src` empty.
fn append<T>(dst: &mut Vec<T>, src: &mut Vec<T>) {
    let src_len = src.len();
    let dst_len = dst.len();

    // Ensure that `dst` has enough capacity to hold all of `src`.
    dst.reserve(src_len);

    unsafe {
        // The call to add is always safe because `Vec` will never
        // allocate more than `isize::MAX` bytes.
        let dst_ptr = dst.as_mut_ptr().add(dst_len);
        let src_ptr = src.as_ptr();

        // Truncate `src` without dropping its contents. We do this first,
        // to avoid problems in case something further down panics.
        src.set_len(0);

        // The two regions cannot overlap because mutable references do
        // not alias, and two different vectors cannot own the same
        // memory.
        ptr::copy_nonoverlapping(src_ptr, dst_ptr, src_len);

        // Notify `dst` that it now holds the contents of `src`.
        dst.set_len(dst_len + src_len);
    }
}

let mut a = vec!['r'];
let mut b = vec!['u', 's', 't'];

append(&mut a, &mut b);

assert_eq!(a, &['r', 'u', 's', 't']);
assert!(b.is_empty());
```

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L553).
