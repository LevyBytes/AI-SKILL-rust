# `std::os::windows::fs::OpenOptionsExt`: `security_qos_flags`

```rust
fn security_qos_flags(&mut self, flags: u32) -> &mut Self
```

Required. Stable since 1.10.0.

Sets the `dwSecurityQosFlags` argument to the call to [`CreateFile2`](https://docs.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfile2) to
the specified value (or combines it with `custom_flags` and `attributes`
to set the `dwFlagsAndAttributes` for [`CreateFile`](https://docs.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilea)).

By default `security_qos_flags` is not set. It should be specified when
opening a named pipe, to control to which degree a server process can
act on behalf of a client process (security impersonation level).

When `security_qos_flags` is not set, a malicious program can gain the
elevated privileges of a privileged Rust process when it allows opening
user-specified paths, by tricking it into opening a named pipe. So
arguably `security_qos_flags` should also be set when opening arbitrary
paths. However the bits can then conflict with other flags, specifically
`FILE_FLAG_OPEN_NO_RECALL`.

For information about possible values, see [Impersonation Levels](https://docs.microsoft.com/en-us/windows/win32/api/winnt/ne-winnt-security_impersonation_level) on the
Windows Dev Center site. The `SECURITY_SQOS_PRESENT` flag is set
automatically when using this method.

## Examples

```rust,no_run
# #![allow(unexpected_cfgs)]
# #[cfg(for_demonstration_only)]
extern crate winapi;
# mod winapi { pub const SECURITY_IDENTIFICATION: u32 = 0; }
use std::fs::OpenOptions;
use std::os::windows::prelude::*;

let file = OpenOptions::new()
    .write(true)
    .create(true)

    // Sets the flag value to `SecurityIdentification`.
    .security_qos_flags(winapi::SECURITY_IDENTIFICATION)

    .open(r"\\.\pipe\MyPipe");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L435).
