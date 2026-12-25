# `std::env`: `current_dir` and `set_current_dir`

## `current_dir`

```rust
pub fn current_dir() -> Result<PathBuf>
```

`std::env::current_dir`. Stable since 1.0.0.

Returns the current working directory as a [`PathBuf`](../path/path-buf-struct/path-buf-struct.md).

### Platform-specific behavior

This function [currently](../io/platform-specific-behavior.md#platform-specific-behavior) corresponds to the `getcwd` function on Unix
and the `GetCurrentDirectoryW` function on Windows.

### Errors

Returns an [`Err`](../../core/result/result-enum/result-enum.md) if the current working directory value is invalid.
Possible cases:

* Current directory does not exist.
* There are insufficient permissions to access the current directory.

### Examples

```rust
use std::env;

fn main() -> std::io::Result<()> {
    let path = env::current_dir()?;
    println!("The current directory is {}", path.display());
    Ok(())
}
```

## `set_current_dir`

```rust
pub fn set_current_dir<P: AsRef<Path>>(path: P) -> Result<()>
```

`std::env::set_current_dir`. Stable since 1.0.0.

Changes the current working directory to the specified path.

### Platform-specific behavior

This function [currently](../io/platform-specific-behavior.md#platform-specific-behavior) corresponds to the `chdir` function on Unix
and the `SetCurrentDirectoryW` function on Windows.

Returns an [`Err`](../../core/result/result-enum/result-enum.md) if the operation fails.

### Examples

```rust
use std::env;
use std::path::Path;

let root = Path::new("/");
assert!(env::set_current_dir(&root).is_ok());
println!("Successfully changed working directory to {}!", root.display());
```

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L53).
