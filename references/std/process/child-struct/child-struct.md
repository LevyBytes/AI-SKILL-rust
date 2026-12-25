# `std::process::Child` struct and its `stdin`, `stdout` and `stderr` fields

`std::process::Child`.

```rust
pub struct Child {
    pub stdin: Option<ChildStdin>,
    pub stdout: Option<ChildStdout>,
    pub stderr: Option<ChildStderr>,
    /* private fields */
}
```

Stable since 1.0.0.

Representation of a running or exited child process.

This structure is used to represent and manage child processes. A child
process is created via the [`Command`](../command-struct/command-struct.md) struct, which configures the
spawning process and can itself be constructed using a builder-style
interface.

There is no implementation of [`Drop`](../../../core/ops/drop-trait/drop-trait.md) for child processes,
so if you do not ensure the `Child` has exited then it will continue to
run, even after the `Child` handle to the child process has gone out of
scope.

Calling [`wait`](wait-and-try-wait.md#wait) (or other functions that wrap around it) will make
the parent process wait until the child has actually exited before
continuing.

## Warning

On some systems, calling [`wait`](wait-and-try-wait.md#wait) or similar is necessary for the OS to
release resources. A process that terminated but has not been waited on is
still around as a "zombie". Leaving too many zombies around may exhaust
global resources (for example process IDs).

The standard library does *not* automatically wait on child processes (not
even if the `Child` is dropped), it is up to the application developer to do
so. As a consequence, dropping `Child` handles without waiting on them first
is not recommended in long-running applications.

## Examples

```rust,should_panic
use std::process::Command;

let mut child = Command::new("/bin/cat")
    .arg("file.txt")
    .spawn()
    .expect("child should spawn");

let ecode = child.wait().expect("child should be running");

assert!(ecode.success());
```

## Fields

**`stdin: Option<ChildStdin>`**: The handle for writing to the child's standard input (stdin), if it
has been captured. You might find it helpful to do

```rust,ignore
let stdin = child.stdin.take().expect("handle should be present");
```

to avoid partially moving the `child` and thus blocking yourself from calling
functions on `child` while using `stdin`.

**`stdout: Option<ChildStdout>`**: The handle for reading from the child's standard output (stdout), if it
has been captured. You might find it helpful to do

```rust,ignore
let stdout = child.stdout.take().expect("handle should be present");
```

to avoid partially moving the `child` and thus blocking yourself from calling
functions on `child` while using `stdout`.

**`stderr: Option<ChildStderr>`**: The handle for reading from the child's standard error (stderr), if it
has been captured. You might find it helpful to do

```rust,ignore
let stderr = child.stderr.take().expect("handle should be present");
```

to avoid partially moving the `child` and thus blocking yourself from calling
functions on `child` while using `stderr`.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L219).
