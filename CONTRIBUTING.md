# Contributing

Thank you for helping maintain this catalog.

## Inclusion criteria

A paper must:

1. have a public primary source (normally arXiv or the official proceedings page);
2. accelerate diffusion, flow-matching, or a closely related iterative generative model through computation reuse, caching, forecasting, or cache-aware compression/scheduling;
3. provide enough methodological detail to fill every taxonomy field;
4. not duplicate an existing arXiv identifier or title.

Image/video/3D diffusion, world models, World Action Models, diffusion policies, scientific diffusion, and diffusion language models are in scope when caching or computation reuse directly accelerates inference. Reference caches used only for conditioning, unrelated retrieval caches, and papers known only from a repository name are out of scope.

## Updating the catalog

1. Add one row with its `arxiv_id` and taxonomy/code fields to `Paperlists.csv`.
2. Run the metadata synchronizer; do not type authors or dates manually.
3. Prefer an author-maintained code repository; leave `code_url` empty if none is public.
4. Run:

```bash
python scripts/sync_arxiv_metadata.py
python scripts/validate_catalog.py
python scripts/check_arxiv.py
python scripts/generate_readme.py
git diff --check
```

## Taxonomy guidance

- Bibliographic fields (`title`, `authors`, submission/revision dates, DOI, journal reference, and category) come from arXiv and must not be edited manually.
- `cache_unit`: the object whose computation is skipped or reused, not the block that makes the decision.
- `reuse_mechanism`: direct reuse, delta reuse, interpolation, forecasting, correction, or a learned approximation.
- `policy`: the signal or optimization used to decide refresh/reuse timing.
- `training`: whether the method needs optimization beyond an existing pretrained model.
- Separate multiple values with semicolons.

Avoid copying performance claims into the catalog unless they are necessary for disambiguation and independently checked.
