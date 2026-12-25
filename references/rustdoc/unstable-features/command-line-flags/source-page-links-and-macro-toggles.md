# `--generate-link-to-definition` and `--generate-macro-expansion`: source code pages

## `--generate-link-to-definition`: Generate links on types in source code

 * Tracking issue: [#89095](https://github.com/rust-lang/rust/issues/89095)

This flag enables the generation of links in the source code pages which allow the reader
to jump to a type definition.

> [!WARNING]
> In very specific scenarios, enabling this feature may lead to your program getting rejected if you
> rely on rustdoc intentionally not running all semantic analysis passes on function bodies to aid
> with documenting `cfg`-conditional items.
>
> More concretely, rustdoc may choose to type-check bodies if they contain type-dependent paths
> including method calls. This may result in name resolution and type errors getting reported that
> rustdoc would usually suppress.

## `--generate-macro-expansion`: Generate macros expansion toggles in source code

This flag enables the generation of toggles to expand macros in the HTML source code pages.

Source: [`unstable-features`](https://doc.rust-lang.org/1.100.1/rustdoc/unstable-features.html#--generate-link-to-definition-generate-links-on-types-in-source-code).
