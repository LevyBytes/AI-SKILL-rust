# `std::os::windows::fs::OpenOptionsExt`: `custom_flags`

```rust
fn custom_flags(&mut self, flags: u32) -> &mut Self
```

Required. Stable since 1.10.0.

Sets extra flags for the `dwFileFlags` argument to the call to
[`CreateFile2`](https://docs.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfile2) to the specified value (or combines it with
`attributes` and `security_qos_flags` to set the `dwFlagsAndAttributes`
for [`CreateFile`](https://docs.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilea)).

Custom flags can only set flags, not remove flags set by Rust's options.
This option overwrites any previously set custom flags.

## Examples

```rust,no_run
# #![allow(unexpected_cfgs)]
# #[cfg(for_demonstration_only)]
extern crate winapi;
# mod winapi { pub const FILE_FLAG_DELETE_ON_CLOSE: u32 = 0x04000000; }

use std::fs::OpenOptions;
use std::os::windows::prelude::*;

let file = OpenOptions::new()
    .create(true)
    .write(true)
    .custom_flags(winapi::FILE_FLAG_DELETE_ON_CLOSE)
    .open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L349).
