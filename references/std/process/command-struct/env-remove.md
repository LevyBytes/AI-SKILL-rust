# `Command`: `env_remove`

```rust
pub fn env_remove<K: AsRef<OsStr>>(&mut self, key: K) -> &mut Command
```

`impl Command`. Stable since 1.0.0.

Removes an explicitly set environment variable and prevents inheriting it from a parent
process.

This method will remove the explicit value of an environment variable set via
[`Command::env`](env-and-envs.md#env) or [`Command::envs`](env-and-envs.md#envs). In addition, it will prevent the spawned child
process from inheriting that environment variable from its parent process.

After calling `Command::env_remove`, the value associated with its key from
[`Command::get_envs`](get-envs-and-get-resolved-envs.md#get_envs) will be [`None`](../../../core/option/option-enum/option-enum.md).

To clear all explicitly set environment variables and disable all environment variable
inheritance, you can use [`Command::env_clear`](env-clear-and-get-env-clear.md#env_clear).

## Examples

Prevent any inherited `GIT_DIR` variable from changing the target of the `git` command,
while allowing all other variables, like `GIT_AUTHOR_NAME`.

```rust,no_run
use std::process::Command;

Command::new("git")
    .arg("commit")
    .env_remove("GIT_DIR")
    .spawn()?;
# std::io::Result::Ok(())
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L915).
