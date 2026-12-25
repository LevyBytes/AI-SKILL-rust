# `Cursor`: `position` and `set_position`

## `position`

```rust
pub const fn position(&self) -> u64
```

`impl<T> Cursor<T>`. Stable since 1.0.0; const since 1.79.0.

Returns the current position of this cursor.

### Examples

```rust
use std::io::Cursor;
use std::io::prelude::*;
use std::io::SeekFrom;

let mut buff = Cursor::new(vec![1, 2, 3, 4, 5]);

assert_eq!(buff.position(), 0);

buff.seek(SeekFrom::Current(2)).unwrap();
assert_eq!(buff.position(), 2);

buff.seek(SeekFrom::Current(-1)).unwrap();
assert_eq!(buff.position(), 1);
```

## `set_position`

```rust
pub const fn set_position(&mut self, pos: u64)
```

`impl<T> Cursor<T>`. Stable since 1.0.0; const since 1.86.0.

Sets the position of this cursor.

### Examples

```rust
use std::io::Cursor;

let mut buff = Cursor::new(vec![1, 2, 3, 4, 5]);

assert_eq!(buff.position(), 0);

buff.set_position(2);
assert_eq!(buff.position(), 2);

buff.set_position(4);
assert_eq!(buff.position(), 4);
```

Source: [`cursor.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/cursor.rs#L185).
