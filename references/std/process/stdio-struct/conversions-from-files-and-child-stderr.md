# `Stdio`: conversions from `File` and `ChildStderr`

## `From<ChildStderr>` for `Stdio`

```rust
impl From<ChildStderr> for Stdio {
    fn from(child: ChildStderr) -> Stdio;
}
```

Stable since 1.20.0.

Converts a [`ChildStderr`](../child-stderr-struct.md) into a [`Stdio`](stdio-struct.md).

### Examples

```rust,no_run
use std::process::{Command, Stdio};

let reverse = Command::new("rev")
    .arg("non_existing_file.txt")
    .stderr(Stdio::piped())
    .spawn()
    .expect("rev command should start");

let cat = Command::new("cat")
    .arg("-")
    .stdin(reverse.stderr.unwrap()) // Converted into a Stdio here
    .output()
    .expect("cat command should execute successfully");

assert_eq!(
    String::from_utf8_lossy(&cat.stdout),
    "rev: cannot open non_existing_file.txt: No such file or directory\n"
);
```

## `From<File>` for `Stdio`

```rust
impl From<File> for Stdio {
    fn from(file: File) -> Stdio;
}
```

Stable since 1.20.0.

Converts a [`File`](../../fs/file-struct/file-struct.md) into a [`Stdio`](stdio-struct.md).

### Examples

`File` will be converted to `Stdio` using `Stdio::from` under the hood.

```rust,no_run
use std::fs::File;
use std::process::Command;

// With the `foo.txt` file containing "Hello, world!"
let file = File::open("foo.txt")?;

let reverse = Command::new("rev")
    .stdin(file)  // Implicit File conversion into a Stdio
    .output()?;

assert_eq!(reverse.stdout, b"!dlrow ,olleH");
# std::io::Result::Ok(())
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1768).
