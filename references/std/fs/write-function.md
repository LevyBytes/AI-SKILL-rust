# `std::fs::write` function

```rust
pub fn write<P: AsRef<Path>, C: AsRef<[u8]>>(path: P, contents: C) -> Result<()>
```

`std::fs::write`. Stable since 1.26.0.

Writes a slice as the entire contents of a file.

This function will create a file if it does not exist,
and will entirely replace its contents if it does.

Depending on the platform, this function may fail if the
full directory path does not exist.

This is a convenience function for using [`File::create`](file-struct/create-and-create-buffered.md#create) and [`write_all`](../../core/io/write-trait/write-all.md)
with fewer imports.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    fs::write("foo.txt", b"Lorem ipsum")?;
    fs::write("bar.txt", "dolor sit")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L427).
