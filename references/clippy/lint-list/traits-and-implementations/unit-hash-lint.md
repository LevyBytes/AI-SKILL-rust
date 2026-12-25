# `clippy::unit_hash` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.58.0.

Message: hashing a unit value, which does nothing

## What it does

Detects `().hash(_)`.

## Why is this bad?

Hashing a unit value doesn't do anything as the implementation of `Hash` for `()` is a no-op.

## Example

```rust,no_run
# use std::hash::Hash;
# use std::collections::hash_map::DefaultHasher;
# enum Foo { Empty, WithValue(u8) }
# use Foo::*;
# let mut state = DefaultHasher::new();
# let my_enum = Foo::Empty;
match my_enum {
	Empty => ().hash(&mut state),
	WithValue(x) => x.hash(&mut state),
}
```

Use instead:

```rust,no_run
# use std::hash::Hash;
# use std::collections::hash_map::DefaultHasher;
# enum Foo { Empty, WithValue(u8) }
# use Foo::*;
# let mut state = DefaultHasher::new();
# let my_enum = Foo::Empty;
match my_enum {
	Empty => 0_u8.hash(&mut state),
	WithValue(x) => x.hash(&mut state),
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4197).
