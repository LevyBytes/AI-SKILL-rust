# `Command`: `spawn`

```rust
pub fn spawn(&mut self) -> Result<Child>
```

`impl Command`. Stable since 1.0.0.

Executes the command as a child process, returning a handle to it.

By default, stdin, stdout and stderr are inherited from the parent.

## Errors

This method returns an [`io::Error`](../../../core/io/error-struct/error-struct.md) if the child process could not be
spawned. Common reasons include:

* the program could not be found (for example, it does not exist, or,
  when given a bare name, it is not present in the `PATH`);
* the current process does not have permission to execute the program
  (for example, the file is not marked executable, or execution is
  denied by a security policy such as `seccomp`);
* the operating system could not create the new process because of
  resource exhaustion (for example, a limit on the number of processes
  was reached).

An error is only returned for failures that occur while the child is
being spawned. Once the child has started successfully, anything that
happens to it afterwards - including being terminated by a signal - is
reported through its [`ExitStatus`](../exit-status-struct/exit-status-struct.md) rather than as an error from the
spawning method.

## Examples

```rust,no_run
use std::process::Command;

Command::new("ls")
    .spawn()
    .expect("ls command should start");
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1095).
