# `std::process::Command` struct

`std::process::Command`.

```rust
pub struct Command { /* private fields */ }
```

Stable since 1.0.0.

A process builder, providing fine-grained control
over how a new process should be spawned.

A default configuration can be
generated using `Command::new(program)`, where `program` gives a path to the
program to be executed. Additional builder methods allow the configuration
to be changed (for example, by adding arguments) prior to spawning:

```rust
# if cfg!(not(all(target_vendor = "apple", not(target_os = "macos")))) {
use std::process::Command;

let output = if cfg!(target_os = "windows") {
    Command::new("cmd")
        .args(["/C", "echo hello"])
        .output()
        .expect("process should execute successfully")
} else {
    Command::new("sh")
        .arg("-c")
        .arg("echo hello")
        .output()
        .expect("process should execute successfully")
};

let hello = output.stdout;
# }
```

`Command` can be reused to spawn multiple processes. The builder methods
change the command without needing to immediately spawn the process.

```rust,no_run
use std::process::Command;

let mut echo_hello = Command::new("sh");
echo_hello.arg("-c").arg("echo hello");
let hello_1 = echo_hello.output().expect("process should execute successfully");
let hello_2 = echo_hello.output().expect("process should execute successfully");
```

Similarly, you can call builder methods after spawning a process and then
spawn a new process with the modified settings.

```rust,no_run
use std::process::Command;

let mut list_dir = Command::new("ls");

// Execute `ls` in the current directory of the program.
list_dir.status().expect("process should execute successfully");

println!();

// Change `ls` to execute in the root directory.
list_dir.current_dir("/");

// And then execute `ls` again but in the root directory.
list_dir.status().expect("process should execute successfully");
```

## Trait implementations

```rust
impl CommandExt for Command
impl Debug for Command
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L592).
