# `DirEntry`: `path`

```rust
#[must_use]
pub fn path(&self) -> PathBuf
```

`impl DirEntry`. Stable since 1.0.0.

Returns the full path to the file that this entry represents.

The full path is created by joining the original path to `read_dir`
with the filename of this entry.

## Examples

```rust,no_run
use std::fs;

fn main() -> std::io::Result<()> {
    for entry in fs::read_dir(".")? {
        let dir = entry?;
        println!("{:?}", dir.path());
    }
    Ok(())
}
```

This prints output like:

```text
"./whatever.txt"
"./foo.html"
"./hello_world.rs"
```

The exact text, of course, depends on what files you have in `.`.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2783).
