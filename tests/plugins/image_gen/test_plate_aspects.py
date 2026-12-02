"""Exact 16:9 / 9:16 plates stay valid, and non-Codex backends use their nearest family size."""

from __future__ import annotations


def test_resolve_keeps_plate_aspects_and_family_collapses_them():
    from agent.image_gen_provider import aspect_family, resolve_aspect_ratio

    assert resolve_aspect_ratio("landscape_16x9") == "landscape_16x9"
    assert resolve_aspect_ratio("portrait_9x16") == "portrait_9x16"
    assert resolve_aspect_ratio("not-a-ratio") == "landscape"
    assert aspect_family("landscape_16x9") == "landscape"
    assert aspect_family("PORTRAIT_9X16") == "portrait"
    assert aspect_family("square") == "square"


def test_size_for_defaults_to_the_family_and_native_keeps_the_plate():
    from plugins.image_gen._common import size_for

    assert size_for("landscape") == "1536x1024"
    assert size_for("portrait") == "1024x1536"
    assert size_for("landscape_16x9") == size_for("landscape")
    assert size_for("portrait_9x16") == size_for("portrait")
    assert size_for("landscape_16x9", native=True) == "2048x1152"
    assert size_for("portrait_9x16", native=True) == "1152x2048"


def test_krea_and_xai_map_plates_onto_sixteen_by_nine():
    from agent.image_gen_provider import aspect_family
    from plugins.image_gen.krea import _ASPECT_MAP
    from plugins.image_gen.xai import _XAI_ASPECT_RATIOS

    assert _ASPECT_MAP[aspect_family("landscape_16x9")] == _ASPECT_MAP["landscape"] == "16:9"
    assert _ASPECT_MAP[aspect_family("portrait_9x16")] == _ASPECT_MAP["portrait"] == "9:16"
    assert _XAI_ASPECT_RATIOS[aspect_family("landscape_16x9")] == "16:9"
    assert _XAI_ASPECT_RATIOS[aspect_family("portrait_9x16")] == "9:16"


def test_openrouter_plates_follow_the_landscape_and_portrait_preferences():
    from plugins.image_gen.openrouter import _pick_exact_aspect_ratio

    wide = {"aspect_ratios": ("16:9", "3:2", "1:1", "9:16", "2:3")}
    assert _pick_exact_aspect_ratio("landscape_16x9", wide, None, []) == "16:9"
    assert _pick_exact_aspect_ratio("portrait_9x16", wide, None, []) == "9:16"
    only_three_two = {"aspect_ratios": ("3:2", "2:3", "1:1")}
    assert (
        _pick_exact_aspect_ratio("landscape_16x9", only_three_two, None, [])
        == _pick_exact_aspect_ratio("landscape", only_three_two, None, [])
        == "3:2"
    )
    assert (
        _pick_exact_aspect_ratio("portrait_9x16", only_three_two, None, [])
        == _pick_exact_aspect_ratio("portrait", only_three_two, None, [])
        == "2:3"
    )
