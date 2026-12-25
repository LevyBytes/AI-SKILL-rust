# `std::io`: `sink` and `Sink`

## `Sink` struct

```rust
#[non_exhaustive]
pub struct Sink;
```

`std::io::Sink`, also `core::io::Sink`. Stable since 1.0.0.

A writer which will move data into the void.

This struct is generally created by calling [`sink()`](#sink). Please
see the documentation of [`sink()`](#sink) for more details.

### Trait implementations

```rust
impl Copy for Sink
impl Clone for Sink
impl Debug for Sink
impl Default for Sink
impl Write for Sink
impl Write for &Sink
```

## `sink`

```rust
#[must_use]
pub const fn sink() -> Sink
```

`std::io::sink`, also `core::io::sink`. Stable since 1.0.0; const since 1.79.0.

Creates an instance of a writer which will successfully consume all data.

All calls to [`write`](write-trait/write.md) on the returned instance will return [`Ok(buf.len())`](../result/result-enum/result-enum.md)
and the contents of the buffer will not be inspected.

### Examples

```rust
use std::io::{self, Write};

let buffer = vec![1, 2, 3, 5, 8];
let num_bytes = io::sink().write(&buffer).unwrap();
assert_eq!(num_bytes, 5);
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/util.rs#L221).
