# Fixes in `match` expressions: final semicolons, `=>` in comments and multiple inner attributes

## End return/break/continue inside a block in a match with a semicolon

A `return`, `break`, or `continue` inside a block in a match arm was incorrectly missing a semicolon.

**Style edition 2021:**

```rust,ignore
fn foo() {
    match 0 {
        0 => {
            return AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
        }
        _ => "",
    };
}
```

**Style edition 2024:**

```rust,ignore
fn foo() {
    match 0 {
        0 => {
            return AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA;
        }
        _ => "",
    };
}
```

## Fixed failure with `=>` in comment after match `=>`

In certain circumstances if a comment contained a `=>` after the `=>` in a match expression, this would cause a failure to format correctly.

**Style edition 2021:**

```rust,ignore
fn main() {
    match a {
        _ =>
        // comment with =>
                {
            println!("A")
        }
    }
}
```

**Style edition 2024:**

```rust,ignore
fn main() {
    match a {
        _ =>
        // comment with =>
        {
            println!("A")
        }
    }
}
```

## Multiple inner attributes in a match expression indented incorrectly

Multiple inner attributes in a match expression were being indented incorrectly.

**Style edition 2021:**

```rust,ignore
pub fn main() {
    match a {
        #![attr1]
    #![attr2]
        _ => None,
    }
}
```

**Style edition 2024:**

```rust,ignore
pub fn main() {
    match a {
        #![attr1]
        #![attr2]
        _ => None,
    }
}
```

Source: [`rustfmt-formatting-fixes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt-formatting-fixes.html#end-returnbreakcontinue-inside-a-block-in-a-match-with-a-semicolon).
