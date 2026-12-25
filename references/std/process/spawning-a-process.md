# `std::process` module: spawning a process

## `std::process` module

Module `std::process`.

Stable since 1.0.0.

A module for working with processes.

This module is mostly concerned with spawning and interacting with child
processes, but it also provides [`abort`](abort-function.md) and [`exit`](exit-function.md) for terminating the
current process.

## Spawning a process

The [`Command`](command-struct/command-struct.md) struct is used to configure and spawn processes:

```rust,no_run
use std::process::Command;

let output = Command::new("echo")
    .arg("Hello world")
    .output()
    .expect("echo command should execute successfully");

assert_eq!(b"Hello world\n", output.stdout.as_slice());
```

Several methods on [`Command`](command-struct/command-struct.md), such as [`spawn`](command-struct/spawn.md) or [`output`](command-struct/output.md), can be used
to spawn a process. In particular, [`output`](command-struct/output.md) spawns the child process and
waits until the process terminates, while [`spawn`](command-struct/spawn.md) will return a [`Child`](child-struct/child-struct.md)
that represents the spawned child process.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs).
