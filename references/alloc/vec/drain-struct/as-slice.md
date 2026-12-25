# `Drain`: `as_slice`

```rust
#[must_use]
pub fn as_slice(&self) -> &[T]
```

`impl<'a, T, A: Allocator> Drain<'a, T, A>`. Stable since 1.46.0.

Returns the remaining items of this iterator as a slice.

## Examples

```rust
let mut vec = vec!['a', 'b', 'c'];
let mut drain = vec.drain(..);
assert_eq!(drain.as_slice(), &['a', 'b', 'c']);
let _ = drain.next().unwrap();
assert_eq!(drain.as_slice(), &['b', 'c']);
```

Source: [`drain.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/drain.rs#L56).
