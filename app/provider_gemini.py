"""Gemini (Google AI) provider for the WaveMaker Generation Agent.

Single agentic loop — Gemini handles multi-step workflows natively,
so we send the full prompt and let it drive tool calls until done.
"""

import json
import os
from pathlib import Path

import google.generativeai as genai
from PIL import Image

from shared import (
    handle_tool,
    tools_gemini,
)


def _make_user_message(text: str, image_paths: list[str]) -> dict:
    """Build a Gemini-format user message with optional images."""
    parts =[]
    for img_path in image_paths:
        img = Image.open(img_path)
        parts.append(img)
    parts.append(text)
    return {"role": "user", "parts": parts}


def run(
    system: str,
    skills: dict,
    text: str,
    image_paths: list[str],
    cfg: dict,
) -> dict:
    """Run a full agentic turn with Gemini.

    Returns token-usage stats dict.
    """
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
    
    # Configure generation parameters to map Claude's max_tokens
    gen_config = {}
    if "max_tokens" in cfg:
        gen_config["max_output_tokens"] = cfg["max_tokens"]

    model = genai.GenerativeModel(
        model_name=cfg["model"],
        tools=tools_gemini(),
        system_instruction=system,
        generation_config=genai.types.GenerationConfig(**gen_config) if gen_config else None,
    )

    # Manage message history statelessly like the Anthropic client
    messages: list[dict] =[_make_user_message(text, image_paths)]

    total_input = total_output = total_cache_write = total_cache_read = api_calls = 0

    while True:
        response = model.generate_content(messages)
        api_calls += 1

        usage = response.usage_metadata
        if usage:
            total_input += usage.prompt_token_count
            total_output += usage.candidates_token_count
            # Gemini tracks cached content specifically if Context Caching API is used
            total_cache_read += getattr(usage, "cached_content_token_count", 0) or 0

        tool_calls = []
        if response.candidates:
            for part in response.candidates[0].content.parts:
                if part.text:
                    print(part.text)
                if part.function_call:
                    tool_calls.append(part.function_call)

        # Break the loop if there are no tool calls (equivalent to stop_reason == "end_turn")
        if not tool_calls:
            break

        # Append assistant's response to the message history
        messages.append(response.candidates[0].content)

        tool_responses =[]
        for tc in tool_calls:
            args = {k: v for k, v in tc.args.items()}
            tag = json.dumps(args, ensure_ascii=False)[:80]
            print(f"  -> {tc.name}({tag})")
            
            result = handle_tool(tc.name, args, skills)
            
            tool_responses.append(
                genai.protos.Part(
                    function_response=genai.protos.FunctionResponse(
                        name=tc.name,
                        response={"result": result}
                    )
                )
            )

        # Append tool results as the next user message
        messages.append({"role": "user", "parts": tool_responses})

    return {
        "api_calls": api_calls,
        "input": total_input,
        "output": total_output,
        "cache_write": total_cache_write,
        "cache_read": total_cache_read,
    }