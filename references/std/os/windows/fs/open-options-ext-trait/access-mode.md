# `std::os::windows::fs::OpenOptionsExt`: `access_mode`

```rust
fn access_mode(&mut self, access: u32) -> &mut Self
```

Required. Stable since 1.10.0.

Overrides the `dwDesiredAccess` argument to the call to [`CreateFile`](https://docs.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilea)
with the specified value.

This will override the `read`, `write`, and `append` flags on the
`OpenOptions` structure. This method provides fine-grained control over
the permissions to read, write and append data, attributes (like hidden
and system), and extended attributes.

## Examples

```rust,no_run
use std::fs::OpenOptions;
use std::os::windows::prelude::*;

// Open without read and write permission, for example if you only need
// to call `stat` on the file
let file = OpenOptions::new().access_mode(0).open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L288).
