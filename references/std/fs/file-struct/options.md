# `File`: `options`

```rust
#[must_use]
pub fn options() -> OpenOptions
```

`impl File`. Stable since 1.58.0.

Returns a new OpenOptions object.

This function returns a new OpenOptions object that you can use to
open or create a file with specific options if `open()` or `create()`
are not appropriate.

It is equivalent to `OpenOptions::new()`, but allows you to write more
readable code. Instead of
`OpenOptions::new().append(true).open("example.log")`,
you can write `File::options().append(true).open("example.log")`. This
also avoids the need to import `OpenOptions`.

See the [`OpenOptions::new`](../open-options-struct/new.md) function for more details.

## Examples

```rust,no_run
use std::fs::File;
use std::io::Write;

fn main() -> std::io::Result<()> {
    let mut f = File::options().append(true).open("example.log")?;
    writeln!(&mut f, "new line")?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L748).
