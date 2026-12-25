# `std::env`: `join_paths` and `JoinPathsError`

## `join_paths`

```rust
pub fn join_paths<I, T>(paths: I) -> Result<OsString, JoinPathsError>
where
    I: IntoIterator<Item = T>,
    T: AsRef<OsStr>,
```

`std::env::join_paths`. Stable since 1.0.0.

Joins a collection of [`Path`](../path/path-struct/path-struct.md)s appropriately for the `PATH`
environment variable.

### Errors

Returns an [`Err`](../../core/result/result-enum/result-enum.md) (containing an error message) if one of the input
[`Path`](../path/path-struct/path-struct.md)s contains an invalid character for constructing the `PATH`
variable (a double quote on Windows or a colon on Unix or semicolon on
UEFI), or if the system does not have a `PATH`-like variable (e.g. WASI).

### Examples

Joining paths on a Unix-like platform:

```rust
use std::env;
use std::ffi::OsString;
use std::path::Path;

fn main() -> Result<(), env::JoinPathsError> {
# if cfg!(unix) {
    let paths = [Path::new("/bin"), Path::new("/usr/bin")];
    let path_os_string = env::join_paths(paths.iter())?;
    assert_eq!(path_os_string, OsString::from("/bin:/usr/bin"));
# }
    Ok(())
}
```

Joining a path containing a colon on a Unix-like platform results in an
error:

```rust
# if cfg!(unix) {
use std::env;
use std::path::Path;

let paths = [Path::new("/bin"), Path::new("/usr/bi:n")];
assert!(env::join_paths(paths.iter()).is_err());
# }
```

Using `env::join_paths()` with [`env::split_paths()`](split-paths-function-and-iterator.md#split_paths) to append an item to
the `PATH` environment variable:

```rust
use std::env;
use std::path::PathBuf;

fn main() -> Result<(), env::JoinPathsError> {
    if let Some(path) = env::var_os("PATH") {
        let mut paths = env::split_paths(&path).collect::<Vec<_>>();
        paths.push(PathBuf::from("/home/xyz/bin"));
        let new_path = env::join_paths(paths)?;
        unsafe { env::set_var("PATH", &new_path); }
    }

    Ok(())
}
```

## `JoinPathsError` struct

```rust
pub struct JoinPathsError { /* private fields */ }
```

`std::env::JoinPathsError`. Stable since 1.0.0.

The error type for operations on the `PATH` variable. Possibly returned from
[`env::join_paths()`](#join_paths).

### Trait implementations

```rust
impl Debug for JoinPathsError
impl Display for JoinPathsError
impl Error for JoinPathsError
```

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L578).
