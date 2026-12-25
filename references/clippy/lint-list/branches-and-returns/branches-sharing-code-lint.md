# `clippy::branches_sharing_code` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.53.0.

Message: `if` statement with shared code in all blocks

## What it does

Checks if the blocks of an `if`/`else`, or the arms of a `match`, contain shared code that
can be moved out of the branches.

## Why is this bad?

Duplicate code is less maintainable.

## Example

```rust,ignore
let foo = if … {
    println!("Hello World");
    13
} else {
    println!("Hello World");
    42
};
```

Use instead:

```rust,ignore
println!("Hello World");
let foo = if … {
    13
} else {
    42
};
```

For a `match`, when every arm ends with the same expression it can be moved after the
`match`:

```rust,ignore
match mode {
    Mode::A => { a(); Ok(()) }
    Mode::B => { b(); Ok(()) }
}
```

Use instead:

```rust,ignore
match mode {
    Mode::A => { a(); }
    Mode::B => { b(); }
}
Ok(())
```

Source: [`ifs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ifs/mod.rs#L13).
