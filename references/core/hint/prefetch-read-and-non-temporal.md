# `prefetch_read` and `prefetch_read_non_temporal`

## `prefetch_read`

```rust
pub const fn prefetch_read<T>(ptr: *const T, locality: Locality)
```

`std::hint::prefetch_read`, also `core::hint::prefetch_read`. Nightly-only: `hint_prefetch`.

Prefetch the cache line containing `ptr` for a future read.

A strategically placed prefetch can reduce cache miss latency if the data is accessed
soon after, but may also increase bandwidth usage or evict other cache lines.

A prefetch is a *hint*, and may be ignored on certain targets or by the hardware.

Passing a dangling or invalid pointer is permitted: the memory will not
actually be dereferenced, and no faults are raised.

### Examples

```rust
#![feature(hint_prefetch)]
use std::hint::{Locality, prefetch_read};
use std::mem::size_of_val;

// Prefetch all of `slice` into the L1 cache.
fn prefetch_slice<T>(slice: &[T]) {
    // On most systems the cache line size is 64 bytes.
    for offset in (0..size_of_val(slice)).step_by(64) {
        prefetch_read(slice.as_ptr().wrapping_add(offset), Locality::L1);
    }
}
```

## `prefetch_read_non_temporal`

```rust
pub const fn prefetch_read_non_temporal<T>(ptr: *const T, locality: Locality)
```

`std::hint::prefetch_read_non_temporal`, also `core::hint::prefetch_read_non_temporal`. Nightly-only: `hint_prefetch`.

Prefetch the cache line containing `ptr` for a single future read, but attempt to avoid
polluting the cache.

A strategically placed prefetch can reduce cache miss latency if the data is accessed
soon after, but may also increase bandwidth usage or evict other cache lines.

A prefetch is a *hint*, and may be ignored on certain targets or by the hardware.

Passing a dangling or invalid pointer is permitted: the memory will not
actually be dereferenced, and no faults are raised.

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L950).
