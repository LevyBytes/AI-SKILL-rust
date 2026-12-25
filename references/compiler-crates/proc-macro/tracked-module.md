# `proc_macro::tracked`: `env_var` and `path`

## `tracked` module

Module `proc_macro::tracked`. Nightly-only: `proc_macro_tracked_path`.

Functionality for adding environment state to the build dependency info.

## `env_var`

```rust
pub fn env_var<K: AsRef<OsStr> + AsRef<str>>(key: K) -> Result<String, VarError>
```

`proc_macro::tracked::env_var`. Nightly-only: `proc_macro_tracked_env`.

Retrieve an environment variable and add it to build dependency info.
The build system executing the compiler will know that the variable was accessed during
compilation, and will be able to rerun the build when the value of that variable changes.
Besides the dependency tracking this function should be equivalent to `env::var` from the
standard library, except that the argument must be UTF-8.

## `path`

```rust
pub fn path<P: AsRef<Path>>(path: P)
```

`proc_macro::tracked::path`. Nightly-only: `proc_macro_tracked_path`.

Track a file or directory explicitly.

Commonly used for tracking asset preprocessing.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1898).
