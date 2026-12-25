# `BufRead`: `read_line`

```rust
fn read_line(&mut self, buf: &mut String) -> Result<usize>
```

Provided. Stable since 1.0.0.

Reads all bytes until a newline (the `0xA` byte) is reached, and append
them to the provided [`String`](../../string/string-struct/string-struct.md) buffer.

Previous content of the buffer will be preserved. To avoid appending to
the buffer, you need to [`clear`](../../string/string-struct/removing-text/clear.md) it first.

This function will read bytes from the underlying stream until the
newline delimiter (the `0xA` byte) or EOF is found. Once found, all bytes
up to, and including, the delimiter (if found) will be appended to
`buf`.

If successful, this function will return the total number of bytes read.

If this function returns [`Ok(0)`](../../../core/result/result-enum/result-enum.md), the stream has reached EOF.

This function is blocking and should be used carefully: it is possible for
an attacker to continuously send bytes without ever sending a newline
or EOF. You can use [`take`](../read-trait/take.md) to limit the maximum number of bytes read.

## Errors

This function has the same error semantics as [`read_until`](read-until.md) and will
also return an error if the read bytes are not valid UTF-8. If an I/O
error is encountered then `buf` may contain some bytes already read in
the event that all data read so far was valid UTF-8.

## Examples

[`std::io::Cursor`](../../../core/io/cursor-struct/cursor-struct.md) is a type that implements `BufRead`. In
this example, we use [`Cursor`](../../../core/io/cursor-struct/cursor-struct.md) to read all the lines in a byte slice:

```rust
use std::io::{self, BufRead};

let mut cursor = io::Cursor::new(b"foo\nbar");
let mut buf = String::new();

// cursor is at 'f'
let num_bytes = cursor.read_line(&mut buf)
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 4);
assert_eq!(buf, "foo\n");
buf.clear();

// cursor is at 'b'
let num_bytes = cursor.read_line(&mut buf)
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 3);
assert_eq!(buf, "bar");
buf.clear();

// cursor is at EOF
let num_bytes = cursor.read_line(&mut buf)
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 0);
assert_eq!(buf, "");
```

Source: [`buf_read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buf_read.rs#L342).
