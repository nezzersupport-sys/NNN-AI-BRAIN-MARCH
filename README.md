# NNN AI BRAIN MARCH — Public Runner

Public, stateless automation companion for the private `NNN-AI-BRAIN` knowledge base.

## What this repository does
- Runs safe public GitHub Actions workflows on standard GitHub-hosted CPU runners.
- Validates public workflow code and non-sensitive metadata.
- Hosts reusable automation scaffolding and runtime diagnostics.

## What it does not do
- It does not contain the private knowledge base.
- It must not receive private prompts, private files, credentials, or personal data.
- Standard GitHub-hosted runners do not provide a dedicated GPU for diffusion generation.
- Free public runner usage does not mean unlimited GPU, unlimited storage, or unlimited artifact retention.

## Security boundary
Treat every workflow and log in this public repository as public. Do not add a token that grants access to the private repository to workflows that execute code from this public repository. Do not checkout the private repository from a public workflow using a broad personal access token.

## Current state
A CPU-only self-test workflow is provided to verify that public Actions execution is configured. It does not generate images.
