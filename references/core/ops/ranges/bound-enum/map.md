# `Bound`: `map`

```rust
pub fn map<U, F: FnOnce(T) -> U>(self, f: F) -> Bound<U>
```

`impl<T> Bound<T>`. Stable since 1.77.0.

Maps a `Bound<T>` to a `Bound<U>` by applying a function to the contained value (including
both `Included` and `Excluded`), returning a `Bound` of the same kind.

## Examples

```rust
use std::ops::Bound::*;

let bound_string = Included("Hello, World!");

assert_eq!(bound_string.map(|s| s.len()), Included(13));
```

```rust
use std::ops::Bound;
use Bound::*;

let unbounded_string: Bound<String> = Unbounded;

assert_eq!(unbounded_string.map(|s| s.len()), Unbounded);
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L769).
