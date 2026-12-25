# `File`: `try_clone`

```rust
pub fn try_clone(&self) -> Result<File>
```

`impl File`. Stable since 1.9.0.

Creates a new `File` instance that shares the same underlying file handle
as the existing `File` instance. Reads, writes, and seeks will affect
both `File` instances simultaneously.

## Examples

Creates two handles for a file named `foo.txt`:

```rust,no_run
use std::fs::File;

fn main() -> std::io::Result<()> {
    let mut file = File::open("foo.txt")?;
    let file_copy = file.try_clone()?;
    Ok(())
}
```

Assuming there’s a file named `foo.txt` with contents `abcdef\n`, create
two handles, seek one of them, and read the remaining bytes from the
other handle:

```rust,no_run
use std::fs::File;
use std::io::SeekFrom;
use std::io::prelude::*;

fn main() -> std::io::Result<()> {
    let mut file = File::open("foo.txt")?;
    let mut file_copy = file.try_clone()?;

    file.seek(SeekFrom::Start(3))?;

    let mut contents = vec![];
    file_copy.read_to_end(&mut contents)?;
    assert_eq!(contents, b"def\n");
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1186).
