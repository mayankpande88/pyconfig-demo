"""A tiny config service — the Python demo target for the Licence to Patch agent.

The landmine is in load_config: it calls yaml.load() WITHOUT an explicit Loader.
That works in PyYAML 5.3 (it only warns). In PyYAML 6.0 the Loader argument
became required, so the same call raises TypeError at runtime — even though the
code still imports fine and the test suite stays green (the test exercises
config_value, not load_config).
"""

import requests  # noqa: F401  -- part of the dependency set; bumped alongside pyyaml
import yaml
from dateutil import tz  # noqa: F401  -- part of the dependency set


def load_config(text):
    # yaml.load without Loader: fine in PyYAML 5.3, TypeError in 6.0+.
    return yaml.load(text)


def config_value(cfg, key, default=None):
    if isinstance(cfg, dict):
        return cfg.get(key, default)
    return default
