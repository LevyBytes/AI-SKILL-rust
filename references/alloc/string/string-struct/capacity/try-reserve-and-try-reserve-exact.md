# `String`: fallible reservation with `try_reserve` and `try_reserve_exact`

## `try_reserve`

```rust
pub fn try_reserve(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl String`. Stable since 1.57.0.

Tries to reserve capacity for at least `additional` bytes more than the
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
use std::collections::TryReserveError;

fn process_data(data: &str) -> Result<String, TryReserveError> {
    let mut output = String::new();

    // Pre-reserve the memory, exiting if we can't
    output.try_reserve(data.len())?;

    // Now we know this can't OOM in the middle of our complex work
    output.push_str(data);

    Ok(output)
}
# process_data("rust").expect("reserving capacity for 12 bytes should never fail");
```

## `try_reserve_exact`

```rust
pub fn try_reserve_exact(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl String`. Stable since 1.57.0.

Tries to reserve the minimum capacity for at least `additional` bytes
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
use std::collections::TryReserveError;

fn process_data(data: &str) -> Result<String, TryReserveError> {
    let mut output = String::new();

    // Pre-reserve the memory, exiting if we can't
    output.try_reserve_exact(data.len())?;

    // Now we know this can't OOM in the middle of our complex work
    output.push_str(data);

    Ok(output)
}
# process_data("rust").expect("reserving capacity for 12 bytes should never fail");
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1343).
