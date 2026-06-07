import asyncio
import logging
import httpx

logging.getLogger("httpx").setLevel(logging.WARNING)
from opencode_ai import AsyncClient

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

handler = logging.root.handlers[0]
handler.terminator = ""


def get_session_id(event) -> str | None:
    etype = event.type
    
    if etype == 'message.part.updated':
        part = getattr(event.properties, 'part', None)
        if part:
            return getattr(part, 'session_id', None)
        return None
    
    if etype == 'message.part.delta':
        props = event.properties
        if isinstance(props, dict):
            return props.get('sessionID') or props.get('session_id')
        return getattr(props, 'session_id', None)
    
    props = event.properties
    if isinstance(props, dict):
        return props.get('sessionID') or props.get('session_id')
    return getattr(props, 'session_id', None)


async def main():
    client = AsyncClient(base_url="http://localhost:8020/")

    logger.info("Creating session...\n")
    session = await client.session.create()
    session_id = session.id
    logger.info(f"Session: {session_id}\n\n")

    logger.info("Sending prompt...\n")
    resp = await client.session.execution.with_raw_response.prompt_async(
        session_id,
        model={"provider_id": "Litellm", "model_id": "MiniMax"},
        parts=[{"type": "text", "text": "模拟一下todowrite和task的功能测试"}]
    )
    logger.info(f"Sent! (status: {resp.status_code})\n")
    logger.info("=" * 50 + "\n\n")

    seen_parts = set()
    seen_tool_input = set()
    seen_tool_output = set()
    step_num = 0

    stream = await client.event.list()
    async for event in stream:
        etype = event.type
        event_session_id = get_session_id(event)

        if event_session_id and event_session_id != session_id:
            continue

        if etype == 'message.part.updated':
            part = event.properties.part
            part_id = part.id
            if part_id in seen_parts:
                continue
            ptype = part.type
            if ptype == 'text' and part.text:
                logger.info(f"[TEXT] {part.text.strip()}\n")
            elif ptype == 'reasoning' and part.text:
                logger.info(f"[REASONING] {part.text.strip()}\n")
            elif ptype == 'tool':
                state = part.state
                tool_key = part_id
                if hasattr(state, 'input') and state.input and tool_key not in seen_tool_input:
                    logger.info(f"[TOOL] {part.tool}\n")
                    logger.info(f"  Input: {state.input}\n")
                    seen_tool_input.add(tool_key)
                if hasattr(state, 'output') and state.output and tool_key not in seen_tool_output:
                    output = str(state.output)
                    if len(output) > 200:
                        output = output[:200] + "..."
                    logger.info(f"  Output: {output}\n")
                    seen_tool_output.add(tool_key)
            elif ptype == 'step-start':
                step_num += 1
                logger.info(f"[STEP {step_num}-START]\n")
            elif ptype == 'step-finish':
                tokens = part.tokens
                logger.info(f"[STEP {step_num}-FINISH] {part.reason} (input={tokens.input}, output={tokens.output}, reasoning={tokens.reasoning})\n")

        elif etype == 'session.idle':
            if event_session_id == session_id:
                logger.info("\n" + "=" * 50 + "\n")
                return


if __name__ == "__main__":
    asyncio.run(main())
