# `PathBuf`: `new` and `with_capacity`

## `new`

```rust
#[must_use]
pub const fn new() -> PathBuf
```

`impl PathBuf`. Stable since 1.0.0; const since 1.91.0.

Allocates an empty `PathBuf`.

### Examples

```rust
use std::path::PathBuf;

let path = PathBuf::new();
```

## `with_capacity`

```rust
#[must_use]
pub fn with_capacity(capacity: usize) -> PathBuf
```

`impl PathBuf`. Stable since 1.44.0.

Creates a new `PathBuf` with a given capacity used to create the
internal [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md). See [`with_capacity`](../../ffi/os-str/os-string-struct/new-with-capacity-and-default.md#with_capacity) defined on [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

### Examples

```rust
use std::path::PathBuf;

let mut path = PathBuf::with_capacity(10);
let capacity = path.capacity();

// This push is done without reallocating
path.push(r"C:\");

assert_eq!(capacity, path.capacity());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1233).
