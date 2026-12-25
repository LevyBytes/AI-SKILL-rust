# `clippy::default_constructed_unit_structs` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.71.0.

Message: unit structs can be constructed without calling `default`

## What it does

Checks for construction on unit struct using `default`.

## Why is this bad?

This adds code complexity and an unnecessary function call.

## Example

```rust,no_run
# use std::marker::PhantomData;
#[derive(Default)]
struct S<T> {
    _marker: PhantomData<T>
}

let _: S<i32> = S {
    _marker: PhantomData::default()
};
```

Use instead:

```rust,no_run
# use std::marker::PhantomData;
struct S<T> {
    _marker: PhantomData<T>
}

let _: S<i32> = S {
    _marker: PhantomData
};
```

Source: [`default_constructed_unit_structs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/default_constructed_unit_structs.rs#L12).
