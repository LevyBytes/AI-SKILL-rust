# `Iterator`: `chain`

```rust
fn chain<U>(self, other: U) -> Chain<Self, U::IntoIter>
where
    Self: Sized,
    U: IntoIterator<Item = Self::Item>,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Takes two iterators and creates a new iterator over both in sequence.

`chain()` will return a new iterator which will first iterate over
values from the first iterator and then over values from the second
iterator.

In other words, it links two iterators together, in a chain. 🔗

[`once`](../../sources/once-function-and-struct.md#once) is commonly used to adapt a single value into a chain of
other kinds of iteration.

## Examples

Basic usage:

```rust
let s1 = "abc".chars();
let s2 = "def".chars();

let mut iter = s1.chain(s2);

assert_eq!(iter.next(), Some('a'));
assert_eq!(iter.next(), Some('b'));
assert_eq!(iter.next(), Some('c'));
assert_eq!(iter.next(), Some('d'));
assert_eq!(iter.next(), Some('e'));
assert_eq!(iter.next(), Some('f'));
assert_eq!(iter.next(), None);
```

Since the argument to `chain()` uses [`IntoIterator`](../../into-iterator-trait.md), we can pass
anything that can be converted into an [`Iterator`](../iterator-trait-and-item.md), not just an
[`Iterator`](../iterator-trait-and-item.md) itself. For example, arrays (`[T]`) implement
[`IntoIterator`](../../into-iterator-trait.md), and so can be passed to `chain()` directly:

```rust
let a1 = [1, 2, 3];
let a2 = [4, 5, 6];

let mut iter = a1.into_iter().chain(a2);

assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), Some(3));
assert_eq!(iter.next(), Some(4));
assert_eq!(iter.next(), Some(5));
assert_eq!(iter.next(), Some(6));
assert_eq!(iter.next(), None);
```

If you work with Windows API, you may wish to convert [`OsStr`](../../../../std/ffi/os-str/os-str-struct/os-str-struct.md) to `Vec<u16>`:

```rust
#[cfg(windows)]
fn os_str_to_utf16(s: &std::ffi::OsStr) -> Vec<u16> {
    use std::os::windows::ffi::OsStrExt;
    s.encode_wide().chain(std::iter::once(0)).collect()
}
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L510).
