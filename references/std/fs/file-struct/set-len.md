# `File`: `set_len`

```rust
pub fn set_len(&self, size: u64) -> Result<()>
```

`impl File`. Stable since 1.0.0.

Truncates or extends the underlying file, updating the size of
this file to become `size`.

If the `size` is less than the current file's size, then the file will
be shrunk. If it is greater than the current file's size, then the file
will be extended to `size` and have all of the intermediate data filled
in with 0s.

The file's cursor isn't changed. In particular, if the cursor was at the
end and the file is shrunk using this operation, the cursor will now be
past the end.

## Errors

This function will return an error if the file is not opened for writing.
Also, [`std::io::ErrorKind::InvalidInput`](../../../core/io/error-kind-enum/error-kind-enum.md)
will be returned if the desired length would cause an overflow due to
the implementation specifics.

## Examples

```rust,no_run
use std::fs::File;

fn main() -> std::io::Result<()> {
    let mut f = File::create("foo.txt")?;
    f.set_len(10)?;
    Ok(())
}
```

Note that this method alters the content of the underlying file, even
though it takes `&self` rather than `&mut self`.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1124).
