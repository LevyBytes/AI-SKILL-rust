# Debug info tests: serializing `TargetData`

## Implementation: Ser/De

`TargetData` is converted to a dictionary with `dataclasses.asdict`, and is serialized with Python's
built-in JSON library.
When testing, the data is read into a `dict`, converted to a `TargetData`,
and stored in the top level `INPUT_DATA` variable.
The current deserialization logic should be resilient to changes in the schema,
but requires that all fields contain ONLY types that can be
directly serialized/deserialized by `json.dumps`.
The acceptable types are those that make up
[`common.JsonType`](https://github.com/rust-lang/rust/blob/bf9944f0b8006b152ef4d5f408ae75a0dde3d044/src/etc/lldb_batchmode/common.py#L17)

Since the serialization/deserialization is decoupled from the debugger logic, we can easily switch
to an alternative format if we find a better alternative to json.

The conversion logic from the debugger's internal representation to our schema classes lives in
`from_$DEBUGGER.py`.

Once imported, `common` automatically deserializes any existing input data and [stores it in the
global variable `INPUT_DATA`](https://github.com/rust-lang/rust/blob/bf9944f0b8006b152ef4d5f408ae75a0dde3d044/src/etc/lldb_batchmode/common.py#L523).
This data is what we test against.

> [!NOTE]
> Special care was taken to prevent `lldb_batchmode` from importing `common` unless a `repr` command
> was actually processed. This saves us from reading/writing input data for tests that don't need
> it.

### Format minutae

Since type information is unique and unchanging once the debug session has begun, types are only
stored once at the top level, and are referred to by name everywhere else.

Pointer values change from run to run.
To prevent mismatches, pointer variables do not store their value.
This is equivalent to the wildcard `[...]` used in `-check` directives.

`BlessMetadata` is included in `TargetData`, but is not tested against.
It exists solely as a record of how the test data was generated,
to help in diagnosing issues that may occur due to Python or the debugger changing versions.

Source: [`testing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/testing.md#serde).
