# `std::os::windows::process::CommandExt`: `inherit_handles` and `async_pipes`

## `inherit_handles`

```rust
fn inherit_handles(&mut self, inherit_handles: bool) -> &mut Command
```

Required. Nightly-only: `windows_process_extensions_inherit_handles`.

If this flag is set to `true`, each inheritable handle in the calling
process is inherited by the new process. If the flag is `false`, the
handles are not inherited.

The default value for this flag is `true`.

**Note** that inherited handles have the same value and access rights
as the original handles. For additional discussion of inheritable handles,
see the [Remarks](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessw#remarks) section of the `CreateProcessW` documentation.

## `async_pipes`

```rust
fn async_pipes(&mut self, always_async: bool) -> &mut Command
```

Required. Nightly-only: `windows_process_extensions_async_pipes`.

When [`process::Command`](../../../../process/command-struct/command-struct.md) creates pipes, request that our side is always async.

By default [`process::Command`](../../../../process/command-struct/command-struct.md) may choose to use pipes where both ends
are opened for synchronous read or write operations. By using
`async_pipes(true)`, this behavior is overridden so that our side is
always async.

This is important because if doing async I/O a pipe or a file has to be
opened for async access.

The end of the pipe sent to the child process will always be synchronous
regardless of this option.

### Example

```rust
#![feature(windows_process_extensions_async_pipes)]
use std::os::windows::process::CommandExt;
use std::process::{Command, Stdio};

# let program = "";

Command::new(program)
    .async_pipes(true)
    .stdin(Stdio::piped())
    .stdout(Stdio::piped())
    .stderr(Stdio::piped());
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs#L385).
