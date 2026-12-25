# `clippy::unnecessary_self_imports` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.53.0.

Message: imports ending in `::{self}`, which can be omitted

## What it does

Checks for imports ending in `::{self}`.

## Why restrict this?

In most cases, this can be written much more cleanly by omitting `::{self}`.

## Known problems

Removing `::{self}` will cause any non-module items at the same path to also be imported.
This might cause a naming conflict (https://github.com/rust-lang/rustfmt/issues/3568). This lint makes no attempt
to detect this scenario and that is why it is a restriction lint.

## Example

```rust,no_run
use std::io::{self};
```

Use instead:

```rust,no_run
use std::io;
```

Source: [`unnecessary_self_imports.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnecessary_self_imports.rs#L7).
