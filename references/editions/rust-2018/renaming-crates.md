# Renaming crates

If you've been using `as` to rename your crate like this:

```rust,ignore
extern crate futures as f;

use f::Future;
```

then removing the `extern crate` line on its own won't work. You'll need to do this:

```rust,ignore
use futures as f;

use self::f::Future;
```

This change will need to happen in any module that uses `f`.

Source: [`path-changes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2018/path-changes.html#renaming-crates).
