# `Child`: `wait` and `try_wait`

## `wait`

```rust
pub fn wait(&mut self) -> Result<ExitStatus>
```

`impl Child`. Stable since 1.0.0.

Waits for the child to exit completely, returning the status that it
exited with. This function will continue to have the same return value
after it has been called at least once.

The stdin handle to the child process, if any, will be closed
before waiting. This helps avoid deadlock: it ensures that the
child does not block waiting for input from the parent, while
the parent waits for the child to exit.

### Examples

```rust,no_run
use std::process::Command;

let mut command = Command::new("ls");
if let Ok(mut child) = command.spawn() {
    child.wait().expect("child should be running");
    println!("Child has finished its execution!");
} else {
    println!("ls command didn't start");
}
```

## `try_wait`

```rust
pub fn try_wait(&mut self) -> Result<Option<ExitStatus>>
```

`impl Child`. Stable since 1.18.0.

Attempts to collect the exit status of the child if it has already
exited.

This function will not block the calling thread and will only
check to see if the child process has exited or not. If the child has
exited then on Unix the process ID is reaped. This function is
guaranteed to repeatedly return a successful exit status so long as the
child has already exited.

If the child has exited, then `Ok(Some(status))` is returned. If the
exit status is not available at this time then `Ok(None)` is returned.
If an error occurs, then that error is returned.

Note that unlike `wait`, this function will not attempt to drop stdin.

### Examples

```rust,no_run
use std::process::Command;

let mut child = Command::new("ls").spawn()?;

match child.try_wait() {
    Ok(Some(status)) => println!("exited with: {status}"),
    Ok(None) => {
        println!("status not ready yet, let's really wait");
        let res = child.wait();
        println!("result: {res:?}");
    }
    Err(e) => println!("error attempting to wait: {e}"),
}
# std::io::Result::Ok(())
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2396).
