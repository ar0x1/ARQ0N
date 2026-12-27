# Pearl Tooling

This directory holds standalone Pearl ecosystem utilities that are useful during
model enablement or validation but are not part of the ARQ0N runtime.

- `model_converter.py` creates experimental Pearl-compatible staging
  checkpoints from raw Hugging Face safetensors models.

Keep user-facing mining commands in `src/arq0n/cli/` and runtime provider
code in `src/arq0n/mining/`. Scripts here should be explicit operational
tools that developers run manually.
