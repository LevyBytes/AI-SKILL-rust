# `std::os::unix::process::ExitStatusExt`: `from_raw` and `into_raw`

## `from_raw`

```rust
fn from_raw(raw: i32) -> Self
```

Required. Stable since 1.12.0.

Creates a new [`ExitStatus`](../../../../process/exit-status-struct/exit-status-struct.md) or [`ExitStatusError`](../../../../process/exit-status-error-struct/exit-status-error-struct.md) from the raw underlying integer status
value from [`wait`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html).

The value should be a **wait status, not an exit status**.

### Example

A signal-terminated [`wait`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html) status carries the signal number, which [`ExitStatus::signal`](signal-and-core-dumped.md)
recovers using the platform's [`WTERMSIG`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html) macro. Note that the bit layout of a
wait status is **not** specified by POSIX and is platform-specific. By convention on most
Unix platforms, the signal number occupies the low 7 bits with the exit-code byte left
zero, so a bare signal number between 1 and 126 is treated as a signal-terminated wait
status. The following example relies on that convention and is therefore not guaranteed to
hold on every target:

```rust,ignore
# if cfg!(target_os = "fuchsia") { return; }
use std::os::unix::process::ExitStatusExt;
use std::process::ExitStatus;

let signal = 15; // SIGTERM
assert!(signal > 0 && signal < 0x7f, "not a valid Unix termination signal: {signal}");

let status = ExitStatus::from_raw(signal);
assert!(!status.success());
assert_eq!(status.code(), None);
assert_eq!(status.signal(), Some(15));
```

Generating an [`ExitStatus`](../../../../process/exit-status-struct/exit-status-struct.md) with a given exit code (0-255) is system-dependent.
The value returned by [`ExitStatus::code`](../../../../process/exit-status-struct/code.md) is specified to come from applying the
[`WEXITSTATUS`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html) macro, but there is no POSIX-specified constructor and the bit
layout is left unspecified. By near-universal convention every Unix libc stores the
8-bit exit code in bits 8..16, so a status built with `(code & 0xff) << 8` will usually
round-trip back to the original exit code:

```rust,ignore
# if cfg!(target_os = "fuchsia") { return; }
use std::os::unix::process::ExitStatusExt;
use std::process::ExitStatus;

let code = 41;
let status = ExitStatus::from_raw((code & 0xff) << 8);
assert_eq!(status.code(), Some(41));
assert!(!status.success());
```

### Panics

- `ExitStatusError::from_raw` panics on an attempt to make an [`ExitStatusError`](../../../../process/exit-status-error-struct/exit-status-error-struct.md) from a
   [`wait`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html) status of `0`.
- `ExitStatus::from_raw` always succeeds and never panics.

## `into_raw`

```rust
fn into_raw(self) -> i32
```

Required. Stable since 1.58.0.

Returns the underlying raw [`wait`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html) status.

The returned integer is a **wait status, not an exit status**.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L349).
