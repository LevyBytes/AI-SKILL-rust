# `OsString`: `try_reserve` and `try_reserve_exact`

## `try_reserve`

```rust
pub fn try_reserve(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl OsString`. Stable since 1.63.0.

Tries to reserve capacity for at least `additional` more length units
in the given `OsString`. The string may reserve more space to speculatively avoid
frequent reallocations. After calling `try_reserve`, capacity will be
greater than or equal to `self.len() + additional` if it returns `Ok(())`.
Does nothing if capacity is already sufficient. This method preserves
the contents even if an error occurs.

See the main `OsString` documentation information about encoding and capacity units.

### Errors

If the capacity overflows, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::ffi::{OsStr, OsString};
use std::collections::TryReserveError;

fn process_data(data: &str) -> Result<OsString, TryReserveError> {
    let mut s = OsString::new();

    // Pre-reserve the memory, exiting if we can't
    s.try_reserve(OsStr::new(data).len())?;

    // Now we know this can't OOM in the middle of our complex work
    s.push(data);

    Ok(s)
}
# process_data("123").expect("why is the test harness OOMing on 3 bytes?");
```

## `try_reserve_exact`

```rust
pub fn try_reserve_exact(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl OsString`. Stable since 1.63.0.

Tries to reserve the minimum capacity for at least `additional`
more length units in the given `OsString`. After calling
`try_reserve_exact`, capacity will be greater than or equal to
`self.len() + additional` if it returns `Ok(())`.
Does nothing if the capacity is already sufficient.

Note that the allocator may give the `OsString` more space than it
requests. Therefore, capacity can not be relied upon to be precisely
minimal. Prefer [`try_reserve`](#try_reserve) if future insertions are expected.

See the main `OsString` documentation information about encoding and capacity units.

### Errors

If the capacity overflows, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::ffi::{OsStr, OsString};
use std::collections::TryReserveError;

fn process_data(data: &str) -> Result<OsString, TryReserveError> {
    let mut s = OsString::new();

    // Pre-reserve the memory, exiting if we can't
    s.try_reserve_exact(OsStr::new(data).len())?;

    // Now we know this can't OOM in the middle of our complex work
    s.push(data);

    Ok(s)
}
# process_data("123").expect("why is the test harness OOMing on 3 bytes?");
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L405).
