# Debugging support lecture: DWARF and `rustc`

[DWARF](http://dwarfstd.org) is the standard way compilers generate debugging information that debuggers read.
It is _the_ debugging format on macOS and Linux.
It is a multi-language and extensible format,
and is mostly good enough for Rust's purposes.
Hence, the current implementation reuses DWARF's concepts.
This is true even if some of the concepts in DWARF do not align with Rust semantically because,
generally, there can be some kind of mapping between the two.

We have some DWARF extensions that the Rust compiler emits and the debuggers understand that
are _not_ in the DWARF standard.

* Rust compiler will emit DWARF for a virtual table, and this `vtable` object will have a
  `DW_AT_containing_type` that points to the real type.
  This lets debuggers dissect a trait object pointer to correctly find the payload.
  Here is an example of such a DIE, from a test case in the gdb repository:

  ```asm
  <1><1a9>: Abbrev Number: 3 (DW_TAG_structure_type)
     <1aa>   DW_AT_containing_type: <0x1b4>
     <1ae>   DW_AT_name        : (indirect string, offset: 0x23d): vtable
     <1b2>   DW_AT_byte_size   : 0
     <1b3>   DW_AT_alignment   : 8
  ```

* The other extension is that the Rust compiler can emit a tagless discriminated union.
  See [DWARF feature request](http://dwarfstd.org/ShowIssue.php?issue=180517.2) for this item.

## Current limitations of DWARF

* Traits - require a bigger change than normal to DWARF, on how to represent Traits in DWARF.
* DWARF provides no way to differentiate between Structs and Tuples.
  Rust compiler emits
fields with `__0` and debuggers look for a sequence of such names to overcome this limitation.
For example, in this case the debugger would look at a field via `x.__0` instead of `x.0`.
This is resolved via the Rust parser in the debugger so now you can do `x.0`.

DWARF relies on debuggers to know some information about platform ABI.
Rust does not do that all the time.

Source: [`debugging-support-in-rustc`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debugging-support-in-rustc.md#dwarf-and-rustc).
