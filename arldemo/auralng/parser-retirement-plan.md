# Parser Retirement Plan

This document outlines the plan to completely remove the legacy parser and its associated ad-hoc declaration scanning logic, replacing it with a unified `pest`-based parser that handles the entire source file.

---

## 1. Objective

The goal of this phase is to achieve a **single parser architecture**. The `pest` parser will become the sole authority for parsing AuraLang source code, consuming a full file and producing a complete Abstract Syntax Tree that represents the entire program. This will eliminate all remaining legacy parsing code and its associated technical debt.

## 2. Architectural Changes

### 2.1. New AST Root Node

The current AST, a `Vec<Stmt>`, is insufficient as it cannot represent top-level declarations. A new, more structured AST will be introduced.

**File**: `aura-cli/src/ast.rs`

**New Structures**:
```rust
// The new root of our AST
#[derive(Debug, PartialEq)]
pub struct Program {
    pub declarations: Vec<Declaration>,
}

// Represents any top-level item
#[derive(Debug, Clone, PartialEq)]
pub enum Declaration {
    Function(FunctionDecl),
    Struct(StructDecl),
    Module(ModuleDecl),
    // Placeholders for future expansion
    // Enum(EnumDecl),
    // Trait(TraitDecl),
}

// Detailed declaration structs
#[derive(Debug, Clone, PartialEq)]
pub struct FunctionDecl {
    pub name: String,
    pub params: Vec<(String, String)>, // (name, type)
    pub return_type: Option<String>,
    pub body: Vec<Stmt>,
}

#[derive(Debug, Clone, PartialEq)]
pub struct StructDecl {
    pub name: String,
    pub fields: Vec<(String, String)>, // (name, type)
}

#[derive(Debug, Clone, PartialEq)]
pub struct ModuleDecl {
    pub name: String,
}
```

### 2.2. Compiler Main Refactoring

The core logic in `compiler_main.rs` will undergo its most significant change, moving from a complex loop to a simple, linear pipeline.

**Current Logic (Simplified)**:
```rust
// in compiler_main.rs
let tokens = lex(source);
let mut program = BytecodeProgram::new();
while i < tokens.len() {
    if tokens[i] == Token::Fn {
        // ... manually parse function signature ...
        let body_tokens = ...;
        let mut parser = legacy_parser::Parser::new(body_tokens);
        // ... parse body ...
    }
    // ... else if for struct, module, etc. ...
}
```

**Target Logic**:
```rust
// in compiler_main.rs
// 1. Parse the entire source file into a complete AST.
let program_ast = pest_parser::parse_file(source)?;

// 2. Pass the AST to the code generator.
let bytecode_program = codegen::generate_bytecode(program_ast)?;

// 3. Serialize the result.
let serialized = bincode::serialize(&bytecode_program)?;
```

## 3. Implementation Steps

1.  **Update `ast.rs`**: Implement the new `Program` and `Declaration` structs as defined above.
2.  **Update `auralang.pest`**: Modify the top-level `program` rule to parse a sequence of `declaration`s. Add rules for `function_decl`, `struct_decl`, and `module_decl`.
3.  **Update `ast_builder.rs`**:
    -   Create a new public function `build_program_ast` that takes the result of a `pest` parse and returns a `Program`.
    -   Implement builder functions for each declaration type (`build_function_decl`, `build_struct_decl`, etc.).
4.  **Update `pest_parser.rs`**: Change the main entry point `run_pest_parser` to `parse_file`, which will now return a `Result<Program, String>`.
5.  **Refactor `compiler_main.rs`**: Execute the architectural change described in section 2.2. The legacy `while` loop will be completely deleted.
6.  **Update Code Generator**: The `codegen` module will need to be updated to accept a `Program` AST instead of a `Vec<Stmt>`. It will iterate through the `declarations` and process them accordingly.

## 4. Validation Strategy

-   **AST Equivalence**: The regression test suite (`parser_regression.rs`) will be updated. Instead of comparing `Vec<Stmt>`, it will now compare the full `Program` AST produced by the legacy and pest paths.
-   **New Test Cases**: New `.aura` files will be added to the regression suite that contain multiple top-level declarations (e.g., a module, two structs, and three functions) to verify that the parser can handle complete files.
-   **End-to-End Validation**: After the cut-over, the full existing test suite will be run to ensure that the compiler still produces valid, executable bytecode, confirming that no regressions were introduced in the codegen or VM stages.

## 5. Legacy Code Removal

Once the `pest` parser is handling full-file parsing and all validation tests are green, the final cleanup can occur.

1.  Delete `src/parsing/legacy_parser.rs`.
2.  Remove the `--parser` flag and all associated dispatch logic from `compiler_main.rs`.
3.  Remove the legacy parser from the `parsing/mod.rs` file.
4.  Delete the old `lexer.rs` file if it hasn't been already.

This will mark the successful completion of the parser migration.
