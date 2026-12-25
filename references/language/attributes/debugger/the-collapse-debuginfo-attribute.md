# The `collapse_debuginfo` attribute

r[attributes.debugger.collapse_debuginfo]

r[attributes.debugger.collapse_debuginfo.intro]
The *`collapse_debuginfo` [attribute](../attributes.md)* controls whether code locations from a macro definition are collapsed into a single location associated with the macro's call site when generating debuginfo for code calling this macro.

> [!EXAMPLE]
> ```rust
> #[collapse_debuginfo(yes)]
> macro_rules! example {
>     () => {
>         println!("hello!");
>     };
> }
> ```
>
> When using a debugger, invoking the `example` macro may appear as though it is calling a function. That is, when you step to the invocation site, it may show the macro invocation rather than the expanded code.

r[attributes.debugger.collapse_debuginfo.syntax]
The syntax for the `collapse_debuginfo` attribute is:

```grammar,attributes
@root CollapseDebuginfoAttribute -> `collapse_debuginfo` `(` CollapseDebuginfoOption `)`

CollapseDebuginfoOption ->
      `yes`
    | `no`
    | `external`
```

r[attributes.debugger.collapse_debuginfo.allowed-positions]
The `collapse_debuginfo` attribute may only be applied to a [`macro_rules` definition](../../macros/macros-and-macro-rules-syntax.md).

r[attributes.debugger.collapse_debuginfo.duplicates]
The `collapse_debuginfo` attribute may used only once on a macro.

r[attributes.debugger.collapse_debuginfo.options]
The `collapse_debuginfo` attribute accepts these options:

- `#[collapse_debuginfo(yes)]` --- Code locations in debuginfo are collapsed.
- `#[collapse_debuginfo(no)]` --- Code locations in debuginfo are not collapsed.
- `#[collapse_debuginfo(external)]` --- Code locations in debuginfo are collapsed only if the macro comes from a different crate.

r[attributes.debugger.collapse_debuginfo.default]
The `external` behavior is the default for macros that don't have this attribute unless they are built-in macros. For built-in macros the default is `yes`.

> [!NOTE]
> `rustc` has a [`-C collapse-macro-debuginfo`](../../../compiler/command-line-arguments/codegen-options/debuginfo-split-debuginfo-and-strip.md#collapse-macro-debuginfo) CLI option to override both the default behavior and the values of any `#[collapse_debuginfo]` attributes.

Source: [`debugger`](https://doc.rust-lang.org/1.100.1/reference/attributes/debugger.html#the-collapse_debuginfo-attribute).
