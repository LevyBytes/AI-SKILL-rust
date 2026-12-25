# Glossary: names, paths and items: entity, name, namespace, path, prelude, scope, associated and inherent items, crate, module, syntax tree and ABI

## Entity

An [*entity*](../../names/names-and-explicitly-declared-entities.md) is a language construct that can be referred to in some way within the source program, usually via a [path](../../names/paths/simple-paths.md). Entities include [types](../../type-system/types/types.md), [items](../../items/items.md), [generic parameters](../../items/generic-parameters/generic-parameters.md), [variable bindings](../../patterns/patterns.md), [loop labels](../../lexical-structure/lifetimes-and-loop-labels.md#lifetimes-and-loop-labels), [lifetimes](../../lexical-structure/lifetimes-and-loop-labels.md#lifetimes-and-loop-labels), [fields](../../statements-and-expressions/expressions/field-access-expressions.md), [attributes](../../attributes/attributes.md), and [lints](../../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

## Name

A [*name*](../../names/names-and-explicitly-declared-entities.md) is an [identifier](../../lexical-structure/identifiers.md) or [lifetime or loop label](../../lexical-structure/lifetimes-and-loop-labels.md#lifetimes-and-loop-labels) that refers to an [entity](#entity). A *name binding* is when an entity declaration introduces an identifier or label associated with that entity. [Paths](../../names/paths/simple-paths.md), identifiers, and labels are used to refer to an entity.

## Name resolution

[*Name resolution*](../../names/name-resolution/stages-of-name-resolution.md) is the compile-time process of tying [paths](../../names/paths/simple-paths.md), [identifiers](../../lexical-structure/identifiers.md), and [labels](../../lexical-structure/lifetimes-and-loop-labels.md#lifetimes-and-loop-labels) to [entity](#entity) declarations.

## Namespace

A *namespace* is a logical grouping of declared [names](#name) based on the kind of [entity](#entity) the name refers to. Namespaces allow the occurrence of a name in one namespace to not conflict with the same name in another namespace.

Within a namespace, names are organized in a hierarchy, where each level of the hierarchy has its own collection of named entities.

## Path

A [*path*](../../names/paths/simple-paths.md) is a sequence of one or more path segments used to refer to an [entity](#entity) in the current scope or other levels of a [namespace](#namespace) hierarchy.

## Prelude

Prelude, or The Rust Prelude, is a small collection of items - mostly traits - that are imported into every module of every crate. The traits in the prelude are pervasive.

## Scope

A [*scope*](../../names/scopes/item-scopes.md) is the region of source text where a named [entity](#entity) may be referenced with that name.

## Associated item

An associated item is an item that is associated with another item. Associated items are defined in [implementations](../../items/implementations/implementations.md) and declared in [traits](../../items/traits/traits.md). Only functions, constants, and type aliases can be associated. Contrast to a [free item](#free-item).

## Free item

An [item](../../items/items.md) that is not a member of an [implementation](../../items/implementations/implementations.md), such as a *free function* or a *free const*. Contrast to an [associated item](#associated-item).

## Inherent implementation

An [implementation](../../items/implementations/implementations.md) that applies to a nominal type, not to a trait-type pair. [More](../../items/implementations/inherent-implementations.md#inherent-implementations).

## Inherent method

A [method](../../items/associated-items/methods-and-the-type-of-self.md) defined in an [inherent implementation](../../items/implementations/inherent-implementations.md#inherent-implementations), not in a trait implementation.

## Nominal types

Types that can be referred to by a path directly. Specifically [enums](../../items/enumerations/enum-syntax-and-constructors.md), [structs](../../items/structs.md), [unions](../../items/unions/unions.md), and [trait object types](../../type-system/types/trait-objects.md).

## Abstract syntax tree

r[glossary.ast]

An ‘abstract syntax tree’, or ‘AST’, is an intermediate representation of the structure of the program when the compiler is compiling it.

## Application binary interface (ABI)

r[glossary.abi]

An *application binary interface* (ABI) defines how compiled code interacts with other compiled code. With [`extern` blocks](../../items/external-blocks/external-blocks.md) and [`extern fn`](../../items/functions/extern-function-qualifier.md), *ABI strings* affect:

- **Calling convention**: How function arguments are passed, values are returned (e.g., in registers or on the stack), and who is responsible for cleaning up the stack.
- **Unwinding**: Whether stack unwinding is allowed. For example, the `"C-unwind"` ABI allows unwinding across the FFI boundary, while the `"C"` ABI does not.

## Crate

A crate is the unit of compilation and linking. There are different [types of crates](../../crate-types-and-linkage.md), such as libraries or executables. Crates may link and refer to other library crates, called external crates. A crate has a self-contained tree of [modules](../../items/modules.md), starting from an unnamed root module called the crate root. [Items](../../items/items.md) may be made visible to other crates by marking them as public in the crate root, including through [paths](../../names/paths/simple-paths.md) of public modules. [More](../../crates-and-source-files.md).

## Module

A module is a container for zero or more [items](../../items/items.md). Modules are organized in a tree, starting from an unnamed module at the root called the crate root or the root module. [Paths](../../names/paths/simple-paths.md) may be used to refer to items from other modules, which may be restricted by [visibility rules](../../names/visibility-and-privacy.md). [More](../../items/modules.md)

Source: [`glossary`](https://doc.rust-lang.org/1.100.1/reference/glossary.html#entity).
