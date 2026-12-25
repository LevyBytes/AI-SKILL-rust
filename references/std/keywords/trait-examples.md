# Keyword `trait`: associated types, generics, supertraits and `impl Trait`

## Examples

Traits are declared using the `trait` keyword. Types can implement them
using [`impl`](impl-keyword.md) `Trait` [`for`](for-keyword.md) `Type`:

```rust
trait Zero {
    const ZERO: Self;
    fn is_zero(&self) -> bool;
}

impl Zero for i32 {
    const ZERO: Self = 0;

    fn is_zero(&self) -> bool {
        *self == Self::ZERO
    }
}

assert_eq!(i32::ZERO, 0);
assert!(i32::ZERO.is_zero());
assert!(!4.is_zero());
```

With an associated type:

```rust
trait Builder {
    type Built;

    fn build(&self) -> Self::Built;
}
```

Traits can be generic, with constraints or without:

```rust
trait MaybeFrom<T> {
    fn maybe_from(value: T) -> Option<Self>
    where
        Self: Sized;
}
```

Traits can build upon the requirements of other traits. In the example
below `Iterator` is a **supertrait** and `ThreeIterator` is a **subtrait**:

```rust
trait ThreeIterator: Iterator {
    fn next_three(&mut self) -> Option<[Self::Item; 3]>;
}
```

Traits can be used in functions, as parameters:

```rust
# #![allow(dead_code)]
fn debug_iter<I: Iterator>(it: I) where I::Item: std::fmt::Debug {
    for elem in it {
        println!("{elem:#?}");
    }
}

// u8_len_1, u8_len_2 and u8_len_3 are equivalent

fn u8_len_1(val: impl Into<Vec<u8>>) -> usize {
    val.into().len()
}

fn u8_len_2<T: Into<Vec<u8>>>(val: T) -> usize {
    val.into().len()
}

fn u8_len_3<T>(val: T) -> usize
where
    T: Into<Vec<u8>>,
{
    val.into().len()
}
```

Or as return types:

```rust
# #![allow(dead_code)]
fn from_zero_to(v: u8) -> impl Iterator<Item = u8> {
    (0..v).into_iter()
}
```

The use of the [`impl`](impl-keyword.md) keyword in this position allows the function writer
to hide the concrete type as an implementation detail which can change
without breaking user's code.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1765).
