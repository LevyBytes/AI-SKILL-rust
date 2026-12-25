# `clippy::comparison_chain` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.40.0.

Message: `if`s that can be rewritten with `match` and `cmp`

## What it does

Checks comparison chains written with `if` that can be
rewritten with `match` and `cmp`.

## Why is this bad?

`if` is not guaranteed to be exhaustive and conditionals can get
repetitive

## Example

```rust,ignore
# fn a() {}
# fn b() {}
# fn c() {}
fn f(x: u8, y: u8) {
    if x > y {
        a()
    } else if x < y {
        b()
    } else {
        c()
    }
}
```

Use instead:

```rust,ignore
use std::cmp::Ordering;
# fn a() {}
# fn b() {}
# fn c() {}
fn f(x: u8, y: u8) {
     match x.cmp(&y) {
         Ordering::Greater => a(),
         Ordering::Less => b(),
         Ordering::Equal => c()
     }
}
```

Source: [`comparison_chain.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/comparison_chain.rs#L10).
