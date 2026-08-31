# Ask Helena Public Knowledge for Dify

Official Helena Bioinformatics tools for source-cited public product and company
knowledge. The plugin does not answer from model memory when evidence is absent.

- Website: https://www.helena.bio
- Public source: https://github.com/helena-bioinformatics/ask-helena-mcp

No credentials are required.

## Install

Download `dist/ask-helena-public-knowledge-0.1.0.difypkg` and its `.sha256`
sidecar. Verify the archive, then in Dify open **Plugins**, choose **Install
plugin from local file**, and select the `.difypkg` file.

Rebuild reproducibly with Dify CLI `0.6.10`:

```bash
dify plugin package integrations/dify \
  -o ask-helena-public-knowledge-0.1.0.difypkg
```
