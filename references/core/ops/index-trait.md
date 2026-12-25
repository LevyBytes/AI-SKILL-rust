# `std::ops::Index` trait

```rust
pub trait Index<Idx: ?Sized>
```

`std::ops::Index`, also `core::ops::Index`. Stable since 1.0.0; const is nightly-only: `const_index`.

Used for indexing operations (`container[index]`) in immutable contexts.

`container[index]` is actually syntactic sugar for `*container.index(index)`,
but only when used as an immutable value. If a mutable value is requested,
[`IndexMut`](index-mut-trait.md) is used instead. This allows nice things such as
`let value = v[index]` if the type of `value` implements [`Copy`](../marker/copy-trait/copy-trait.md).

## Examples

The following example implements `Index` on a read-only `NucleotideCount`
container, enabling individual counts to be retrieved with index syntax.

```rust
use std::ops::Index;

enum Nucleotide {
    A,
    C,
    G,
    T,
}

struct NucleotideCount {
    a: usize,
    c: usize,
    g: usize,
    t: usize,
}

impl Index<Nucleotide> for NucleotideCount {
    type Output = usize;

    fn index(&self, nucleotide: Nucleotide) -> &Self::Output {
        match nucleotide {
            Nucleotide::A => &self.a,
            Nucleotide::C => &self.c,
            Nucleotide::G => &self.g,
            Nucleotide::T => &self.t,
        }
    }
}

let nucleotide_count = NucleotideCount {a: 14, c: 9, g: 10, t: 12};
assert_eq!(nucleotide_count[Nucleotide::A], 14);
assert_eq!(nucleotide_count[Nucleotide::C], 9);
assert_eq!(nucleotide_count[Nucleotide::G], 10);
assert_eq!(nucleotide_count[Nucleotide::T], 12);
```

## `Output`

```rust
type Output: ?Sized
```

Required. Stable since 1.0.0; const is nightly-only: `const_index`.

The returned type after indexing.

## `index`

```rust
fn index(&self, index: Idx) -> &Self::Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_index`.

Performs the indexing (`container[index]`) operation.

### Panics

May panic if the index is out of bounds.

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/index.rs#L59).
