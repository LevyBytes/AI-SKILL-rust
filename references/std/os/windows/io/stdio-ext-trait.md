# `std::os::windows::io::StdioExt`: `set_handle`, `replace_handle` and `take_handle`

```rust
pub trait StdioExt
```

`std::os::windows::io::StdioExt`. Nightly-only: `stdio_swap`.

## `set_handle`

```rust
fn set_handle<T: Into<OwnedHandle>>(&mut self, handle: Option<T>) -> Result<()>
```

Required. Nightly-only: `stdio_swap`.

Sets the stdio console handle to `handle`, or `NULL` if it is `None`.
The old handle, if any, will not be closed, i.e. it is leaked because
console handles are shared global resources.

Rust std::io write buffers (if any) are flushed, but other runtimes
(e.g. C stdio) or libraries that acquire a clone of the file handle
will not be aware of this change.

```rust,no_run
#![feature(stdio_swap)]
use std::io::{self, Read, Write};
use std::os::windows::io::StdioExt;

fn main() -> io::Result<()> {
   let (reader, mut writer) = io::pipe()?;
   let mut stdin = io::stdin();
   stdin.set_handle(Some(reader))?;
   writer.write_all(b"Hello, world!")?;
   let mut buffer = vec![0; 13];
   assert_eq!(stdin.read(&mut buffer)?, 13);
   assert_eq!(&buffer, b"Hello, world!");
   Ok(())
}
```

## `replace_handle`

```rust
fn replace_handle<T: Into<OwnedHandle>>(
    &mut self,
    replace_with: T,
) -> Result<Option<BorrowedHandle<'static>>>
```

Required. Nightly-only: `stdio_swap`.

Sets the stdio console handle to `replace_with`. The previous handle is returned, or
`None` if it was `NULL`.

The returned handle is a `BorrowedHandle<'static>` because console handles are shared global resources
and may have been obtained by other functions or threads.
Only if you have ensured that no other part of the program has borrowed this handle you can convert it into
an `OwnedHandle` and drop that to close it.

Like `set_handle()`, Rust std::io write buffers (if any) are flushed.

## `take_handle`

```rust
fn take_handle(&mut self) -> Result<Option<BorrowedHandle<'static>>>
```

Required. Nightly-only: `stdio_swap`.

Sets the stdio console handle to `NULL` and returns the old one

See [`set_handle()`](#set_handle) for additional details.

Source: [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/mod.rs#L77).
