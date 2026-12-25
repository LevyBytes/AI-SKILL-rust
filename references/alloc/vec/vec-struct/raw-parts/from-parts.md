# `Vec`: `from_parts`

```rust
pub unsafe fn from_parts(ptr: NonNull<T>, length: usize, capacity: usize) -> Self
```

`impl<T> Vec<T>`. Stable since 1.99.0; const is nightly-only: `const_heap`.

Creates a `Vec<T>` directly from a `NonNull` pointer, a length, and a capacity.

## Safety

The parts must satisfy the invariants described in the [memory layout](../../vec-module.md#memory-layout) section,
with allocator [`Global`](../../../allocation/global-allocator-wrapper.md).

Violating them may cause problems like corrupting the allocator's
internal data structures. For example it is normally **not** safe
to build a `Vec<u8>` from a pointer to a C `char` array with length
`size_t`, doing so is only safe if the array was initially allocated by
a `Vec` or `String`.
It's also not safe to build one from a `Vec<u16>` and its length, because
the allocator cares about the alignment, and these two types have different
alignments. The buffer was allocated with alignment 2 (for `u16`), but after
turning it into a `Vec<u8>` it'll be deallocated with alignment 1. To avoid
these issues, it is often preferable to do casting/transmuting using
[`NonNull::slice_from_raw_parts`](../../../../core/ptr/non-null-struct/creating-a-slice-pointer.md) instead.

The ownership of `ptr` is effectively transferred to the
`Vec<T>` which may then deallocate, reallocate or change the
contents of memory pointed to by the pointer at will. Ensure
that nothing else uses the pointer after calling this
function.

## Examples

```rust
let v = vec![1, 2, 3];

// Deconstruct the vector into parts.
let (p, len, cap) = v.into_parts();

unsafe {
    // Overwrite memory with 4, 5, 6
    for i in 0..len {
        p.add(i).write(4 + i);
    }

    // Put everything back together into a Vec
    let rebuilt = Vec::from_parts(p, len, cap);
    assert_eq!(rebuilt, [4, 5, 6]);
}
```

Using memory that was allocated elsewhere:

```rust
use std::alloc::{alloc, Layout};
use std::ptr::NonNull;

fn main() {
    let layout = Layout::array::<u32>(16).expect("16 u32s take 64 bytes, so it shouldn't overflow");

    let vec = unsafe {
        let Some(mem) = NonNull::new(alloc(layout).cast::<u32>()) else {
            return;
        };

        mem.write(1_000_000);

        Vec::from_parts(mem, 1, 16)
    };

    assert_eq!(vec, &[1_000_000]);
    assert_eq!(vec.capacity(), 16);
}
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L709).
