# Syntax index: items

[Items](../../items/items.md) are the components of a crate.

| Item                          | Use |
|-------------------------------|-----|
| `mod ident;` `mod ident {…}` | [modules](../../items/modules.md) |
| `use path;`                   | [use declarations](../../items/use-declarations/use-declarations.md) |
| `fn ident(…) {…}`             | [functions](../../items/functions/functions.md) |
| `type Type = Type;`           | [type aliases](../../items/type-aliases.md) |
| `struct ident {…}`            | [structs](../../items/structs.md) |
| `enum ident {…}`              | [enumerations](../../items/enumerations/enum-syntax-and-constructors.md) |
| `union ident {…}`             | [unions](../../items/unions/unions.md) |
| `trait ident {…}`             | [traits](../../items/traits/traits.md) |
| `impl Type {…}` `impl Type for Trait {…}` | [implementations](../../items/implementations/implementations.md) |
| `const ident = expr;`         | [constant items](../../items/constant-items/constant-items.md) |
| `static ident = expr;`        | [static items](../../items/static-items/static-items.md) |
| `extern "C" {…}`              | [external blocks](../../items/external-blocks/external-blocks.md) |
| `fn ident<…>(…) …` `struct ident<…> {…}` `enum ident<…> {…}` `impl<…> Type<…> {…}` | [generic definitions](../../items/generic-parameters/generic-parameters.md) |

Source: [`syntax-index`](https://doc.rust-lang.org/1.100.1/reference/syntax-index.html#items).
