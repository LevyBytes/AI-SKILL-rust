# Name resolution: general rules, primary and type-relative stages

## Name resolution

r[names.resolution]

r[names.resolution.intro]
_Name resolution_ is the process of tying paths and other identifiers to the declarations of those entities. Names are segregated into different [namespaces](../namespaces.md), allowing entities in different namespaces to share the same name without conflict. Each name is valid within a [scope](../scopes/item-scopes.md), or a region of source text where that name may be referenced. Access to a name may be restricted based on its [visibility](../visibility-and-privacy.md).

Name resolution is split into three stages throughout the compilation process. The first stage, *expansion-time resolution*, resolves all [`use` declarations](../../items/use-declarations/use-declarations.md) and [macro invocations](../../macros/where-macros-can-be-invoked.md). The second stage, *primary resolution*, resolves all names that have not yet been resolved and that do not depend on type information to resolve. The last stage, *type-relative resolution*, resolves the remaining names once type information is available.

> [!NOTE]
> Expansion-time resolution is also known as *early resolution*. Primary resolution is also known as *late resolution*.

## General

r[names.resolution.general]

r[names.resolution.general.intro]
The rules within this section apply to all stages of name resolution.

### Scopes

r[names.resolution.general.scopes]

r[names.resolution.general.scopes.intro]

> [!NOTE]
> This is a placeholder for future expansion about resolution of names within various scopes.

## Primary name resolution

r[names.resolution.primary]

> [!NOTE]
> This is a placeholder for future expansion about primary name resolution.

## Type-relative resolution

r[names.resolution.type-relative]

> [!NOTE]
> This is a placeholder for future expansion about type-dependent resolution.

Source: [`name-resolution`](https://doc.rust-lang.org/1.100.1/reference/names/name-resolution.html).
