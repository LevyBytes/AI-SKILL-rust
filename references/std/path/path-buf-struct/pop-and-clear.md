# `PathBuf`: `pop` and `clear`

## `pop`

```rust
pub fn pop(&mut self) -> bool
```

`impl PathBuf`. Stable since 1.0.0.

Truncates `self` to [`self.parent`](../path-struct/splitting/parent.md).

Returns `false` and does nothing if [`self.parent`](../path-struct/splitting/parent.md) is [`None`](../../../core/option/option-enum/option-enum.md).
Otherwise, returns `true`.

### Examples

```rust
use std::path::{Path, PathBuf};

let mut p = PathBuf::from("/spirited/away.rs");

p.pop();
assert_eq!(Path::new("/spirited"), p);
p.pop();
assert_eq!(Path::new("/"), p);
```

## `clear`

```rust
pub fn clear(&mut self)
```

`impl PathBuf`. Stable since 1.44.0.

Invokes [`clear`](../../ffi/os-str/os-string-struct/clear-and-truncate.md#clear) on the underlying instance of [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1443).
