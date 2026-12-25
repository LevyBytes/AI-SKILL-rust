# `single_use_lifetimes` lint (allowed by default)

The `single_use_lifetimes` lint detects lifetimes that are only used
once.

## Example

```rust,compile_fail
#![deny(single_use_lifetimes)]

fn foo<'a>(x: &'a u32) {}
```

This will produce:

```text
error: lifetime parameter `'a` only used once
 --> lint_example.rs:4:8
  |
4 | fn foo<'a>(x: &'a u32) {}
  |        ^^      -- ...is used only here
  |        |
  |        this lifetime...
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(single_use_lifetimes)]
  |         ^^^^^^^^^^^^^^^^^^^^
help: elide the single-use lifetime
  |
4 - fn foo<'a>(x: &'a u32) {}
4 + fn foo(x: &u32) {}
  |
```

## Explanation

Specifying an explicit lifetime like `'a` in a function or `impl`
should only be used to link together two things. Otherwise, you should
just use `'_` to indicate that the lifetime is not linked to anything,
or elide the lifetime altogether if possible.

This lint is "allow" by default because it was introduced at a time
when `'_` and elided lifetimes were first being introduced, and this
lint would be too noisy. Also, there are some known false positives
that it produces. See [RFC 2115](https://rust-lang.github.io/rfcs/2115-argument-lifetimes.html) for historical context, and [issue
#44752](https://github.com/rust-lang/rust/issues/44752) for more details.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#single-use-lifetimes).
