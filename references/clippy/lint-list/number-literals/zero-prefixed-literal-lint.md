# `clippy::zero_prefixed_literal` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: integer literals starting with `0`

## What it does

Warns if an integral constant literal starts with `0`.

## Why is this bad?

In some languages (including the infamous C language
and most of its
family), this marks an octal constant. In Rust however, this is a decimal
constant. This could
be confusing for both the writer and a reader of the constant.

## Example

In Rust:

```rust,no_run
fn main() {
    let a = 0123;
    println!("{}", a);
}
```

prints `123`, while in C:

```c
#include <stdio.h>

int main() {
    int a = 0123;
    printf("%d\n", a);
}
```

prints `83` (as `83 == 0o123` while `123 == 0o173`).

Source: [`misc_early/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc_early/mod.rs#L265).
