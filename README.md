# Seedance 2.6 MCP Server

[![Powered by MuAPI](https://img.shields.io/badge/Powered%20by-MuAPI-6366f1?style=flat-square)](https://muapi.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![MCP compatible](https://img.shields.io/badge/MCP-compatible-green?style=flat-square)](https://modelcontextprotocol.io)

> **Status:** Seedance 2.6 is live on [MuAPI](https://muapi.ai/seedance-2.6): text-to-video, image-to-video, first and last frame, reference-to-video, video edit and video extend at 720p, 1080p and 4K, with 4-30 second clips and native audio.

A focused [Model Context Protocol](https://modelcontextprotocol.io) server for the **Seedance 2.6 API** through [MuAPI](https://muapi.ai/seedance-2.6), for Claude, Cursor, Windsurf and any MCP client. Get a key at [muapi.ai/access-keys](https://muapi.ai/access-keys).

## Included tools

| Tool | MuAPI endpoint | Purpose |
| --- | --- | --- |
| `seedance_2_6_text_to_video` | `seedance-2.6-intl-text-to-video` | Video from a text prompt |
| `seedance_2_6_image_to_video` | `seedance-2.6-intl-image-to-video` | Animate one image |
| `seedance_2_6_first_last_frame` | `seedance-2.6-intl-first-last-frame` | Transition between a first and a last frame |
| `seedance_2_6_reference_to_video` | `seedance-2.6-intl-reference-to-video` | Guide with image, video and audio references |
| `seedance_2_6_video_edit` | `seedance-2.6-intl-video-edit` | Restyle or change an existing video (keeps source length) |
| `seedance_2_6_video_extend` | `seedance-2.6-intl-video-extend` | Continue an existing video from its last frame |
| `muapi_predict_result` | | Poll a prediction by `request_id` |
| `muapi_account_balance` | | Read MuAPI credit balance |

Every generation tool takes `resolution` (`720p`, `1080p` or `4k`, default `720p`), `duration` (4-30 seconds, default 5; not used by edit), `generate_audio` and `seed`. `tier` selects the route: `intl` (default, `seedance-2.6-intl-*`), `standard` (`seedance-2.6-*`) or `spicy` (`seedance-2.6-spicy-*`, the same six workflows with relaxed content moderation, priced 15% higher).

Endpoint IDs can be overridden with `SEEDANCE26_T2V_ENDPOINT`, `SEEDANCE26_I2V_ENDPOINT`, `SEEDANCE26_FLF_ENDPOINT`, `SEEDANCE26_REF_ENDPOINT`, `SEEDANCE26_EDIT_ENDPOINT` and `SEEDANCE26_EXTEND_ENDPOINT` (add a `_STANDARD` or `_SPICY` suffix for those tiers).

## Pricing

| Resolution | Per second, no reference video | Per second, with reference/source video |
| --- | --- | --- |
| 720p | ~~$0.38/s~~ **$0.361/s** | ~~$0.23/s~~ **$0.2185/s** |
| 1080p | ~~$0.95/s~~ **$0.9025/s** | ~~$0.575/s~~ **$0.54625/s** |
| 4K | ~~$1.52/s~~ **$1.444/s** | ~~$0.92/s~~ **$0.874/s** |

With reference or source video the lower rate applies to both the billed reference footage (at least 2 seconds per clip, capped at 30 seconds, and at least two thirds of the output length) and the output. Reference images and audio add no charge. Video edit and extend always bill the source video as reference. The `standard` and `intl` tiers carry a standing 5% off (list price struck through above). The `spicy` tier is priced at list x1.15 with no discount: [muapi.ai/seedance-2.6-spicy](https://muapi.ai/seedance-2.6-spicy).

## Quick start

```bash
git clone https://github.com/Anil-matcha/seedance-2.6-mcp.git
cd seedance-2.6-mcp
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export MUAPI_API_KEY=your_muapi_key_here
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

- [Seedance 2.6 on MuAPI](https://muapi.ai/seedance-2.6) — landing page and pricing
- [Seedance 2.6 Spicy on MuAPI](https://muapi.ai/seedance-2.6-spicy) — relaxed-moderation tier, same six modes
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
