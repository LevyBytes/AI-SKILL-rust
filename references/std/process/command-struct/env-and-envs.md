# `Command`: `env` and `envs`

## `env`

```rust
pub fn env<K, V>(&mut self, key: K, val: V) -> &mut Command
where
    K: AsRef<OsStr>,
    V: AsRef<OsStr>,
```

`impl Command`. Stable since 1.0.0.

Inserts or updates an explicit environment variable mapping.

This method allows you to add an environment variable mapping to the spawned process or
overwrite a previously set value. You can use [`Command::envs`](#envs) to set multiple environment
variables simultaneously.

Child processes will inherit environment variables from their parent process by default.
Environment variables explicitly set using [`Command::env`](#env) take precedence over inherited
variables. You can disable environment variable inheritance entirely using
[`Command::env_clear`](env-clear-and-get-env-clear.md#env_clear) or for a single key using [`Command::env_remove`](env-remove.md).

Note that environment variable names are case-insensitive (but
case-preserving) on Windows and case-sensitive on all other platforms.

### Examples

```rust,no_run
use std::process::Command;

Command::new("ls")
    .env("PATH", "/bin")
    .spawn()
    .expect("ls command should start");
```

## `envs`

```rust
pub fn envs<I, K, V>(&mut self, vars: I) -> &mut Command
where
    I: IntoIterator<Item = (K, V)>,
    K: AsRef<OsStr>,
    V: AsRef<OsStr>,
```

`impl Command`. Stable since 1.19.0.

Inserts or updates multiple explicit environment variable mappings.

This method allows you to add multiple environment variable mappings to the spawned process
or overwrite previously set values. You can use [`Command::env`](#env) to set a single environment
variable.

Child processes will inherit environment variables from their parent process by default.
Environment variables explicitly set using [`Command::envs`](#envs) take precedence over inherited
variables. You can disable environment variable inheritance entirely using
[`Command::env_clear`](env-clear-and-get-env-clear.md#env_clear) or for a single key using [`Command::env_remove`](env-remove.md).

Note that environment variable names are case-insensitive (but case-preserving) on Windows
and case-sensitive on all other platforms.

### Examples

```rust,no_run
use std::process::{Command, Stdio};
use std::env;
use std::collections::HashMap;

let filtered_env : HashMap<String, String> =
    env::vars().filter(|&(ref k, _)|
        k == "TERM" || k == "TZ" || k == "LANG" || k == "PATH"
    ).collect();

Command::new("printenv")
    .stdin(Stdio::null())
    .stdout(Stdio::inherit())
    .env_clear()
    .envs(&filtered_env)
    .spawn()
    .expect("printenv command should start");
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L831).
