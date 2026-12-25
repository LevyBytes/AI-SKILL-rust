# `BufRead`: `skip_until`

```rust
fn skip_until(&mut self, byte: u8) -> Result<usize>
```

Provided. Stable since 1.83.0.

Skips all bytes until the delimiter `byte` or EOF is reached.

This function will read (and discard) bytes from the underlying stream until the
delimiter or EOF is found.

If successful, this function will return the total number of bytes read,
including the delimiter byte if found.

This is useful for efficiently skipping data such as NUL-terminated strings
in binary file formats without buffering.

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
this example, we use [`Cursor`](../../../core/io/cursor-struct/cursor-struct.md) to read some NUL-terminated information
about Ferris from a binary string, skipping the fun fact:

```rust
use std::io::{self, BufRead};

let mut cursor = io::Cursor::new(b"Ferris\0Likes long walks on the beach\0Crustacean\0!");

// read name
let mut name = Vec::new();
let num_bytes = cursor.read_until(b'\0', &mut name)
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 7);
assert_eq!(name, b"Ferris\0");

// skip fun fact
let num_bytes = cursor.skip_until(b'\0')
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 30);

// read animal type
let mut animal = Vec::new();
let num_bytes = cursor.read_until(b'\0', &mut animal)
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 11);
assert_eq!(animal, b"Crustacean\0");

// reach EOF
let num_bytes = cursor.skip_until(b'\0')
    .expect("reading from cursor won't fail");
assert_eq!(num_bytes, 1);
```

Source: [`buf_read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buf_read.rs#L272).
