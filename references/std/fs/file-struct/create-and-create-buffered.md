# `File`: `create` and `create_buffered`

## `create`

```rust
pub fn create<P: AsRef<Path>>(path: P) -> Result<File>
```

`impl File`. Stable since 1.0.0.

Opens a file in write-only mode.

This function will create a file if it does not exist,
and will truncate it if it does.

Depending on the platform, this function may fail if the
full directory path does not exist.
See the [`OpenOptions::open`](../open-options-struct/open.md) function for more details.

See also [`std::fs::write()`](../write-function.md) for a simple function to
create a file with some given data.

### Examples

```rust,no_run
use std::fs::File;
use std::io::Write;

fn main() -> std::io::Result<()> {
    let mut f = File::create("foo.txt")?;
    f.write_all(&1234_u32.to_be_bytes())?;
    Ok(())
}
```

## `create_buffered`

```rust
pub fn create_buffered<P: AsRef<Path>>(path: P) -> Result<BufWriter<File>>
```

`impl File`. Nightly-only: `file_buffered`.

Opens a file in write-only mode with buffering.

This function will create a file if it does not exist,
and will truncate it if it does.

Depending on the platform, this function may fail if the
full directory path does not exist.

See the [`OpenOptions::open`](../open-options-struct/open.md) method and the
[`BufWriter`](../../../alloc/io/buf-writer-struct/buf-writer-struct.md) type for more details.

See also [`std::fs::write()`](../write-function.md) for a simple function to
create a file with some given data.

### Examples

```rust,no_run
#![feature(file_buffered)]
use std::fs::File;
use std::io::Write;

fn main() -> std::io::Result<()> {
    let mut f = File::create_buffered("foo.txt")?;
    assert!(f.capacity() > 0);
    for i in 0..100 {
        writeln!(&mut f, "{i}")?;
    }
    f.flush()?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L643).
