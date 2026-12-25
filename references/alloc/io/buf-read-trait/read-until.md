# `BufRead`: `read_until`

```rust
fn read_until(&mut self, byte: u8, buf: &mut Vec<u8>) -> Result<usize>
```

Provided. Stable since 1.0.0.

Reads all bytes into `buf` until the delimiter `byte` or EOF is reached.

This function will read bytes from the underlying stream until the
delimiter or EOF is found. Once found, all bytes up to, and including,
the delimiter (if found) will be appended to `buf`.

If successful, this function will return the total number of bytes read.

This function is blocking and should be used carefully: it is possible for
an attacker to continuously send bytes without ever sending the delimiter
or EOF.

## Errors

This function will ignore all instances of [`ErrorKind::Interrupted`](../../../core/io/error-kind-enum/error-kind-enum.md) and
will otherwise return any errors returned by [`fill_buf`](fill-buf-and-consume.md#fill_buf).

If an I/O error is encountered then all bytes read so far will be
present in `buf` and its length will have been adjusted appropriately.

## Examples

[`std::io::Cursor`](../../../core/io/cursor-struct/cursor-struct.md) is a type that implements `BufRead`. In
this example, we use [`Cursor`](../../../core/io/cursor-struct/cursor-struct.md) to read all the bytes in a byte slice
in hyphen delimited segments:

```rust
use std::io::{self, BufRead};

let mut cursor = io::Cursor::new(b"lorem-ipsum");
let mut buf = vec![];

// cursor is at 'l'
let num_bytes = cursor.read_until(b'-', &mut buf)
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 6);
assert_eq!(buf, b"lorem-");
buf.clear();

// cursor is at 'i'
let num_bytes = cursor.read_until(b'-', &mut buf)
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 5);
assert_eq!(buf, b"ipsum");
buf.clear();

// cursor is at EOF
let num_bytes = cursor.read_until(b'-', &mut buf)
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 0);
assert_eq!(buf, b"");
```

Source: [`buf_read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buf_read.rs#L205).
