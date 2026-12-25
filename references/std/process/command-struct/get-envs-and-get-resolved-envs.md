# `Command`: `get_envs` and `get_resolved_envs`

## `get_envs`

```rust
pub fn get_envs(&self) -> CommandEnvs<'_>
```

`impl Command`. Stable since 1.57.0.

Returns an iterator of the environment variables explicitly set for the child process.

Environment variables explicitly set using [`Command::env`](env-and-envs.md#env), [`Command::envs`](env-and-envs.md#envs), and
[`Command::env_remove`](env-remove.md) can be retrieved with this method.

Note that this output does not include environment variables inherited from the parent
process. To see the full list of environment variables, including those inherited from the
parent process, use [`Command::get_resolved_envs`](#get_resolved_envs).

Each element is a tuple key/value pair `(&OsStr, Option<&OsStr>)`. A [`None`](../../../core/option/option-enum/option-enum.md) value
indicates its key was explicitly removed via [`Command::env_remove`](env-remove.md). The associated key for
the [`None`](../../../core/option/option-enum/option-enum.md) value will no longer inherit from its parent process.

An empty iterator can indicate that no explicit mappings were added or that
[`Command::env_clear`](env-clear-and-get-env-clear.md#env_clear) was called. After calling [`Command::env_clear`](env-clear-and-get-env-clear.md#env_clear), the child process
will not inherit any environment variables from its parent process.

### Examples

```rust
use std::ffi::OsStr;
use std::process::Command;

let mut cmd = Command::new("ls");
cmd.env("TERM", "dumb").env_remove("TZ");
let envs: Vec<(&OsStr, Option<&OsStr>)> = cmd.get_envs().collect();
assert_eq!(envs, &[
    (OsStr::new("TERM"), Some(OsStr::new("dumb"))),
    (OsStr::new("TZ"), None)
]);
```

## `get_resolved_envs`

```rust
pub fn get_resolved_envs(&self) -> CommandResolvedEnvs
```

`impl Command`. Nightly-only: `command_resolved_envs`.

Returns an iterator of the environment variables that will be set when the process is spawned.

This returns the environment as it would be if the command were executed at the time of calling
this method. The returned environment includes:

- All inherited environment variables from the parent process (unless [`Command::env_clear`](env-clear-and-get-env-clear.md#env_clear) was called)
- All environment variables explicitly set via [`Command::env`](env-and-envs.md#env) or [`Command::envs`](env-and-envs.md#envs)
- Excluding any environment variables removed via [`Command::env_remove`](env-remove.md)

Note that the returned environment is a snapshot at the time this method is called and will not
reflect any subsequent changes to the `Command` or the parent process's environment. Additionally,
it will not reflect changes made in a `pre_exec` hook (on Unix platforms).

Each element is a tuple `(OsString, OsString)` representing an environment variable key and value.

### Examples

```rust
#![feature(command_resolved_envs)]
use std::process::Command;
use std::ffi::{OsString, OsStr};
use std::env;
use std::collections::HashMap;

let mut cmd = Command::new("ls");
cmd.env("TZ", "UTC");
unsafe { env::set_var("EDITOR", "vim"); }

let resolved: HashMap<OsString, OsString> = cmd.get_resolved_envs().collect();
assert_eq!(resolved.get(OsStr::new("TZ")), Some(&OsString::from("UTC")));
assert_eq!(resolved.get(OsStr::new("EDITOR")), Some(&OsString::from("vim")));
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1253).
