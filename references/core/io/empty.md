# `std::io`: `empty` and `Empty`

## `Empty` struct

```rust
#[non_exhaustive]
pub struct Empty;
```

`std::io::Empty`, also `core::io::Empty`. Stable since 1.0.0.

`Empty` ignores any data written via [`Write`](write-trait/write-trait.md), and will always be empty
(returning zero bytes) when read via [`Read`](../../alloc/io/read-trait/read-trait.md).

This struct is generally created by calling [`empty()`](#empty). Please
see the documentation of [`empty()`](#empty) for more details.

### Trait implementations

```rust
impl Copy for Empty
impl Clone for Empty
impl Debug for Empty
impl Default for Empty
impl Write for Empty
impl Write for &Empty
impl Seek for Empty
```

## `empty`

```rust
#[must_use]
pub const fn empty() -> Empty
```

`std::io::empty`, also `core::io::empty`. Stable since 1.0.0; const since 1.79.0.

Creates a value that is always at EOF for reads, and ignores all data written.

All calls to [`write`](write-trait/write.md) on the returned instance will return [`Ok(buf.len())`](../result/result-enum/result-enum.md)
and the contents of the buffer will not be inspected.

All calls to [`read`](../../alloc/io/read-trait/read.md) from the returned reader will return [`Ok(0)`](../result/result-enum/result-enum.md).

### Examples

```rust
use std::io::{self, Write};

let buffer = vec![1, 2, 3, 5, 8];
let num_bytes = io::empty().write(&buffer).unwrap();
assert_eq!(num_bytes, 5);
```

```rust
use std::io::{self, Read};

let mut buffer = String::new();
io::empty().read_to_string(&mut buffer).unwrap();
assert!(buffer.is_empty());
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/util.rs#L15).
