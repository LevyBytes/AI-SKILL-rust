# `clippy::excessive_nesting` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.72.0.

Message: checks for blocks nested beyond a certain threshold

## What it does

Checks for blocks which are nested beyond a certain threshold.

Note: Even though this lint is warn-by-default, it will only trigger if a maximum nesting level is defined in the clippy.toml file.

## Why is this bad?

It can severely hinder readability.

## Example

An example clippy.toml configuration:

```toml
# clippy.toml
excessive-nesting-threshold = 3
```

```rust,ignore
// lib.rs
pub mod a {
    pub struct X;
    impl X {
        pub fn run(&self) {
            if true {
                // etc...
            }
        }
    }
}
```

Use instead:

```rust,ignore
// a.rs
fn private_run(x: &X) {
    if true {
        // etc...
    }
}

pub struct X;
impl X {
    pub fn run(&self) {
        private_run(self);
    }
}
```

```rust,ignore
// lib.rs
pub mod a;
```

## Configuration

- [`excessive-nesting-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/function-type-and-trait-bound-limits.md#excessive-nesting-threshold): The maximum amount of nesting a block can reside in (default: `0`)

Source: [`excessive_nesting.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/excessive_nesting.rs#L10).
