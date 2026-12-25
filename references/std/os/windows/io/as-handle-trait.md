# `std::os::windows::io::AsHandle` trait

```rust
pub trait AsHandle
```

`std::os::windows::io::AsHandle`. Stable since 1.63.0.

A trait to borrow the handle from an underlying object.

## `as_handle`

```rust
fn as_handle(&self) -> BorrowedHandle<'_>
```

Required. Stable since 1.63.0.

Borrows the handle.

### Example

```rust,no_run
use std::fs::File;
# use std::io;
use std::os::windows::io::{AsHandle, BorrowedHandle};

let mut f = File::open("foo.txt")?;
let borrowed_handle: BorrowedHandle<'_> = f.as_handle();
# Ok::<(), io::Error>(())
```

### Implementation for `Arc<T>`

```rust
impl<T: AsHandle + ?Sized> AsHandle for Arc<T>
```

Stable since 1.71.0. Available with `cfg(windows)`.

This impl allows implementing traits that require `AsHandle` on Arc.

```rust
# #[cfg(windows)] mod group_cfg {
# use std::os::windows::io::AsHandle;
use std::fs::File;
use std::sync::Arc;

trait MyTrait: AsHandle {}
impl MyTrait for Arc<File> {}
impl MyTrait for Box<File> {}
# }
```

Source: [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs#L423).
