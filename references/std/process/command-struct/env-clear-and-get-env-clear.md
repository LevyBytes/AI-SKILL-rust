# `Command`: `env_clear` and `get_env_clear`

## `env_clear`

```rust
pub fn env_clear(&mut self) -> &mut Command
```

`impl Command`. Stable since 1.0.0.

Clears all explicitly set environment variables and prevents inheriting any parent process
environment variables.

This method will remove all explicitly added environment variables set via [`Command::env`](env-and-envs.md#env)
or [`Command::envs`](env-and-envs.md#envs). In addition, it will prevent the spawned child process from inheriting
any environment variable from its parent process.

After calling [`Command::env_clear`](#env_clear), the iterator from [`Command::get_envs`](get-envs-and-get-resolved-envs.md#get_envs) will be
empty.

You can use [`Command::env_remove`](env-remove.md) to clear a single mapping.

### Examples

The behavior of `sort` is affected by `LANG` and `LC_*` environment variables.
Clearing the environment makes `sort`'s behavior independent of the parent processes' language.

```rust,no_run
use std::process::Command;

Command::new("sort")
    .arg("file.txt")
    .env_clear()
    .spawn()?;
# std::io::Result::Ok(())
```

## `get_env_clear`

```rust
#[must_use]
pub fn get_env_clear(&self) -> bool
```

`impl Command`. Nightly-only: `command_resolved_envs`.

Returns whether the environment will be cleared for the child process.

This returns `true` if [`Command::env_clear`](#env_clear) was called, and `false` otherwise.
When `true`, the child process will not inherit any environment variables from
its parent process.

### Examples

```rust
#![feature(command_resolved_envs)]
use std::process::Command;

let mut cmd = Command::new("ls");
assert_eq!(cmd.get_env_clear(), false);

cmd.env_clear();
assert_eq!(cmd.get_env_clear(), true);
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L947).
