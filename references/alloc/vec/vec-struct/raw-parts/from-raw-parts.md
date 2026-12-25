# `Vec`: `from_raw_parts`

```rust
pub unsafe fn from_raw_parts(ptr: *mut T, length: usize, capacity: usize) -> Self
```

`impl<T> Vec<T>`. Stable since 1.0.0; const is nightly-only: `const_heap`.

Creates a `Vec<T>` directly from a pointer, a length, and a capacity.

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
[`slice::from_raw_parts`](../../../../core/slice/from-raw-parts-and-from-raw-parts-mut-functions.md) instead.

[The `Vec<T>` takes ownership of the memory behind `ptr`](from-parts.md#safety).

## Examples

```rust
use std::ptr;

let v = vec![1, 2, 3];

// Deconstruct the vector into parts.
let (p, len, cap) = v.into_raw_parts();

unsafe {
    // Overwrite memory with 4, 5, 6
    for i in 0..len {
        ptr::write(p.add(i), 4 + i);
    }

    // Put everything back together into a Vec
    let rebuilt = Vec::from_raw_parts(p, len, cap);
    assert_eq!(rebuilt, [4, 5, 6]);
}
```

Using memory that was allocated elsewhere:

```rust
use std::alloc::{alloc, Layout};

fn main() {
    let layout = Layout::array::<u32>(16).expect("16 u32s take 64 bytes, so it shouldn't overflow");

    let vec = unsafe {
        let mem = alloc(layout).cast::<u32>();
        if mem.is_null() {
            return;
        }

        mem.write(1_000_000);

        Vec::from_raw_parts(mem, 1, 16)
    };

    assert_eq!(vec, &[1_000_000]);
    assert_eq!(vec.capacity(), 16);
}
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L629).
