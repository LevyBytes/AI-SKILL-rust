# `std::env`: `split_paths` and the `SplitPaths` iterator

## `split_paths`

```rust
pub fn split_paths<T: AsRef<OsStr> + ?Sized>(unparsed: &T) -> SplitPaths<'_>
```

`std::env::split_paths`. Stable since 1.0.0.

Parses input according to platform conventions for the `PATH`
environment variable.

Returns an iterator over the paths contained in `unparsed`. The iterator
element type is [`PathBuf`](../path/path-buf-struct/path-buf-struct.md).

On most Unix platforms, the separator is `:` and on Windows it is `;`. This
also performs unquoting on Windows.

[`join_paths`](join-paths-function-and-error.md#join_paths) can be used to recombine elements.

### Panics

This will panic on systems where there is no delimited `PATH` variable,
such as UEFI.

### Examples

```rust
use std::env;

let key = "PATH";
match env::var_os(key) {
    Some(paths) => {
        for path in env::split_paths(&paths) {
            println!("'{}'", path.display());
        }
    }
    None => println!("{key} is not defined in the environment.")
}
```

## `SplitPaths` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct SplitPaths<'a> { /* private fields */ }
```

`std::env::SplitPaths`. Stable since 1.0.0.

An iterator that splits an environment variable into paths according to
platform-specific conventions.

The iterator element type is [`PathBuf`](../path/path-buf-struct/path-buf-struct.md).

This structure is created by [`env::split_paths()`](#split_paths). See its
documentation for more.

### Trait implementations

```rust
impl<'a> Iterator for SplitPaths<'a>
impl Debug for SplitPaths<'_>
```

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L483).
