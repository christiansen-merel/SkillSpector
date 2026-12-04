# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Text-only GitHub Copilot CLI transport, selected with ``copilot_cli``."""

from skillspector.providers._agent_cli_base import AgentCLIProviderBase

BINARY_NAME = "copilot"


class CopilotCLIProvider(AgentCLIProviderBase):
    """Use the local Copilot login and optional ``SKILLSPECTOR_MODEL`` override."""

    BINARY_NAME = "copilot"
