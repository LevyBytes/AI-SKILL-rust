# `Command`: `get_program` and `get_args`

## `get_program`

```rust
#[must_use]
pub fn get_program(&self) -> &OsStr
```

`impl Command`. Stable since 1.57.0.

Returns the path to the program that was given to [`Command::new`](new.md).

### Examples

```rust
use std::process::Command;

let cmd = Command::new("echo");
assert_eq!(cmd.get_program(), "echo");
```

## `get_args`

```rust
pub fn get_args(&self) -> CommandArgs<'_>
```

`impl Command`. Stable since 1.57.0.

Returns an iterator of the arguments that will be passed to the program.

This does not include the path to the program as the first argument;
it only includes the arguments specified with [`Command::arg`](arg.md) and
[`Command::args`](args.md).

### Examples

```rust
use std::ffi::OsStr;
use std::process::Command;

let mut cmd = Command::new("echo");
cmd.arg("first").arg("second");
let args: Vec<&OsStr> = cmd.get_args().collect();
assert_eq!(args, &["first", "second"]);
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1195).
