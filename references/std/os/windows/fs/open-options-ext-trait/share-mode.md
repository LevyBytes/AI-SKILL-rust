# `std::os::windows::fs::OpenOptionsExt`: `share_mode`

```rust
fn share_mode(&mut self, val: u32) -> &mut Self
```

Required. Stable since 1.10.0.

Overrides the `dwShareMode` argument to the call to [`CreateFile`](https://docs.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilea) with
the specified value.

By default `share_mode` is set to
`FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE`. This allows
other processes to read, write, and delete/rename the same file
while it is open. Removing any of the flags will prevent other
processes from performing the corresponding operation until the file
handle is closed.

## Examples

```rust,no_run
use std::fs::OpenOptions;
use std::os::windows::prelude::*;

// Do not allow others to read or modify this file while we have it open
// for writing.
let file = OpenOptions::new()
    .write(true)
    .share_mode(0)
    .open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L317).
