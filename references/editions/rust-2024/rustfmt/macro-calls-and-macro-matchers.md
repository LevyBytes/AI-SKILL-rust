# Same formatting between function and macro calls, and the off-by-one error for `format_macro_matchers`

## Same formatting between function and macro calls

Some formatting is now the same in a macro invocation as it is in a function call.

**Style edition 2021:**

```rust,ignore
fn main() {
    macro_call!(HAYSTACK
        .par_iter()
        .find_any(|&&x| x[0] % 1000 == 999)
        .is_some());

    fn_call(
        HAYSTACK
            .par_iter()
            .find_any(|&&x| x[0] % 1000 == 999)
            .is_some(),
    );
}
```

**Style edition 2024:**

```rust,ignore
fn main() {
    macro_call!(
        HAYSTACK
            .par_iter()
            .find_any(|&&x| x[0] % 1000 == 999)
            .is_some()
    );

    fn_call(
        HAYSTACK
            .par_iter()
            .find_any(|&&x| x[0] % 1000 == 999)
            .is_some(),
    );
}
```

## Off-by-one error for `format_macro_matchers`

When using the `format_macro_matchers` feature, the matcher was being wrapped at a column width off-by-one.

**Style edition 2021:**

```rust,ignore
macro_rules! test {
    ($aasdfghj:expr, $qwertyuiop:expr, $zxcvbnmasdfghjkl:expr, $aeiouaeiouaeio:expr, $add:expr) => {{
        return;
    }};
}
```

**Style edition 2024:**

```rust,ignore
macro_rules! test {
    (
        $aasdfghj:expr, $qwertyuiop:expr, $zxcvbnmasdfghjkl:expr, $aeiouaeiouaeio:expr, $add:expr
    ) => {{
        return;
    }};
}
```

Source: [`rustfmt-formatting-fixes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt-formatting-fixes.html#same-formatting-between-function-and-macro-calls).
