# `Vec`: fallible reservation with `try_reserve` and `try_reserve_exact`

## `try_reserve`

```rust
pub fn try_reserve(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.57.0.

Tries to reserve capacity for at least `additional` more elements to be inserted
in the given `Vec<T>`. The collection may reserve more space to speculatively avoid
frequent reallocations. After calling `try_reserve`, capacity will be
greater than or equal to `self.len() + additional` if it returns
`Ok(())`. Does nothing if capacity is already sufficient. This method
preserves the contents even if an error occurs.

### Errors

If the capacity overflows, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::collections::TryReserveError;

fn process_data(data: &[u32]) -> Result<Vec<u32>, TryReserveError> {
    let mut output = Vec::new();

    // Pre-reserve the memory, exiting if we can't
    output.try_reserve(data.len())?;

    // Now we know this can't OOM in the middle of our complex work
    output.extend(data.iter().map(|&val| {
        val * 2 + 5 // very complicated
    }));

    Ok(output)
}
# process_data(&[1, 2, 3]).expect("this test needs 12 bytes, so it shouldn't fail");
```

## `try_reserve_exact`

```rust
pub fn try_reserve_exact(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.57.0.

Tries to reserve the minimum capacity for at least `additional`
elements to be inserted in the given `Vec<T>`. Unlike [`try_reserve`](#try_reserve),
this will not deliberately over-allocate to speculatively avoid frequent
allocations. After calling `try_reserve_exact`, capacity will be greater
than or equal to `self.len() + additional` if it returns `Ok(())`.
Does nothing if the capacity is already sufficient.

Note that the allocator may give the collection more space than it
requests. Therefore, capacity can not be relied upon to be precisely
minimal. Prefer [`try_reserve`](#try_reserve) if future insertions are expected.

### Errors

If the capacity overflows, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::collections::TryReserveError;

fn process_data(data: &[u32]) -> Result<Vec<u32>, TryReserveError> {
    let mut output = Vec::new();

    // Pre-reserve the memory, exiting if we can't
    output.try_reserve_exact(data.len())?;

    // Now we know this can't OOM in the middle of our complex work
    output.extend(data.iter().map(|&val| {
        val * 2 + 5 // very complicated
    }));

    Ok(output)
}
# process_data(&[1, 2, 3]).expect("this test needs 12 bytes, so it shouldn't fail");
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1447).
