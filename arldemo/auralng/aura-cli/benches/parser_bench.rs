use criterion::{black_box, criterion_group, criterion_main, Criterion};
use aura_cli::parsing::{legacy_parser, pest_parser};

fn generate_large_source_file(lines: usize) -> String {
    let mut source = String::new();
    for i in 0..lines {
        source.push_str(&format!("let var_{} = {};\n", i, i));
    }
    source
}

fn benchmark_parsers(c: &mut Criterion) {
    let large_source = generate_large_source_file(1000);

    let mut group = c.benchmark_group("Parser Benchmarks");

    group.bench_function("Legacy Parser (1k lines)", |b| {
        b.iter(|| legacy_parser::run_legacy_parser(black_box(&large_source)))
    });

    group.bench_function("Pest Parser (1k lines)", |b| {
        b.iter(|| pest_parser::run_pest_parser(black_box(&large_source)))
    });

    group.finish();
}

criterion_group!(benches, benchmark_parsers);
criterion_main!(benches);
