# `BufRead`: working on the internal buffer with `fill_buf` and `consume`

## `fill_buf`

```rust
fn fill_buf(&mut self) -> Result<&[u8]>
```

Required. Stable since 1.0.0.

Returns the contents of the internal buffer, filling it with more data, via [`Read`](../read-trait/read-trait.md) methods, if empty.

This is a lower-level method and is meant to be used together with [`consume`](#consume),
which can be used to mark bytes that should not be returned by subsequent calls to `read`.

Returns an empty buffer when the stream has reached EOF.

### Errors

This function will return an I/O error if a [`Read`](../read-trait/read-trait.md) method was called, but returned an error.

### Examples

A locked standard input implements `BufRead`:

```rust,no_run
use std::io;
use std::io::prelude::*;

let stdin = io::stdin();
let mut stdin = stdin.lock();

let buffer = stdin.fill_buf()?;

// work with buffer
println!("{buffer:?}");

// mark the bytes we worked with as read
let length = buffer.len();
stdin.consume(length);
# std::io::Result::Ok(())
```

## `consume`

```rust
fn consume(&mut self, amount: usize)
```

Required. Stable since 1.0.0.

Marks the given `amount` of additional bytes from the internal buffer as having been read.
Subsequent calls to `read` only return bytes that have not been marked as read.

This is a lower-level method and is meant to be used together with [`fill_buf`](#fill_buf),
which can be used to fill the internal buffer via [`Read`](../read-trait/read-trait.md) methods.

It is a logic error if `amount` exceeds the number of unread bytes in the internal buffer, which is returned by [`fill_buf`](#fill_buf).

### Examples

Since `consume()` is meant to be used with [`fill_buf`](#fill_buf),
that method's example includes an example of `consume()`.

Source: [`buf_read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buf_read.rs#L93).
