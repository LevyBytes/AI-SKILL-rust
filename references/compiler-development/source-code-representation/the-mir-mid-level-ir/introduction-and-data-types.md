# MIR: purpose, code locations and data types

## The MIR (Mid-level IR)

MIR is Rust's _Mid-level Intermediate Representation_.
It is constructed from [HIR](../the-hir-high-level-ir/the-hir-and-the-crate-type.md).
MIR was introduced in [RFC 1211](https://rust-lang.github.io/rfcs/1211-mir.html).
It is a radically simplified form of Rust that is used for
certain flow-sensitive safety checks – notably the borrow checker!
– and also for optimization and code generation.

If you'd like a very high-level introduction to MIR, as well as some
of the compiler concepts that it relies on (such as control-flow
graphs and desugaring), you may enjoy the [rust-lang blog post that introduced MIR](https://blog.rust-lang.org/2016/04/19/MIR.html).

## Introduction to MIR

MIR is defined in the [`compiler/rustc_middle/src/mir/`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/index.html) module, but much of the code
that manipulates it is found in [`compiler/rustc_mir_build`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_mir_build/index.html),
[`compiler/rustc_mir_transform`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_mir_transform/index.html), and
[`compiler/rustc_mir_dataflow`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_mir_dataflow/index.html).

Some of the key characteristics of MIR are:

- It is based on a [control-flow graph](../../mir-to-binaries/background-topics/control-flow-graph.md).
- It does not have nested expressions.
- All types in MIR are fully explicit.

## MIR data types

The MIR data types are defined in the [`compiler/rustc_middle/src/mir/`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/index.html) module.
Each of the key concepts mentioned in the previous section
maps in a fairly straightforward way to a Rust type.

The main MIR data type is [`Body`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/struct.Body.html).
It contains the data for a single
function (along with sub-instances of Mir for "promoted constants",
but [you can read about those below](representing-constants.md#promoted-constants)).

- **Basic blocks**: The basic blocks are stored in the field
  [`Body::basic_blocks`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/struct.Body.html#structfield.basic_blocks); this is a vector of [`BasicBlockData`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/struct.BasicBlockData.html) structures.
  Nobody ever references a basic block directly: instead, we pass around [`BasicBlock`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/struct.BasicBlock.html)
  values, which are [newtype'd](../../mir-to-binaries/glossary-and-reading/glossary-types-and-traits.md) indices into this vector.
- **Statements** are represented by the type [`Statement`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/struct.Statement.html).
- **Terminators** are represented by the [`Terminator`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/terminator/struct.Terminator.html).
- **Locals** are represented by a [newtype'd](../../mir-to-binaries/glossary-and-reading/glossary-types-and-traits.md) index type [`Local`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/struct.Local.html).
  The data for a local variable is found in the [`Body::local_decls`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/struct.Body.html#structfield.local_decls) vector.
  There is also a special constant
  [`RETURN_PLACE`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/constant.RETURN_PLACE.html) identifying the special "local" representing the return value.
- **Places** are identified by the struct [`Place`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/struct.Place.html).
  There are a few fields:
  - Local variables like `_1`
  - **Projections**, which are fields or other things that "project out" from a base place.
    These are represented by the [newtype'd](../../mir-to-binaries/glossary-and-reading/glossary-types-and-traits.md) type
    [`ProjectionElem`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/enum.ProjectionElem.html). So e.g. the place `_1.f` is a projection,
    with `f` being the "projection element" and `_1` being the base path.
    `*_1` is also a projection, with the `*` being represented
    by the [`ProjectionElem::Deref`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/enum.ProjectionElem.html#variant.Deref) element.
- **Rvalues** are represented by the enum [`Rvalue`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/enum.Rvalue.html).
- **Operands** are represented by the enum [`Operand`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/mir/enum.Operand.html).

Source: [`mir`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/mir/index.md).
