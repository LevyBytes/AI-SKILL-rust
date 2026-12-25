# `Drain`: `keep_rest`

```rust
pub fn keep_rest(self)
```

`impl<'a, T, A: Allocator> Drain<'a, T, A>`. Nightly-only: `drain_keep_rest`.

Keep unyielded elements in the source `Vec`.

## Examples

```rust
#![feature(drain_keep_rest)]

let mut vec = vec!['a', 'b', 'c'];
let mut drain = vec.drain(..);

assert_eq!(drain.next().unwrap(), 'a');

// This call keeps 'b' and 'c' in the vec.
drain.keep_rest();

// If we wouldn't call `keep_rest()`,
// `vec` would be empty.
assert_eq!(vec, ['b', 'c']);
```

Source: [`drain.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/drain.rs#L89).
