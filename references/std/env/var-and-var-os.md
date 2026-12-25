# `std::env`: `var` and `var_os`

## `var`

```rust
pub fn var<K: AsRef<OsStr>>(key: K) -> Result<String, VarError>
```

`std::env::var`. Stable since 1.0.0.

Fetches the environment variable `key` from the current process.

### Errors

Returns [`VarError::NotPresent`](var-error-enum.md) if:

- The variable is not set.
- The variable's name contains an equal sign or NUL (`'='` or `'\0'`).

Returns [`VarError::NotUnicode`](var-error-enum.md) if the variable's value is not valid
Unicode. If this is not desired, consider using [`var_os`](#var_os).

Use [`env!`](../../core/macros/env-and-option-env.md) or [`option_env!`](../../core/macros/env-and-option-env.md) instead if you want to check environment
variables at compile time.

### Examples

```rust
use std::env;

let key = "HOME";
match env::var(key) {
    Ok(val) => println!("{key}: {val:?}"),
    Err(e) => println!("couldn't interpret {key}: {e}"),
}
```

## `var_os`

```rust
#[must_use]
pub fn var_os<K: AsRef<OsStr>>(key: K) -> Option<OsString>
```

`std::env::var_os`. Stable since 1.0.0.

Fetches the environment variable `key` from the current process, returning
[`None`](../../core/option/option-enum/option-enum.md) if the variable isn't set or if there is another error.

It may return `None` if the environment variable's name contains
the equal sign character (`=`) or the NUL character.

Note that this function will not check if the environment variable
is valid Unicode. If you want to have an error on invalid UTF-8,
use the [`var`](#var) function instead.

### Examples

```rust
use std::env;

let key = "HOME";
match env::var_os(key) {
    Some(val) => println!("{key}: {val:?}"),
    None => println!("{key} is not defined in the environment.")
}
```

If expecting a delimited variable (such as `PATH`), [`split_paths`](split-paths-function-and-iterator.md#split_paths)
can be used to separate items.

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L228).
