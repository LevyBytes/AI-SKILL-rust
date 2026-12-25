# Supported debuggers: GDB's Rust expression parser and extensions

## Rust expression parser

To be able to show debug output, we need an expression parser.
This (GDB) expression parser is written in [Bison](https://www.gnu.org/software/bison/),
and can parse only a subset of Rust expressions.
GDB parser was written from scratch and has no relation to any other parser,
including that of rustc.

GDB has Rust-like value and type output.
It can print values and types in a way that look like Rust syntax in the output.
Or when you print a type as [ptype](https://ftp.gnu.org/old-gnu/Manuals/gdb/html_node/gdb_109.html) in GDB,
it also looks like Rust source code.
Checkout the documentation in the [manual for GDB/Rust](https://sourceware.org/gdb/onlinedocs/gdb/Rust.html).

## Parser extensions

Expression parser has a couple of extensions in it to facilitate features that you cannot do
with Rust.
Some limitations are listed in the [manual for GDB/Rust](https://sourceware.org/gdb/onlinedocs/gdb/Rust.html).
There is some special code in the DWARF reader in GDB to support the extensions.

A couple of examples of DWARF reader support needed are as follows:

1. Enum: Needed for support for enum types.
   The Rust compiler writes the information about enum into DWARF,
   and GDB reads the DWARF to understand where is the tag field,
   or if there is a tag field,
   or if the tag slot is shared with non-zero optimization etc.

2. Dissect trait objects: DWARF extension where the trait object's description in the DWARF
   also points to a stub description of the corresponding vtable which in turn points to the
   concrete type for which this trait object exists.
   This means that you can do a `print *object`
   for that trait object, and GDB will understand how to find the correct type of the payload in
   the trait object.

**TODO**: Figure out if the following should be mentioned in the GDB-Rust document rather than
this guide page so there is no duplication.
This is regarding the following comments:

[This comment by Tom](https://github.com/rust-lang/rustc-dev-guide/pull/316#discussion_r284027340)

> gdb's Rust extensions and limitations are documented in the gdb manual:
https://sourceware.org/gdb/onlinedocs/gdb/Rust.html -- however, this neglects to mention that
gdb convenience variables and registers follow the gdb $ convention, and that the Rust parser
implements the gdb @ extension.

[This question by Aman](https://github.com/rust-lang/rustc-dev-guide/pull/316#discussion_r285401353)

> @tromey do you think we should mention this part in the GDB-Rust document rather than this
document so there is no duplication etc.?

Source: [`debugging-support-in-rustc`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debugging-support-in-rustc.md#gdb).
