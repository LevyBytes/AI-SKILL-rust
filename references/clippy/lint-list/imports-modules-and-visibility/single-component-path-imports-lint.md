# `clippy::single_component_path_imports` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.43.0.

Message: imports with single component path are redundant

## What it does

Checking for imports with single component use path.

## Why is this bad?

Import with single component use path such as `use cratename;`
is not necessary, and thus should be removed.

## Example

```rust,ignore
use regex;

fn main() {
    regex::Regex::new(r"^\d{4}-\d{2}-\d{2}$").unwrap();
}
```

Better as

```rust,ignore
fn main() {
    regex::Regex::new(r"^\d{4}-\d{2}-\d{2}$").unwrap();
}
```

Source: [`single_component_path_imports.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/single_component_path_imports.rs#L11).
