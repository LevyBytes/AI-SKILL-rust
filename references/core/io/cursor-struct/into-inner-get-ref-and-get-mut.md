# `Cursor`: reaching the buffer with `into_inner`, `get_ref` and `get_mut`

## `into_inner`

```rust
pub fn into_inner(self) -> T
```

`impl<T> Cursor<T>`. Stable since 1.0.0.

Consumes this cursor, returning the underlying value.

### Examples

```rust
use std::io::Cursor;

let buff = Cursor::new(Vec::new());
# fn force_inference(_: &Cursor<Vec<u8>>) {}
# force_inference(&buff);

let vec = buff.into_inner();
```

## `get_ref`

```rust
pub const fn get_ref(&self) -> &T
```

`impl<T> Cursor<T>`. Stable since 1.0.0; const since 1.79.0.

Gets a reference to the underlying value in this cursor.

### Examples

```rust
use std::io::Cursor;

let buff = Cursor::new(Vec::new());
# fn force_inference(_: &Cursor<Vec<u8>>) {}
# force_inference(&buff);

let reference = buff.get_ref();
```

## `get_mut`

```rust
pub const fn get_mut(&mut self) -> &mut T
```

`impl<T> Cursor<T>`. Stable since 1.0.0; const since 1.86.0.

Gets a mutable reference to the underlying value in this cursor.

Care should be taken to avoid modifying the internal I/O state of the
underlying value as it may corrupt this cursor's position.

### Examples

```rust
use std::io::Cursor;

let mut buff = Cursor::new(Vec::new());
# fn force_inference(_: &Cursor<Vec<u8>>) {}
# force_inference(&buff);

let reference = buff.get_mut();
```

Source: [`cursor.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/cursor.rs#L119).
