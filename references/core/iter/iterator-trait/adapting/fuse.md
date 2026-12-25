# `Iterator`: `fuse`

```rust
fn fuse(self) -> Fuse<Self>
where
    Self: Sized,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator which ends after the first [`None`](../../../option/option-enum/option-enum.md).

After an iterator returns [`None`](../../../option/option-enum/option-enum.md), future calls may or may not yield
[`Some(T)`](../../../option/option-enum/option-enum.md) again. `fuse()` adapts an iterator, ensuring that after a
[`None`](../../../option/option-enum/option-enum.md) is given, it will always return [`None`](../../../option/option-enum/option-enum.md) forever.

Note that the [`Fuse`](../../adapter-types/fuse-struct.md) wrapper is a no-op on iterators that implement
the [`FusedIterator`](../../fused-iterator-trait.md) trait. `fuse()` may therefore behave incorrectly
if the [`FusedIterator`](../../fused-iterator-trait.md) trait is improperly implemented.

## Examples

```rust
// an iterator which alternates between Some and None
struct Alternate {
    state: i32,
}

impl Iterator for Alternate {
    type Item = i32;

    fn next(&mut self) -> Option<i32> {
        let val = self.state;
        self.state = self.state + 1;

        // if it's even, Some(i32), else None
        (val % 2 == 0).then_some(val)
    }
}

let mut iter = Alternate { state: 0 };

// we can see our iterator going back and forth
assert_eq!(iter.next(), Some(0));
assert_eq!(iter.next(), None);
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), None);

// however, once we fuse it...
let mut iter = iter.fuse();

assert_eq!(iter.next(), Some(4));
assert_eq!(iter.next(), None);

// it will always return `None` after the first time.
assert_eq!(iter.next(), None);
assert_eq!(iter.next(), None);
assert_eq!(iter.next(), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1829).
