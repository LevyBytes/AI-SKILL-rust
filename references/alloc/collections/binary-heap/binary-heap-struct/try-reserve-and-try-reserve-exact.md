# `BinaryHeap`: fallible reservation with `try_reserve` and `try_reserve_exact`

## `try_reserve_exact`

```rust
pub fn try_reserve_exact(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.63.0.

Tries to reserve the minimum capacity for at least `additional` elements
more than the current length. Unlike [`try_reserve`](#try_reserve), this will not
deliberately over-allocate to speculatively avoid frequent allocations.
After calling `try_reserve_exact`, capacity will be greater than or
equal to `self.len() + additional` if it returns `Ok(())`.
Does nothing if the capacity is already sufficient.

[The allocator may give more space than requested; when to prefer `try_reserve`](../../../vec/vec-struct/capacity/try-reserve-and-try-reserve-exact.md#try_reserve_exact); [`try_reserve`](#try_reserve).

### Errors

If the capacity overflows, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::collections::BinaryHeap;
use std::collections::TryReserveError;

fn find_max_slow(data: &[u32]) -> Result<Option<u32>, TryReserveError> {
    let mut heap = BinaryHeap::new();

    // Pre-reserve the memory, exiting if we can't
    heap.try_reserve_exact(data.len())?;

    // Now we know this can't OOM in the middle of our complex work
    heap.extend(data.iter());

    Ok(heap.pop())
}
# find_max_slow(&[1, 2, 3]).expect("reserving capacity for 12 bytes should never fail");
```

## `try_reserve`

```rust
pub fn try_reserve(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.63.0.

Tries to reserve capacity for at least `additional` elements more than the
current length. The allocator may reserve more space to speculatively
avoid frequent allocations. After calling `try_reserve`, capacity will be
greater than or equal to `self.len() + additional` if it returns
`Ok(())`. Does nothing if capacity is already sufficient. This method
preserves the contents even if an error occurs.

### Errors

If the capacity overflows, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::collections::BinaryHeap;
use std::collections::TryReserveError;

fn find_max_slow(data: &[u32]) -> Result<Option<u32>, TryReserveError> {
    let mut heap = BinaryHeap::new();

    // Pre-reserve the memory, exiting if we can't
    heap.try_reserve(data.len())?;

    // Now we know this can't OOM in the middle of our complex work
    heap.extend(data.iter());

    Ok(heap.pop())
}
# find_max_slow(&[1, 2, 3]).expect("reserving capacity for 12 bytes should never fail");
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1263).
