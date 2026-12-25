# `Cursor`: `split` and `split_mut`

## `split`

```rust
pub fn split(&self) -> (&[u8], &[u8])
```

`impl<T> Cursor<T> where T: AsRef<[u8]>`. Nightly-only: `cursor_split`.

Splits the underlying slice at the cursor position and returns them.

### Examples

```rust
#![feature(cursor_split)]
use std::io::Cursor;

let mut buff = Cursor::new(vec![1, 2, 3, 4, 5]);

assert_eq!(buff.split(), ([].as_slice(), [1, 2, 3, 4, 5].as_slice()));

buff.set_position(2);
assert_eq!(buff.split(), ([1, 2].as_slice(), [3, 4, 5].as_slice()));

buff.set_position(6);
assert_eq!(buff.split(), ([1, 2, 3, 4, 5].as_slice(), [].as_slice()));
```

## `split_mut`

```rust
pub fn split_mut(&mut self) -> (&mut [u8], &mut [u8])
```

`impl<T> Cursor<T> where T: AsMut<[u8]>`. Nightly-only: `cursor_split`.

Splits the underlying slice at the cursor position and returns them
mutably.

### Examples

```rust
#![feature(cursor_split)]
use std::io::Cursor;

let mut buff = Cursor::new(vec![1, 2, 3, 4, 5]);

assert_eq!(buff.split_mut(), ([].as_mut_slice(), [1, 2, 3, 4, 5].as_mut_slice()));

buff.set_position(2);
assert_eq!(buff.split_mut(), ([1, 2].as_mut_slice(), [3, 4, 5].as_mut_slice()));

buff.set_position(6);
assert_eq!(buff.split_mut(), ([1, 2, 3, 4, 5].as_mut_slice(), [].as_mut_slice()));
```

Source: [`cursor.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/cursor.rs#L243).
