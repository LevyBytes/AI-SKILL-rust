# `std::fs`: `read` and `read_to_string`

## `read`

```rust
pub fn read<P: AsRef<Path>>(path: P) -> Result<Vec<u8>>
```

`std::fs::read`. Stable since 1.26.0.

Reads the entire contents of a file into a bytes vector.

This is a convenience function for using [`File::open`](file-struct/open-and-open-buffered.md#open) and [`read_to_end`](../../alloc/io/read-trait/read-to-end.md)
with fewer imports and without an intermediate variable.

### Errors

This function will return an error if `path` does not already exist.
Other errors may also be returned according to [`OpenOptions::open`](open-options-struct/open.md).

While reading from the file, this function handles [`io::ErrorKind::Interrupted`](../../core/io/error-kind-enum/error-kind-enum.md)
with automatic retries. See [io::Read](../../alloc/io/read-trait/read-trait.md) documentation for details.

### Examples

```rust,no_run
use std::fs;

fn main() -> Result<(), Box<dyn std::error::Error + 'static>> {
    let data: Vec<u8> = fs::read("image.jpg")?;
    assert_eq!(data[0..3], [0xFF, 0xD8, 0xFF]);
    Ok(())
}
```

## `read_to_string`

```rust
pub fn read_to_string<P: AsRef<Path>>(path: P) -> Result<String>
```

`std::fs::read_to_string`. Stable since 1.26.0.

Reads the entire contents of a file into a string.

This is a convenience function for using [`File::open`](file-struct/open-and-open-buffered.md#open) and [`read_to_string`](../../alloc/io/read-trait/read-to-string.md)
with fewer imports and without an intermediate variable.

### Errors

This function will return an error if `path` does not already exist.
Other errors may also be returned according to [`OpenOptions::open`](open-options-struct/open.md).

If the contents of the file are not valid UTF-8, then an error will also be
returned.

While reading from the file, this function handles [`io::ErrorKind::Interrupted`](../../core/io/error-kind-enum/error-kind-enum.md)
with automatic retries. See [io::Read](../../alloc/io/read-trait/read-trait.md) documentation for details.

### Examples

```rust,no_run
use std::fs;
use std::error::Error;

fn main() -> Result<(), Box<dyn Error>> {
    let message: String = fs::read_to_string("message.txt")?;
    println!("{}", message);
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L346).
