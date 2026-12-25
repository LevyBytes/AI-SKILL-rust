# Named entities without a namespace: fields and use declarations

r[names.namespaces.without]

r[names.namespaces.without.intro]
The following entities have explicit names, but the names are not a part of any specific namespace.

## Fields

r[names.namespaces.without.fields]
Even though struct, enum, and union fields are named, the named fields do not live in an explicit namespace. They can only be accessed via a [field expression](../statements-and-expressions/expressions/field-access-expressions.md), which only inspects the field names of the specific type being accessed.

## Use declarations

r[names.namespaces.without.use]
A [use declaration](../items/use-declarations/use-declarations.md) has named aliases that it imports into scope, but the `use` item itself does not belong to a specific namespace. Instead, it can introduce aliases into multiple namespaces, depending on the item kind being imported.

Source: [`namespaces`](https://doc.rust-lang.org/1.100.1/reference/names/namespaces.html#named-entities-without-a-namespace).
