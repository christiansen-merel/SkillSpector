# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""GitHub Copilot CLI provider using the local ``copilot login`` session."""

from .provider import CopilotCLIProvider

__all__ = ["CopilotCLIProvider"]
