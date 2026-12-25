# `Read`: reading numbers with `read_le` and `read_be`

## `read_le`

```rust
fn read_le<T: FromEndianBytes>(&mut self) -> Result<T>
where
    Self: Sized,
```

Provided. Nightly-only: `read_le`.

Read and return a type (e.g. an integer) in little-endian order.

You can specify the type with turbofish (`reader.read_le::<u64>()`), or let type inference
determine the type based on how the return value gets used.

Like `read_exact`, if this function encounters an "end of file" before reading the desired
number of bytes, it returns an error of the kind [`ErrorKind::UnexpectedEof`](../../../core/io/error-kind-enum/error-kind-enum.md).

```rust
#![feature(read_le)]
use std::io::Cursor;
use std::io::prelude::*;

fn main() -> std::io::Result<()> {
    let mut buf = Cursor::new([1, 2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 4, 3, 2]);
    let x: u64 = buf.read_le()?;
    let y: u32 = buf.read_le()?;
    let z = buf.read_le::<u16>()?;
    assert_eq!(x, 0x807060504030201);
    assert_eq!(y, 0x6070809);
    assert_eq!(z, 0x405);
    Ok(())
}
```

## `read_be`

```rust
fn read_be<T: FromEndianBytes>(&mut self) -> Result<T>
where
    Self: Sized,
```

Provided. Nightly-only: `read_le`.

Read and return a type (e.g. an integer) in big-endian order.

You can specify the type with turbofish (`reader.read_be::<u64>()`), or let type inference
determine the type based on how the return value gets used.

Like `read_exact`, if this function encounters an "end of file" before reading the desired
number of bytes, it returns an error of the kind [`ErrorKind::UnexpectedEof`](../../../core/io/error-kind-enum/error-kind-enum.md).

```rust
#![feature(read_le)]
use std::io::Cursor;
use std::io::prelude::*;

fn main() -> std::io::Result<()> {
    let mut buf = Cursor::new([1, 2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 4, 3, 2]);
    let x: u64 = buf.read_be()?;
    let y: u32 = buf.read_be()?;
    let z = buf.read_be::<u16>()?;
    assert_eq!(x, 0x102030405060708);
    assert_eq!(y, 0x9080706);
    assert_eq!(z, 0x504);
    Ok(())
}
```

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L675).
