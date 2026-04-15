"""Entry point for `ghostnexus-node` CLI command."""

import asyncio
import os
import signal
import sys

from ghostnexus_node.main import run_provider_node


def main():
    """Start the GhostNexus provider node."""
    api_key = os.getenv("GHOSTNEXUS_PROVIDER_API_KEY", "")
    if not api_key:
        print(
            "Error: GHOSTNEXUS_PROVIDER_API_KEY environment variable not set.\n"
            "Get your provider API key at https://ghostnexus.net/dashboard",
            file=sys.stderr,
        )
        sys.exit(1)

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    shutdown_event = asyncio.Event()

    def _handle_signal():
        shutdown_event.set()

    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            loop.add_signal_handler(sig, _handle_signal)
        except NotImplementedError:
            pass  # Windows

    try:
        loop.run_until_complete(run_provider_node(shutdown_event))
    finally:
        loop.close()


if __name__ == "__main__":
    main()
