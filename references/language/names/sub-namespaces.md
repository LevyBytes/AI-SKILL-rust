# Sub-namespaces of the macro namespace

r[names.namespaces.sub-namespaces]

r[names.namespaces.sub-namespaces.intro]
The macro namespace is split into two sub-namespaces: one for [bang-style macros](../macros/macros-and-macro-rules-syntax.md) and one for [attributes](../attributes/attributes.md). When an attribute is resolved, any bang-style macros in scope will be ignored. And conversely resolving a bang-style macro will ignore attribute macros in scope. This prevents one style from shadowing another.

For example, the [`cfg` attribute](../conditional-compilation/the-cfg-attribute.md) and the [`cfg` macro](../conditional-compilation/the-cfg-macro.md#the-cfg-macro) are two different entities with the same name in the macro namespace, but they can still be used in their respective context.

> [!NOTE]
> `use` imports still cannot create duplicate bindings of the same name in a module or block, regardless of sub-namespace.
>
> ```rust,ignore
> #[macro_export]
> macro_rules! mymac {
>     () => {};
> }
>
> use myattr::mymac; // error[E0252]: the name `mymac` is defined multiple times.
> ```

Source: [`namespaces`](https://doc.rust-lang.org/1.100.1/reference/names/namespaces.html#sub-namespaces).
