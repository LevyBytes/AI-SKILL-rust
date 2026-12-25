# `Vec`: the whole vector as a slice with `as_slice` and `as_mut_slice`

## `as_slice`

```rust
pub const fn as_slice(&self) -> &[T]
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.7.0; const since 1.87.0.

Extracts a slice containing the entire vector.

Equivalent to `&s[..]`.

### Examples

```rust
use std::io::{self, Write};
let buffer = vec![1, 2, 3, 5, 8];
io::sink().write(buffer.as_slice()).unwrap();
```

## `as_mut_slice`

```rust
pub const fn as_mut_slice(&mut self) -> &mut [T]
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.7.0; const since 1.87.0.

Extracts a mutable slice of the entire vector.

Equivalent to `&mut s[..]`.

### Examples

```rust
use std::io::{self, Read};
let mut buffer = vec![0; 3];
io::repeat(0b101).read_exact(buffer.as_mut_slice()).unwrap();
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1768).
