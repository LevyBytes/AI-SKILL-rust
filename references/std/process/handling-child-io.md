# `std::process` module: handling a child's input and output

## Handling I/O

The [`stdout`](command-struct/stdin-stdout-and-stderr.md#stdout), [`stdin`](command-struct/stdin-stdout-and-stderr.md#stdin), and [`stderr`](command-struct/stdin-stdout-and-stderr.md#stderr) of a child process can be
configured by passing an [`Stdio`](stdio-struct/stdio-struct.md) to the corresponding method on
[`Command`](command-struct/command-struct.md). Once spawned, they can be accessed from the [`Child`](child-struct/child-struct.md). For
example, piping output from one command into another command can be done
like so:

```rust,no_run
use std::process::{Command, Stdio};

// stdout must be configured with `Stdio::piped` in order to use
// `echo_child.stdout`
let echo_child = Command::new("echo")
    .arg("Oh no, a tpyo!")
    .stdout(Stdio::piped())
    .spawn()
    .expect("echo command should start");

// Note that `echo_child` is moved here, but we won't be needing
// `echo_child` anymore
let echo_out = echo_child.stdout.expect("child stdout should open");

let mut sed_child = Command::new("sed")
    .arg("s/tpyo/typo/")
    .stdin(Stdio::from(echo_out))
    .stdout(Stdio::piped())
    .spawn()
    .expect("sed command should start");

let output = sed_child.wait_with_output().expect("wait_with_output on sed should succeed");
assert_eq!(b"Oh no, a typo!\n", output.stdout.as_slice());
```

Note that [`ChildStderr`](child-stderr-struct.md) and [`ChildStdout`](child-stdout-struct.md) implement [`Read`](../../alloc/io/read-trait/read-trait.md) and
[`ChildStdin`](child-stdin-struct.md) implements [`Write`](../../core/io/write-trait/write-trait.md):

```rust,no_run
use std::process::{Command, Stdio};
use std::io::Write;

let mut child = Command::new("/bin/cat")
    .stdin(Stdio::piped())
    .stdout(Stdio::piped())
    .spawn()
    .expect("child should start");

// If the child process fills its stdout buffer, it may end up
// waiting until the parent reads the stdout, and not be able to
// read stdin in the meantime, causing a deadlock.
// Writing from another thread ensures that stdout is being read
// at the same time, avoiding the problem.
let mut stdin = child.stdin.take().expect("stdin should be able to be retrieved");
std::thread::spawn(move || {
    stdin.write_all(b"test").expect("writing to stdin should succeed");
});

let output = child
    .wait_with_output()
    .expect("wait_with_output on child should succeed");

assert_eq!(b"test", output.stdout.as_slice());
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs).
