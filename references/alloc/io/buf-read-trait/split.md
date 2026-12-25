# `BufRead`: `split`

```rust
fn split(self, byte: u8) -> Split<Self>
where
    Self: Sized,
```

Provided. Stable since 1.0.0.

Returns an iterator over the contents of this reader split on the byte
`byte`.

The iterator returned from this function will return instances of
[`io::Result<Vec<u8>>`](../../../core/io/result-alias.md). Each vector returned will *not* have
the delimiter byte at the end.

This function will yield errors whenever [`read_until`](read-until.md) would have
also yielded an error.

## Examples

[`std::io::Cursor`](../../../core/io/cursor-struct/cursor-struct.md) is a type that implements `BufRead`. In
this example, we use [`Cursor`](../../../core/io/cursor-struct/cursor-struct.md) to iterate over all hyphen delimited
segments in a byte slice

```rust
use std::io::{self, BufRead};

let cursor = io::Cursor::new(b"lorem-ipsum-dolor");

let mut split_iter = cursor.split(b'-').map(|l| l.unwrap());
assert_eq!(split_iter.next(), Some(b"lorem".to_vec()));
assert_eq!(split_iter.next(), Some(b"ipsum".to_vec()));
assert_eq!(split_iter.next(), Some(b"dolor".to_vec()));
assert_eq!(split_iter.next(), None);
```

Source: [`buf_read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buf_read.rs#L383).
