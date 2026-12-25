# `Path`: `parent`

```rust
#[must_use]
pub fn parent(&self) -> Option<&Path>
```

`impl Path`. Stable since 1.0.0.

Returns the `Path` without its final component, if there is one.

This means it returns `Some("")` for relative paths with one component.

Returns [`None`](../../../../core/option/option-enum/option-enum.md) if the path terminates in a root or prefix, or if it's
the empty string.

## Examples

```rust
use std::path::Path;

let path = Path::new("/foo/bar");
let parent = path.parent().unwrap();
assert_eq!(parent, Path::new("/foo"));

let grand_parent = parent.parent().unwrap();
assert_eq!(grand_parent, Path::new("/"));
assert_eq!(grand_parent.parent(), None);

let relative_path = Path::new("foo/bar");
let parent = relative_path.parent();
assert_eq!(parent, Some(Path::new("foo")));
let grand_parent = parent.and_then(Path::parent);
assert_eq!(grand_parent, Some(Path::new("")));
let great_grand_parent = grand_parent.and_then(Path::parent);
assert_eq!(great_grand_parent, None);
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2636).
