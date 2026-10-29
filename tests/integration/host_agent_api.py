"""Resolve the real agent components used by each supported AstrBot generation."""

from importlib.util import find_spec

from astrbot.core.pipeline.process_stage import follow_up

if find_spec("astrbot.core.astr_agent_runtime") is not None:
    from astrbot.core.astr_agent_runtime.main_agent.providers import (
        select_image_provider,
        supports_modality,
    )
    from astrbot.core.astr_agent_runtime.runner import run_agent
    from astrbot.core.astr_agent_runtime.tool_executor import FunctionToolExecutor
else:
    from astrbot.core.astr_agent_run_util import run_agent
    from astrbot.core.astr_agent_tool_exec import FunctionToolExecutor
    from astrbot.core.astr_main_agent import (
        _provider_supports_modality as supports_modality,
    )
    from astrbot.core.astr_main_agent import (
        _select_image_chat_provider as select_image_provider,
    )

__all__ = ["FunctionToolExecutor", "run_agent", "select_image_provider", "supports_modality"]


def register_active_runner(umo, runner):
    """Represent the parent selection through the host generation's event API."""
    if hasattr(follow_up, "register_active_runner"):
        follow_up.register_active_runner(umo, runner)
        return
    event = runner.run_context.context.event
    if hasattr(event, "set_extra"):
        event.set_extra("selected_provider", runner.provider.provider_config["id"])


def unregister_active_runner(umo, runner):
    if hasattr(follow_up, "unregister_active_runner"):
        follow_up.unregister_active_runner(umo, runner)
