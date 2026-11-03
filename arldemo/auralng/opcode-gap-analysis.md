# Opcode and Toolchain Gap Analysis

This report identifies gaps between the defined Opcodes, the compiler's ability to generate them, and the VM's ability to execute them.

---

## 1. Missing Opcodes

The `aura-shared` crate lacks opcodes for several fundamental language features:

- **`MapGet`**: To retrieve a value from a map.
- **`SetContains`**: To check for an element in a set.
- **`While` / `Loop`**: A dedicated opcode for `while` loops is needed. The current `Jump` opcodes are insufficient for structured loops.
- **`Break` / `Continue`**: Opcodes to control loop flow.
- **`EnumVariantLoad`**: An opcode to load a specific enum variant onto the stack.

---

## 2. Missing AST Nodes

The AST (`Expr` and `Stmt` enums in `aura-cli/src/compiler_main.rs`) is minimal and lacks representations for most of the language's features.

- **File**: `aura-cli/src/compiler_main.rs:138-148`

**Missing Nodes**:
- `Expr::Match`
- `Expr::EnumLiteral`
- `Stmt::EnumDef`
- `Stmt::TraitDef`
- `Stmt::ImplBlock`
- `Stmt::For`
- `Stmt::While`
- `Stmt::Break`
- `Stmt::Continue`
- `Expr::GenericInstantiation`

---

## 3. Missing Parser Rules

The parser is the biggest bottleneck. It is a simple, hand-written parser that cannot handle the complexity of the Aura language.

- **File**: `aura-cli/src/compiler_main.rs:150-357`

**Missing Rules**:
- **Enums**: The parser has no logic for `enum` definitions or `::` variant access. It hacks `::` into a string literal. (`aura-cli/src/compiler_main.rs:277`)
- **Match**: No parsing logic for `match` blocks.
- **Loops**: No parsing logic for `for` or `while` loops.
- **Traits and Impls**: No parsing logic for `trait` or `impl` blocks.
- **Generics**: No parsing logic for generic type parameters (e.g., `Box<T>`).

---

## 4. Dead Code / Unreachable Code

The VM has handlers for opcodes that the compiler can never generate. This dead code represents a significant disconnect between the two components.

- **File**: `aura-avm/src/lib.rs`

**Unreachable VM Handlers**:
- `Opcode::Match`: `aura-avm/src/lib.rs:241`
- `Opcode::ForLoop`, `Opcode::ForLoopEnd`: `aura-avm/src/lib.rs:256, 265`
- `Opcode::Trait`, `Opcode::Impl`: `aura-avm/src/lib.rs:268, 272`
- `Opcode::Generic`, `Opcode::GenericInstance`: `aura-avm/src/lib.rs:276, 280`

The `rusqlite` and `tokio` dependencies in `aura-avm` are completely unused, adding bloat and a misleading impression of the project's capabilities.
- **File**: `aura-avm/Cargo.toml:8-9`

---

## 5. Hardcoded Runtime Paths

The compiler and VM rely on hardcoded string comparisons and logic instead of a structured, data-driven approach. This makes the system brittle and difficult to extend.

- **Compiler**: The parser has hardcoded checks for collection types (`List`, `Map`, `Set`) and their methods (`add`, `put`, `size`). This approach is not scalable.
  - **File**: `aura-cli/src/compiler_main.rs:236-238, 268-271`
- **VM**: The VM's `Opcode::Call` handler is a large `if/else if` chain that checks for built-in function names as strings (`println`, `toString`, `size`, `printRank`).
  - **File**: `aura-avm/src/lib.rs:285-325`

---

## 6. Production Blockers

- **No Error Handling**: The compiler panics on any syntax error (`panic!`, `unwrap()`, `expect()`). This is unacceptable for any real-world use.
  - **Example**: `aura-cli/src/compiler_main.rs:160` - `self.expect(Token::Assign);`
- **Incomplete Parser**: The parser is the primary blocker. Without a robust parser, no new features can be correctly compiled into bytecode.
- **Security**: The VM is not sandboxed. Malicious bytecode could potentially read files or perform other harmful operations.
- **Single-File Compiler**: The entire lexer, parser, and code generator are in a single 2,000-line file, making it unmaintainable.
