# `std::path::PathBuf` struct

`std::path::PathBuf`.

```rust
pub struct PathBuf { /* private fields */ }
```

Stable since 1.0.0.

An owned, mutable path (akin to [`String`](../../../alloc/string/string-struct/string-struct.md)).

This type provides methods like [`push`](push.md) and [`set_extension`](set-extension.md) that mutate
the path in place. It also implements [`Deref`](../../../core/ops/deref-trait/deref-trait-and-example.md) to [`Path`](../path-struct/path-struct.md), meaning that
all methods on [`Path`](../path-struct/path-struct.md) slices are available on `PathBuf` values as well.

More details about the overall approach can be found in
the [module documentation](../path-module.md).

## Examples

You can use [`push`](push.md) to build up a `PathBuf` from
components:

```rust
use std::path::PathBuf;

let mut path = PathBuf::new();

path.push(r"C:\");
path.push("windows");
path.push("system32");

path.set_extension("dll");
```

However, [`push`](push.md) is best used for dynamic situations. This is a better way
to do this when you know all of the components ahead of time:

```rust
use std::path::PathBuf;

let path: PathBuf = [r"C:\", "windows", "system32.dll"].iter().collect();
```

We can still do better than this! Since these are all strings, we can use
`From::from`:

```rust
use std::path::PathBuf;

let path = PathBuf::from(r"C:\windows\system32.dll");
```

Which method works best depends on what kind of situation you're in.

Note that `PathBuf` does not always sanitize arguments, for example
[`push`](push.md) allows paths built from strings which include separators:

```rust
use std::path::PathBuf;

let mut path = PathBuf::new();

path.push(r"C:\");
path.push("windows");
path.push(r"..\otherdir");
path.push("system32");
```

The behavior of `PathBuf` may be changed to a panic on such inputs
in the future. [`Extend::extend`](../../../core/iter/extend-trait.md) should be used to add multi-part paths.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1215).
