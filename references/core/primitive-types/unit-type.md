# Primitive type `unit`: the value `()` and its traits

Stable since 1.0.0.

The `()` type, also called "unit".

The `()` type has exactly one value `()`, and is used when there
is no other meaningful value that could be returned. `()` is most
commonly seen implicitly: functions without a `-> ...` implicitly
have return type `()`, that is, these are equivalent:

```rust
fn long() -> () {}

fn short() {}
```

The semicolon `;` can be used to discard the result of an
expression at the end of a block, making the expression (and thus
the block) evaluate to `()`. For example,

```rust
fn returns_i64() -> i64 {
    1i64
}
fn returns_unit() {
    1i64;
}

let is_i64 = {
    returns_i64()
};
let is_unit = {
    returns_i64();
};
```

## `Default` for `()`

```rust
impl Default for () {
    fn default();
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Returns the default value of `()`

## `FromIterator<()>` for `()`

```rust
impl FromIterator<()> for ()
```

Stable since 1.23.0.

Collapses all unit items from an iterator into one.

This is more useful when combined with higher-level abstractions, like
collecting to a `Result<(), E>` where you only care about errors:

```rust
use std::io::*;
let data = vec![1, 2, 3, 4, 5];
let res: Result<()> = data.iter()
    .map(|x| writeln!(stdout(), "{x}"))
    .collect();
assert!(res.is_ok());
```

## Trait implementations

```rust
impl PartialEq for ()
impl Eq for ()
impl PartialOrd for ()
impl Ord for ()
impl Default for ()
impl StructuralPartialEq for ()
impl ConstParamTy_ for ()
impl Extend<()> for ()
impl Debug for ()
impl Hash for ()
impl FromIterator<()> for ()
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L463).
