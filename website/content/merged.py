"""Collects the merged topics. Each module holds M = {claim id: dict(short=, groups=[(title, line, [(heading, T, ...)])])};
title, verdict, points and notes stay in topics.py."""
import importlib, os
M = {}
for name in ('method', 'takfir', 'scripture', 'slavery', 'coercion', 'punishments', 'rule'):
    if os.path.exists(os.path.join(os.path.dirname(__file__), name + '.py')):
        part = importlib.import_module('content.' + name).M
        assert not set(part) & set(M); M.update(part)
