# `clippy::pub_use` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.62.0.

Message: restricts the usage of `pub use`

## What it does

Restricts the usage of `pub use ...`

## Why restrict this?

A project may wish to limit `pub use` instances to prevent
unintentional exports, or to encourage placing exported items directly in public modules.

## Example

```rust,no_run
pub mod outer {
    mod inner {
        pub struct Test {}
    }
    pub use inner::Test;
}

use outer::Test;
```

Use instead:

```rust,no_run
pub mod outer {
    pub struct Test {}
}

use outer::Test;
```

Source: [`pub_use.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/pub_use.rs#L5).
