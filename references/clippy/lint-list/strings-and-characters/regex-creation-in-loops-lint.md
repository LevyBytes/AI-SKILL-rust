# `clippy::regex_creation_in_loops` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.84.0.

Message: regular expression compilation performed in a loop

## What it does

Checks for [regex](https://crates.io/crates/regex) compilation inside a loop with a literal.

## Why is this bad?

Compiling a regex is a much more expensive operation than using one, and a compiled regex can be used multiple times.
This is documented as an antipattern [on the regex documentation](https://docs.rs/regex/latest/regex/#avoid-re-compiling-regexes-especially-in-a-loop)

## Example

```rust,ignore
# let haystacks = [""];
# const MY_REGEX: &str = "a.b";
for haystack in haystacks {
    let regex = regex::Regex::new(MY_REGEX).unwrap();
    if regex.is_match(haystack) {
        // Perform operation
    }
}
```

can be replaced with

```rust,ignore
# let haystacks = [""];
# const MY_REGEX: &str = "a.b";
let regex = regex::Regex::new(MY_REGEX).unwrap();
for haystack in haystacks {
    if regex.is_match(haystack) {
        // Perform operation
    }
}
```

Source: [`regex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/regex.rs#L40).
