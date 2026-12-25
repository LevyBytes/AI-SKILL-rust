# `ambiguous_derive_helpers` lint (warn by default)

The `ambiguous_derive_helpers` lint detects cases where a derive macro's helper attribute
is the same name as that of a built-in attribute.

## Example

```rust,ignore (proc-macro)
#![crate_type = "proc-macro"]
#![deny(ambiguous_derive_helpers)]

use proc_macro::TokenStream;

#[proc_macro_derive(Trait, attributes(ignore))]
pub fn example(input: TokenStream) -> TokenStream {
    TokenStream::new()
}
```

Produces:

```text
warning: there exists a built-in attribute with the same name
  --> file.rs:5:39
   |
 5 | #[proc_macro_derive(Trait, attributes(ignore))]
   |                                       ^^^^^^
   |
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #151152 <https://github.com/rust-lang/rust/issues/151152>
   = note: `#[deny(ambiguous_derive_helpers)]` (part of `#[deny(future_incompatible)]`) on by default
```

## Explanation

Attempting to use this helper attribute will throw an error:

```rust,ignore (needs-dependency)
#[derive(Trait)]
struct Example {
    #[ignore]
    fields: ()
}
```

Produces:

```text
error[E0659]: `ignore` is ambiguous
 --> src/lib.rs:5:7
  |
5 |     #[ignore]
  |       ^^^^^^ ambiguous name
  |
  = note: ambiguous because of a name conflict with a builtin attribute
  = note: `ignore` could refer to a built-in attribute
note: `ignore` could also refer to the derive helper attribute defined here
 --> src/lib.rs:3:10
  |
3 | #[derive(Trait)]
  |          ^^^^^
```

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#ambiguous-derive-helpers).
