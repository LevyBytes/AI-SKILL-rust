# `std::array::repeat` function

```rust
#[must_use = "cloning is often expensive and is not expected to have side effects"]
pub fn repeat<T: Clone, const N: usize>(val: T) -> [T; N]
```

`std::array::repeat`, also `core::array::repeat`. Stable since 1.91.0.

Creates an array of type `[T; N]` by repeatedly cloning a value.

This is the same as `[val; N]`, but it also works for types that do not
implement [`Copy`](../marker/copy-trait/copy-trait.md).

The provided value will be used as an element of the resulting array and
will be cloned N - 1 times to fill up the rest. If N is zero, the value
will be dropped.

## Example

Creating multiple copies of a `String`:

```rust
use std::array;

let string = "Hello there!".to_string();
let strings = array::repeat(string);
assert_eq!(strings, ["Hello there!", "Hello there!"]);
```

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L53).
