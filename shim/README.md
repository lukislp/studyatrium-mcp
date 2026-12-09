# studylife-mcp has moved to studyatrium-mcp

The StudyAtrium MCP server is now published as
[`studyatrium-mcp`](https://pypi.org/project/studyatrium-mcp/). This package contains no code. It
only depends on `studyatrium-mcp`, so existing `pip install studylife-mcp` setups keep working,
but it gets no further releases.

Install the new name instead:

```bash
pipx install studyatrium-mcp   # or: pip install studyatrium-mcp
```

If you installed with pipx, switch over with:

```bash
pipx uninstall studylife-mcp
pipx install studyatrium-mcp
```

The commands (`studylife-mcp`, `studylife-mcp-http`, `studylife-mcp-login`, now also available as
`studyatrium-mcp`, `studyatrium-mcp-http` and `studyatrium-mcp-login`), the import package and
the `STUDYLIFE_*` settings are unchanged. Source: https://github.com/lukislp/studyatrium-mcp
