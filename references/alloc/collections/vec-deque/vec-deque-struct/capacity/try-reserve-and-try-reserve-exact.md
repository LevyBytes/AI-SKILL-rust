# `VecDeque`: fallible reservation with `try_reserve` and `try_reserve_exact`

## `try_reserve_exact`

```rust
pub fn try_reserve_exact(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.57.0.

Tries to reserve the minimum capacity for at least `additional` more elements to
be inserted in the given deque. After calling `try_reserve_exact`,
capacity will be greater than or equal to `self.len() + additional` if
it returns `Ok(())`. Does nothing if the capacity is already sufficient.

[The allocator may give more space than requested; when to prefer `try_reserve`](../../../../vec/vec-struct/capacity/try-reserve-and-try-reserve-exact.md#try_reserve_exact); [`try_reserve`](#try_reserve).

### Errors

If the capacity overflows `usize`, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::collections::TryReserveError;
use std::collections::VecDeque;

fn process_data(data: &[u32]) -> Result<VecDeque<u32>, TryReserveError> {
    let mut output = VecDeque::new();

    // Pre-reserve the memory, exiting if we can't
    output.try_reserve_exact(data.len())?;

    // Now we know this can't OOM(Out-Of-Memory) in the middle of our complex work
    output.extend(data.iter().map(|&val| {
        val * 2 + 5 // very complicated
    }));

    Ok(output)
}
# process_data(&[1, 2, 3]).expect("reserving capacity for 12 bytes should never fail");
```

## `try_reserve`

```rust
pub fn try_reserve(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.57.0.

Tries to reserve capacity for at least `additional` more elements to be inserted
in the given deque. The collection may reserve more space to speculatively avoid
frequent reallocations. After calling `try_reserve`, capacity will be
greater than or equal to `self.len() + additional` if it returns
`Ok(())`. Does nothing if capacity is already sufficient. This method
preserves the contents even if an error occurs.

### Errors

If the capacity overflows `usize`, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::collections::TryReserveError;
use std::collections::VecDeque;

fn process_data(data: &[u32]) -> Result<VecDeque<u32>, TryReserveError> {
    let mut output = VecDeque::new();

    // Pre-reserve the memory, exiting if we can't
    output.try_reserve(data.len())?;

    // Now we know this can't OOM in the middle of our complex work
    output.extend(data.iter().map(|&val| {
        val * 2 + 5 // very complicated
    }));

    Ok(output)
}
# process_data(&[1, 2, 3]).expect("reserving capacity for 12 bytes should never fail");
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1194).
