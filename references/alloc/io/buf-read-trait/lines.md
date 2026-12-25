# `BufRead`: `lines`

```rust
fn lines(self) -> Lines<Self>
where
    Self: Sized,
```

Provided. Stable since 1.0.0.

Returns an iterator over the lines of this reader.

The iterator returned from this function will yield instances of
[`io::Result<String>`](../../../core/io/result-alias.md). Each string returned will *not* have a newline
byte (the `0xA` byte) or `CRLF` (`0xD`, `0xA` bytes) at the end.

## Examples

[`std::io::Cursor`](../../../core/io/cursor-struct/cursor-struct.md) is a type that implements `BufRead`. In
this example, we use [`Cursor`](../../../core/io/cursor-struct/cursor-struct.md) to iterate over all the lines in a byte
slice.

```rust
use std::io::{self, BufRead};

let cursor = io::Cursor::new(b"lorem\nipsum\r\ndolor");

let mut lines_iter = cursor.lines().map(|l| l.unwrap());
assert_eq!(lines_iter.next(), Some(String::from("lorem")));
assert_eq!(lines_iter.next(), Some(String::from("ipsum")));
assert_eq!(lines_iter.next(), Some(String::from("dolor")));
assert_eq!(lines_iter.next(), None);
```

## Errors

Each line of the iterator has the same error semantics as [`BufRead::read_line`](read-line.md).

Source: [`buf_read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buf_read.rs#L422).
