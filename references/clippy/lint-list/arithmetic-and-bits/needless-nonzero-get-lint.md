# `clippy::needless_nonzero_get` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.99.0.

Message: unnecessary `NonZero::get` call

## What it does

Checks for `NonZero::get` calls that are immediately followed by a method or operator
which `NonZero` provides itself, with the same return type.

## Why is this bad?

The `get` call adds nothing but noise, as the method could be called on the
`NonZero` value directly.

## Example

```rust,no_run
# use std::num::NonZero;
# let nz = NonZero::new(1u32).unwrap();
let _ = nz.get().leading_zeros();
```

Use instead:

```rust,no_run
# use std::num::NonZero;
# let nz = NonZero::new(1u32).unwrap();
let _ = nz.leading_zeros();
```

The lint also handles division and remainder operators:

```rust,no_run
# use std::num::NonZero;
# let nz = NonZero::new(2u32).unwrap();
let _ = 4 / nz.get();
```

Use instead:

```rust,no_run
# use std::num::NonZero;
# let nz = NonZero::new(2u32).unwrap();
let _ = 4 / nz;
```

Source: [`needless_nonzero_get.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_nonzero_get.rs#L13).
