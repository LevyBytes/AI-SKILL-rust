# `std::os::fd`: the `STDIN`, `STDOUT` and `STDERR` constants

## `STDIN`

```rust
pub const STDIN: BorrowedFd<'static>;
```

`std::os::fd::STDIN`, also `std::os::unix::io::STDIN`, `std::os::wasi::io::STDIN`. Nightly-only: `stdio_fd_consts`.

The file descriptor for the standard input stream of the current process.

See [`io::stdin()`](../../io/stdin-function.md) for the higher level handle, which should be preferred
whenever possible. See [`STDERR`](#stderr) for why the file descriptor might be required and caveats.

## `STDOUT`

```rust
pub const STDOUT: BorrowedFd<'static>;
```

`std::os::fd::STDOUT`, also `std::os::unix::io::STDOUT`, `std::os::wasi::io::STDOUT`. Nightly-only: `stdio_fd_consts`.

The file descriptor for the standard output stream of the current process.

See [`io::stdout()`](../../io/stdout-function.md) for the higher level handle, which should be preferred
whenever possible. See [`STDERR`](#stderr) for why the file descriptor might be required and caveats. In
addition to the issues discussed there, note that [`Stdout`](../../io/stdout-struct/stdout-struct.md) is buffered by
default, and writing to the file descriptor will bypass this buffer.

## `STDERR`

```rust
pub const STDERR: BorrowedFd<'static>;
```

`std::os::fd::STDERR`, also `std::os::unix::io::STDERR`, `std::os::wasi::io::STDERR`. Nightly-only: `stdio_fd_consts`.

The file descriptor for the standard error stream of the current process.

See [`io::stderr()`](../../io/stderr-function.md) for the higher level handle, which should be preferred
whenever possible. However, there are situations where touching the `std::io` handles (or most
other parts of the standard library) risks deadlocks or other subtle bugs. For example:

- Global allocators must be careful to [avoid reentrancy](../../../core/alloc/global-alloc-trait/global-alloc-trait.md#re-entrance), and the
  `std::io` handles may allocate memory on (some) accesses.
- Signal handlers must be *async-signal-safe*, which rules out panicking, taking locks (may
  deadlock if the signal handler interrupted a thread holding that lock), allocating memory, or
  anything else that is not explicitly declared async-signal-safe.
- `CommandExt::pre_exec` callbacks can safely panic (with some limitations), but otherwise must
  abide by similar limitations as signal handlers. In particular, at the time these callbacks
  run, the stdio file descriptors have already been replaced, but the locks protecting the
  `std::io` handles may be permanently locked if another thread held the lock at `fork()` time.

In these and similar cases, direct access to the file descriptor may be required. However, in
most cases, using the `std::io` handles and accessing the file descriptor via the `AsFd`
implementations is preferable, as it enables cooperation with the standard library's locking and
buffering.

### I/O safety

This is a `BorrowedFd<'static>` because the standard input/output/error streams are shared
resources that must remain available for the lifetime of the process. This is only true when
linking `std`, and may not always hold for [code running before `main()`](../../use-before-and-after-main.md#use-before-and-after-main) or
in `no_std` environments. It is [unsound](../../io/io-safety.md#io-safety) to close these file descriptors. Safe
patterns for changing these file descriptors are available on Unix via the `StdioExt` extension
trait.

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/stdio.rs#L8).
