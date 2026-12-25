# `BufReader`: `peek`

```rust
pub fn peek(&mut self, n: usize) -> Result<&[u8]>
```

`impl<R: Read + ?Sized> BufReader<R>`. Nightly-only: `bufreader_peek`.

Attempt to look ahead `n` bytes.

`n` must be less than or equal to `capacity`.

The returned slice may be less than `n` bytes long if
end of file is reached.

After calling this method, you may call [`consume`](../buf-read-trait/fill-buf-and-consume.md#consume)
with a value less than or equal to `n` to advance over some or all of
the returned bytes.

## Examples

```rust
#![feature(bufreader_peek)]
use std::io::{Read, BufReader};

let mut bytes = &b"oh, hello there"[..];
let mut rdr = BufReader::with_capacity(6, &mut bytes);
assert_eq!(rdr.peek(2).unwrap(), b"oh");
let mut buf = [0; 4];
rdr.read(&mut buf[..]).unwrap();
assert_eq!(&buf, b"oh, ");
assert_eq!(rdr.peek(5).unwrap(), b"hello");
let mut s = String::new();
rdr.read_to_string(&mut s).unwrap();
assert_eq!(&s, "hello there");
assert_eq!(rdr.peek(1).unwrap().len(), 0);
```

Source: [`bufreader.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufreader.rs#L147).
