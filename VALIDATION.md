# Verification record

The four notebooks are created to match Chapters 16–19 of the supplied manuscript. They are distinct educational demonstrations, not clinical software. Core code has no paid API requirements; the optional tokenizer and vector-database cells skip gracefully if dependencies are absent.

Run `python tests/validate_notebooks.py` with `nbclient` and `ipykernel` installed to execute all notebooks from top to bottom. Review the result messages in the same session before publication; environment/library version differences may change numerical results. Each notebook has an assertion-based sanity check, but this is not a substitute for independent technical or clinical review.
