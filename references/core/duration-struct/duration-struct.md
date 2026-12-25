# `std::time::Duration` struct

`std::time::Duration`, also `core::time::Duration`.

```rust
pub struct Duration { /* private fields */ }
```

Stable since 1.3.0.

A `Duration` type to represent a span of time, typically used for system
timeouts.

Each `Duration` is composed of a whole number of seconds and a fractional part
represented in nanoseconds. If the underlying system does not support
nanosecond-level precision, APIs binding a system timeout will typically round up
the number of nanoseconds.

`Duration`s implement many common traits, including [`Add`](../ops/arithmetic-operators/add-trait.md), [`Sub`](../ops/arithmetic-operators/sub-trait.md), and other
[`ops`](../ops/ops-module.md) traits. It implements [`Default`](../default-trait/default-trait.md) by returning a zero-length `Duration`.

## Examples

```rust
use std::time::Duration;

let five_seconds = Duration::new(5, 0);
let five_seconds_and_five_nanos = five_seconds + Duration::new(0, 5);

assert_eq!(five_seconds_and_five_nanos.as_secs(), 5);
assert_eq!(five_seconds_and_five_nanos.subsec_nanos(), 5);

let ten_millis = Duration::from_millis(10);
```

## Formatting `Duration` values

`Duration` intentionally does not have a `Display` impl, as there are a
variety of ways to format spans of time for human readability. `Duration`
provides a `Debug` impl that shows the full precision of the value.

The `Debug` output uses the non-ASCII "µs" suffix for microseconds. If your
program output may appear in contexts that cannot rely on full Unicode
compatibility, you may wish to format `Duration` objects yourself or use a
crate to do so.

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/time.rs#L81).
