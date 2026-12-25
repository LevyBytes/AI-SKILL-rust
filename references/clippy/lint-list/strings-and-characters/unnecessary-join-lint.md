# `clippy::unnecessary_join` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.61.0.

Message: using `.collect::<Vec<String>>().join("")` on an iterator

## What it does

Checks for usage of `.collect::<Vec<String>>().join("")` on iterators.

## Why is this bad?

`.collect::<String>()` is more concise and might be more performant

## Example

```rust,no_run
let vector = vec!["hello",  "world"];
let output = vector.iter().map(|item| item.to_uppercase()).collect::<Vec<String>>().join("");
println!("{}", output);
```

The correct use would be:

```rust,no_run
let vector = vec!["hello",  "world"];
let output = vector.iter().map(|item| item.to_uppercase()).collect::<String>();
println!("{}", output);
```

## Known problems

While `.collect::<String>()` is sometimes more performant, there are cases where
using `.collect::<String>()` over `.collect::<Vec<String>>().join("")`
will prevent loop unrolling and will result in a negative performance impact.

Additionally, differences have been observed between aarch64 and x86_64 assembly output,
with aarch64 tending to producing faster assembly in more cases when using `.collect::<String>()`

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4409).
