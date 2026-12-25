# How an unresolved link is rendered

## What happens in case an intra-doc link cannot be generated

In some cases (items behind a `cfg` for example), an intra-doc link cannot be generated to item.
There are different ways to create a link in markdown, and depending on the one you use, it will
render differently in this case:

```md
1. [a]
2. [b][c]
3. [d](e)
4. [f]

[f]: g
```

`1.` and `2.` will be displayed as is in the rendered documentation (ie, `[a]` and `[b][c]`)
whereas `3.` and `4.` will be replaced by a link targeting `e` for `[d](e)` and `g` for `[f]`.

Source: [`linking-to-items-by-name`](https://doc.rust-lang.org/1.100.1/rustdoc/write-documentation/linking-to-items-by-name.html#what-happens-in-case-an-intra-doc-link-cannot-be-generated).
