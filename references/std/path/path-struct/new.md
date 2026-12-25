# `Path`: `new`

```rust
pub fn new<S: AsRef<OsStr> + ?Sized>(s: &S) -> &Path
```

`impl Path`. Stable since 1.0.0; const is nightly-only: `const_convert`.

Directly wraps a string slice as a `Path` slice.

This is a cost-free conversion.

## Examples

```rust
use std::path::Path;

Path::new("foo.txt");
```

You can create `Path`s from `String`s, or even other `Path`s:

```rust
use std::path::Path;

let string = String::from("foo.txt");
let from_string = Path::new(&string);
let from_path = Path::new(&from_string);
assert_eq!(from_string, from_path);
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2413).
