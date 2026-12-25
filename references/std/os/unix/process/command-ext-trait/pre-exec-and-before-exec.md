# `std::os::unix::process::CommandExt`: `pre_exec` and `before_exec`

## `pre_exec`

```rust
unsafe fn pre_exec<F>(&mut self, f: F) -> &mut Command
where
    F: FnMut() -> Result<()> + Send + Sync + 'static,
```

Required. Stable since 1.34.0.

Schedules a closure to be run just before the `exec` function is
invoked.

The closure is allowed to return an I/O error whose OS error code will
be communicated back to the parent and returned as an error from when
the spawn was requested.

Multiple closures can be registered and they will be called in order of
their registration. If a closure returns `Err` then no further closures
will be called and the spawn operation will immediately return with a
failure.

### Notes and Safety

This closure will be run in the context of the child process after a
`fork`. This primarily means that any modifications made to memory on
behalf of this closure will **not** be visible to the parent process.
This is often a very constrained environment where normal operations
like `malloc`, accessing environment variables through [`std::env`](../../../../env/env-module.md)
or acquiring a mutex are not guaranteed to work (due to
other threads perhaps still running when the `fork` was run).

Note that the list of allocating functions includes [`Error::new`](../../../../../alloc/io/error-new-and-error-other.md#new) and
[`Error::other`](../../../../../alloc/io/error-new-and-error-other.md#other). To signal a non-trivial error, prefer [`panic!`](../../../../macros/panic-macro.md).

For further details refer to the [POSIX fork() specification](https://pubs.opengroup.org/onlinepubs/9799919799/functions/fork.html)
and the equivalent documentation for any targeted
platform, especially the requirements around *async-signal-safety*.

This also means that all resources such as file descriptors and
memory-mapped regions got duplicated. It is your responsibility to make
sure that the closure does not violate library invariants by making
invalid use of these duplicates.

Panicking in the closure is safe only if all the format arguments for the
panic message can be safely formatted; this is because although
`Command` calls [`std::panic::always_abort`](../../../../panic/always-abort-function.md)
before calling the pre_exec hook, panic will still try to format the
panic message.

When this closure is run, aspects such as the stdio file descriptors and
working directory have successfully been changed, so output to these
locations might not appear where intended.

## `before_exec`

```rust
unsafe fn before_exec<F>(&mut self, f: F) -> &mut Command
where
    F: FnMut() -> Result<()> + Send + Sync + 'static,
```

Provided. Stable since 1.15.0. Deprecated since 1.37.0: should be unsafe, use `pre_exec` instead.

Schedules a closure to be run just before the `exec` function is
invoked.

`before_exec` used to be a safe method, but it needs to be unsafe since the closure may only
perform operations that are *async-signal-safe*. Hence it got deprecated in favor of the
unsafe [`pre_exec`](#pre_exec). Meanwhile, Rust gained the ability to make an existing safe method
fully unsafe in a new edition, which is how `before_exec` became `unsafe`. It still also
remains deprecated; `pre_exec` should be used instead.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L110).
