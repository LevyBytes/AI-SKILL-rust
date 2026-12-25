# `Cursor`: `new`

```rust
pub const fn new(inner: T) -> Cursor<T>
```

`impl<T> Cursor<T>`. Stable since 1.0.0; const since 1.79.0.

Creates a new cursor wrapping the provided underlying in-memory buffer.

Cursor initial position is `0` even if underlying buffer (e.g., [`Vec`](../../../alloc/vec/vec-struct/vec-struct.md))
is not empty. So writing to cursor starts with overwriting [`Vec`](../../../alloc/vec/vec-struct/vec-struct.md)
content, not with appending to it.

## Examples

```rust
use std::io::Cursor;

let buff = Cursor::new(Vec::new());
# fn force_inference(_: &Cursor<Vec<u8>>) {}
# force_inference(&buff);
```

Source: [`cursor.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/cursor.rs#L101).
