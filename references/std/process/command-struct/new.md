# `Command`: `new`

```rust
pub fn new<S: AsRef<OsStr>>(program: S) -> Command
```

`impl Command`. Stable since 1.0.0.

Constructs a new `Command` for launching the program at
path `program`, with the following default configuration:

* No arguments to the program
* Inherit the current process's environment
* Inherit the current process's working directory
* Inherit stdin/stdout/stderr for [`spawn`](spawn.md) or [`status`](status.md), but create pipes for [`output`](output.md)

Builder methods are provided to change these defaults and
otherwise configure the process.

If `program` is not an absolute path, the `PATH` environment variable
will be searched in an OS-defined way.

## Platform-specific behavior

The details below describe the current behavior, but these details
may change in future versions of Rust.

On Unix, the `PATH` searched comes from the child's environment:

- If the environment is unmodified, the child inherits the parent's
  `PATH` and that is what is searched.
- If `PATH` is explicitly set via [`env`](env-and-envs.md#env), that new value is searched.
- If [`env_clear`](env-clear-and-get-env-clear.md#env_clear) or [`env_remove`](env-remove.md) removes `PATH` without a
  replacement, `execvp` falls back to an OS-defined default (typically
  `/bin:/usr/bin`), **not** the parent's `PATH`. This may fail to find
  programs that rely on the parent's `PATH`.

To avoid surprises, use an absolute path or explicitly set `PATH` on
the `Command` when modifying the child's environment.

On Windows, Rust resolves the executable path before spawning, rather
than passing the name to `CreateProcessW` for resolution. When
`program` is not an absolute path, the following locations are searched
in order:

1. The child's `PATH`, if explicitly set via [`env`](env-and-envs.md#env).
2. The directory of the current executable.
3. The system directory (`GetSystemDirectoryW`).
4. The Windows directory (`GetWindowsDirectoryW`).
5. The parent process's `PATH`.

Note: when `PATH` is cleared via [`env_clear`](env-clear-and-get-env-clear.md#env_clear) or [`env_remove`](env-remove.md) on
Windows, step 1 is skipped but the parent process's `PATH` is still
searched at step 5, unlike on Unix.

For executable files, the `.exe` extension may be omitted. Files with
other extensions must include the extension, otherwise they will not be
found. Note that this behavior has some known limitations
(see issue #37519).

## Examples

```rust,no_run
use std::process::Command;

Command::new("sh")
    .spawn()
    .expect("sh command should start");
```

## Caveats

`Command::new` is only intended to accept the path of the program. If you pass a program
path along with arguments like `Command::new("ls -l").spawn()`, it will try to search for
`ls -l` literally. The arguments need to be passed separately, such as via [`arg`](arg.md) or
[`args`](args.md).

```rust,no_run
use std::process::Command;

Command::new("ls")
    .arg("-l") // arg passed separately
    .spawn()
    .expect("ls command should start");
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L686).
