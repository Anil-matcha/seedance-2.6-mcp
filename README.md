# Seedance 2.6 MCP Server

[![Powered by MuAPI](https://img.shields.io/badge/Powered%20by-MuAPI-6366f1?style=flat-square)](https://muapi.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![MCP compatible](https://img.shields.io/badge/MCP-compatible-green?style=flat-square)](https://modelcontextprotocol.io)

> ⚠️ **Status (December 11, 2026): Seedance 2.6 is not released.** ByteDance has not officially announced it, and there is no public API, release date or pricing. Reported-but-unconfirmed specs (from a [Renoise announcement](https://renoise.ai/models/seedance-2-6)): single takes up to 45 seconds and up to 70 reference inputs. The `seedance-2.6-*` endpoint IDs in this project are **placeholders** and will not work until MuAPI adds them. Today you can use the live Seedance 2.5 endpoints by overriding the endpoint IDs (below). Track status at [muapi.ai/seedance-2.6](https://muapi.ai/seedance-2.6).

A focused [Model Context Protocol](https://modelcontextprotocol.io) server for the **Seedance 2.6 API** through [MuAPI](https://muapi.ai/seedance-2.6), for Claude, Cursor, Windsurf and any MCP client. Get a key at [muapi.ai/access-keys](https://muapi.ai/access-keys).

## Included tools

| Tool | MuAPI endpoint (placeholder) | Purpose |
| --- | --- | --- |
| `seedance_2_6_text_to_video` | `seedance-2.6-text-to-video` | Video from a text prompt |
| `seedance_2_6_image_to_video` | `seedance-2.6-image-to-video` | Animate one image |
| `seedance_2_6_reference_to_video` | `seedance-2.6-reference-to-video` | Guide with image, video and audio references |
| `muapi_predict_result` | | Poll a prediction by `request_id` |
| `muapi_account_balance` | | Read MuAPI credit balance |

Endpoint IDs are set with `SEEDANCE26_T2V_ENDPOINT`, `SEEDANCE26_I2V_ENDPOINT` and `SEEDANCE26_REF_ENDPOINT`. Defaults are the placeholder `seedance-2.6-*` IDs; point them at `seedance-2.5-text-to-video` / `seedance-2.5-image-to-video` to use the live model today.

## Quick start

```bash
git clone https://github.com/Anil-matcha/seedance-2.6-mcp.git
cd seedance-2.6-mcp
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export MUAPI_API_KEY=your_muapi_key_here
# optional: use live Seedance 2.5 until 2.6 ships
export SEEDANCE26_T2V_ENDPOINT=seedance-2.5-text-to-video
export SEEDANCE26_I2V_ENDPOINT=seedance-2.5-image-to-video
python mcp_stdio.py
```

## Claude Code

```bash
claude mcp add seedance-2.6 -- python /absolute/path/to/seedance-2.6-mcp/mcp_stdio.py
```

## Cursor, Windsurf, Claude Desktop

```json
{
  "mcpServers": {
    "seedance-2.6": {
      "command": "python",
      "args": ["/absolute/path/to/seedance-2.6-mcp/mcp_stdio.py"],
      "env": { "MUAPI_API_KEY": "${MUAPI_API_KEY}" }
    }
  }
}
```

## HTTP bridge and Docker

```bash
python mcp_server.py   # http://localhost:8000/docs
docker build -t seedance-2.6-mcp . && docker run --rm -p 8000:8000 -e MUAPI_API_KEY="$MUAPI_API_KEY" seedance-2.6-mcp
```

## Development

```bash
python -m unittest discover -s tests -v
```

## Related projects

- [Seedance 2.6 on MuAPI](https://muapi.ai/seedance-2.6) — landing page and launch status
- [MuAPI video generation guide](https://muapi.ai/docs/video-generation) — shared async workflow
- [MuAPI API keys](https://muapi.ai/access-keys) — create a key
- [Seedance-2.6-API](https://github.com/Anil-matcha/Seedance-2.6-API) — Python guide
- [seedance-2.6-mcp](https://github.com/Anil-matcha/seedance-2.6-mcp) — MCP server
- [seedance-2.6-comfyui](https://github.com/Anil-matcha/seedance-2.6-comfyui) — ComfyUI nodes
- [n8n-nodes-seedance26](https://github.com/Anil-matcha/n8n-nodes-seedance26) — n8n node
- [Seedance-3-API](https://github.com/Anil-matcha/Seedance-3-API) — Seedance 3 project
- [awesome-seedance-2.5-api-prompts](https://github.com/Anil-matcha/awesome-seedance-2.5-api-prompts) — Seedance 2.5 prompts
- [awesome-ai-video-models](https://github.com/Anil-matcha/awesome-ai-video-models) — video model hub

<sub>Keywords: Seedance 2.6 MCP, Seedance 2.6 MCP server, Seedance 2.6 API, Seedance 2.6 Claude, Seedance 2.6 Cursor.</sub>

> ⚠️ Output must comply with MuAPI's and the underlying provider's terms and applicable law.

## License

MIT. See [LICENSE](LICENSE).
