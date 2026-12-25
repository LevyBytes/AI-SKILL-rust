# `Command`: `current_dir` and `get_current_dir`

## `current_dir`

```rust
pub fn current_dir<P: AsRef<Path>>(&mut self, dir: P) -> &mut Command
```

`impl Command`. Stable since 1.0.0.

Sets the working directory for the child process.

### Platform-specific behavior

If the program path is relative (e.g., `"./script.sh"`), it's ambiguous
whether it should be interpreted relative to the parent's working
directory or relative to `current_dir`. The behavior in this case is
platform specific and unstable, and it's recommended to use
[`canonicalize`](../../fs/canonicalize-function.md) to get an absolute program path instead.

### Examples

```rust,no_run
use std::process::Command;

Command::new("ls")
    .current_dir("/bin")
    .spawn()
    .expect("ls command should start");
```

## `get_current_dir`

```rust
#[must_use]
pub fn get_current_dir(&self) -> Option<&Path>
```

`impl Command`. Stable since 1.57.0.

Returns the working directory for the child process.

This returns [`None`](../../../core/option/option-enum/option-enum.md) if the working directory will not be changed.

### Examples

```rust
use std::path::Path;
use std::process::Command;

let mut cmd = Command::new("ls");
assert_eq!(cmd.get_current_dir(), None);
cmd.current_dir("/bin");
assert_eq!(cmd.get_current_dir(), Some(Path::new("/bin")));
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L975).
