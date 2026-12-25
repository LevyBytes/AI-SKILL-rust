# `std::io`: `repeat` and `Repeat`

## `Repeat` struct

```rust
#[non_exhaustive]
pub struct Repeat { /* private fields */ }
```

`std::io::Repeat`, also `core::io::Repeat`. Stable since 1.0.0.

A reader which yields one byte over and over and over and over and over and...

This struct is generally created by calling [`repeat()`](#repeat). Please
see the documentation of [`repeat()`](#repeat) for more details.

### Trait implementations

```rust
impl Debug for Repeat
```

## `repeat`

```rust
#[must_use]
pub const fn repeat(byte: u8) -> Repeat
```

`std::io::repeat`, also `core::io::repeat`. Stable since 1.0.0; const since 1.79.0.

Creates an instance of a reader that infinitely repeats one byte.

All reads from this reader will succeed by filling the specified buffer with
the given byte.

### Examples

```rust
use std::io::{self, Read};

let mut buffer = [0; 3];
io::repeat(0b101).read_exact(&mut buffer).unwrap();
assert_eq!(buffer, [0b101, 0b101, 0b101]);
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/util.rs#L166).
