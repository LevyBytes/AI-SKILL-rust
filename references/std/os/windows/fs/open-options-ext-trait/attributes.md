# `std::os::windows::fs::OpenOptionsExt`: `attributes`

```rust
fn attributes(&mut self, val: u32) -> &mut Self
```

Required. Stable since 1.10.0.

Sets the `dwFileAttributes` argument to the call to [`CreateFile2`](https://docs.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfile2) to
the specified value (or combines it with `custom_flags` and
`security_qos_flags` to set the `dwFlagsAndAttributes` for
[`CreateFile`](https://docs.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilea)).

If a _new_ file is created because it does not yet exist and
`.create(true)` or `.create_new(true)` are specified, the new file is
given the attributes declared with `.attributes()`.

If an _existing_ file is opened with `.create(true).truncate(true)`, its
existing attributes are preserved and combined with the ones declared
with `.attributes()`.

In all other cases the attributes get ignored.

## Examples

```rust,no_run
# #![allow(unexpected_cfgs)]
# #[cfg(for_demonstration_only)]
extern crate winapi;
# mod winapi { pub const FILE_ATTRIBUTE_HIDDEN: u32 = 2; }

use std::fs::OpenOptions;
use std::os::windows::prelude::*;

let file = OpenOptions::new()
    .write(true)
    .create(true)
    .attributes(winapi::FILE_ATTRIBUTE_HIDDEN)
    .open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L388).
