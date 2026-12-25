# `Command`: `stdin`, `stdout` and `stderr`

## `stdin`

```rust
pub fn stdin<T: Into<Stdio>>(&mut self, cfg: T) -> &mut Command
```

`impl Command`. Stable since 1.0.0.

Configuration for the child process's standard input (stdin) handle.

Defaults to [`inherit`](../stdio-struct/inherit.md) when used with [`spawn`](spawn.md) or [`status`](status.md), and
defaults to [`piped`](../stdio-struct/piped.md) when used with [`output`](output.md).

### Examples

```rust,no_run
use std::process::{Command, Stdio};

Command::new("ls")
    .stdin(Stdio::null())
    .spawn()
    .expect("ls command should start");
```

## `stdout`

```rust
pub fn stdout<T: Into<Stdio>>(&mut self, cfg: T) -> &mut Command
```

`impl Command`. Stable since 1.0.0.

Configuration for the child process's standard output (stdout) handle.

Defaults to [`inherit`](../stdio-struct/inherit.md) when used with [`spawn`](spawn.md) or [`status`](status.md), and
defaults to [`piped`](../stdio-struct/piped.md) when used with [`output`](output.md).

### Examples

```rust,no_run
use std::process::{Command, Stdio};

Command::new("ls")
    .stdout(Stdio::null())
    .spawn()
    .expect("ls command should start");
```

## `stderr`

```rust
pub fn stderr<T: Into<Stdio>>(&mut self, cfg: T) -> &mut Command
```

`impl Command`. Stable since 1.0.0.

Configuration for the child process's standard error (stderr) handle.

Defaults to [`inherit`](../stdio-struct/inherit.md) when used with [`spawn`](spawn.md) or [`status`](status.md), and
defaults to [`piped`](../stdio-struct/piped.md) when used with [`output`](output.md).

### Examples

```rust,no_run
use std::process::{Command, Stdio};

Command::new("ls")
    .stderr(Stdio::null())
    .spawn()
    .expect("ls command should start");
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1002).
