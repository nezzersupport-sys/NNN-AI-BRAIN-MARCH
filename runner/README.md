# Public Runner Contract

The public runner is intentionally stateless and limited to non-sensitive tasks.

## Allowed
- Python syntax and unit tests
- Prompt structure validation when the prompt is public and explicitly supplied
- Workflow packaging and metadata checks
- Model-card/license metadata checks using public sources
- CPU-only preprocessing that does not require private inputs

## Not allowed
- Private repository checkout using a broadly scoped token
- Secrets in workflow_dispatch inputs
- Private prompts or user images in logs/artifacts
- Claims that CPU-only Actions runs are GPU image generation

## GPU execution
A separate GPU runtime must be selected and connected explicitly. GitHub standard public runners are not a GPU service. Any third-party GPU provider must be reviewed for free-tier limits, data handling, and cost before use.
