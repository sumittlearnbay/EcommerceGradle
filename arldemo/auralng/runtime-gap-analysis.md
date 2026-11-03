# Runtime and VM Gap Analysis

This report focuses on the `aura-avm` crate, its execution engine, and its interaction with the bytecode format.

---

## 1. Hardcoded Function Dispatch

The VM's function call mechanism is not a generic dispatch system. It's a hardcoded `if/else if` block that checks for specific function names as strings.

- **File**: `aura-avm/src/lib.rs:285-325`
- **Evidence**: The `Opcode::Call` handler explicitly checks for `"println"`, `"toString"`, `"show"`, `"size"`, and `"printRank"`.
- **Impact**: This is a major scalability bottleneck. Every new built-in function requires modifying the VM's core execution loop. It also prevents user-defined functions from overriding built-in functions.

---

## 2. Mocked Enterprise Features

The VM advertises several enterprise features that are nothing more than `println!` statements. This is highly misleading and creates a false impression of the project's maturity.

- **File**: `aura-avm/src/lib.rs`
- **ORM/SQLite**: Prints `"CREATE TABLE..."` but never interacts with the `rusqlite` dependency.
  - **Evidence**: `aura-avm/src/lib.rs:70`
- **Telemetry**: Prints `"Initializing OpenTelemetry..."` with no actual implementation.
  - **Evidence**: `aura-avm/src/lib.rs:78`
- **Async/Tokio**: The `tokio` dependency is included but completely unused. The entire VM execution is synchronous.
  - **Evidence**: `aura-avm/Cargo.toml:8`

---

## 3. Unsafe `unwrap()` Usage

The VM is littered with `unwrap()` calls, making it susceptible to panics if it encounters malformed or unexpected bytecode. A production-ready VM must be resilient to such failures.

- **File**: `aura-avm/src/lib.rs`
- **Evidence**:
  - `evaluation_stack.pop().unwrap()` is used in all arithmetic and logic opcodes. A `LoadConst` followed by an `Add` would panic the VM.
    - **Example**: `aura-avm/src/lib.rs:164`
  - `bincode::deserialize(&buffer).map_err(...)` is good, but the rest of the VM does not follow this pattern.

---

## 4. Inefficient Cloning

The VM clones data structures frequently, which can lead to performance issues.

- **File**: `aura-avm/src/lib.rs`
- **Evidence**:
  - `self.program = program.clone()`: The entire `BytecodeProgram` is cloned at the start of execution. | `aura-avm/src/lib.rs:64`
  - `func.instructions.clone()`: Instructions are cloned for every function call. | `aura-avm/src/lib.rs:91`
  - `val.clone()`: Values are cloned when loaded from variables or constants. | `aura-avm/src/lib.rs:110, 126`

---

## 5. Lack of Sandboxing

The VM executes in the same process as the host application with no security restrictions. The `File::open` and `file.read_to_end` calls in the `execute` method are a significant security risk.

- **File**: `aura-avm/src/lib.rs:59-61`
- **Impact**: A malicious bytecode file could be crafted to read sensitive files from the host system (e.g., `/etc/passwd`, SSH keys). The VM provides no protection against this.

---

## 6. Missing Runtime Validation

The VM does not validate the bytecode it receives. It assumes the bytecode is well-formed.

- **Impact**: This can lead to the panics described above, but also more subtle bugs. For example, a `Jump` opcode could point to an invalid instruction index, causing an out-of-bounds panic. The VM should have a verification step before execution.
- **Example**: The `Jump(offset)` handler directly sets `frame.ip = *offset;` without checking if the offset is within the bounds of the instruction vector. | `aura-avm/src/lib.rs:204`
