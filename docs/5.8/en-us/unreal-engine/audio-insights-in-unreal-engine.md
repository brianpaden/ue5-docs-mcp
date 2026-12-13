# Profiling with Audio Insights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/audio-insights-in-unreal-engine

> Application Version: 5.8

**Audio Insights** provides a suite of tools to profile, debug, and monitor runtime aspects of audio in Unreal Engine (UE). Using several tabbed windows, Audio Insights provides visualizations and numerical values for current pitch, volume, and other parameter values for [Sources](sound-sources-in-unreal-engine.md), [Audio Buses](audio-bus-overview.md), [Submixes](submixes-in-unreal-engine.md), and more during live gameplay. It can provide information for both [Play In Editor (PIE)](ineditor-testing-play-and-simulate-in-unreal-engine.md#play-in-editor) sessions and standalone games.

![Audio Insights main window](https://dev.epicgames.com/community/api/documentation/image/804494b8-16fd-49a6-8de5-bbc3209e0d61)

## Audio Insights at Unreal Fest

[This session recorded at Unreal Fest Chicago 2026](https://www.youtube.com/watch?v=o96Ot2UP2xE) gives an overview of the tool, explores all the ways to use it to visualize audio data, and suggests workflows to enhance sound design and debug efficiency.

[Video: Sound Profiling and Debugging with Audio Insights | Unreal Fest Chicago 2026](https://www.youtube.com/watch?v=o96Ot2UP2xE)

## Audio Insights Topics

- [Getting Started with Audio Insights](getting-started-with-audio-insights-in-unreal-engine.md) — Learn to open Audio Insights and start monitoring a live PIE session.
- [Connecting Audio Insights to Builds](connecting-to-builds-in-audio-insights-in-unreal-engine.md) — Set up Audio Insights to trace standalone Windows builds or networked console builds using Unreal Insights.
- [Audio Insights Controls and Event Log](audio-insights-controls-and-event-log-in-unreal-engine.md) — Get a tour of Audio Insights' toolbars, timeline controls, and Event Log.
- [Sounds, Virtual Loops, and Plots in Audio Insights](sounds-virtual-loops-and-plots-in-audio-insights-in-unreal-engine.md) — See live sound parameters, mute or solo individual sounds, and track virtualized sounds that aren't currently audible.
- [Routing, Mixing, and Metering in Audio Insights](routing-mixing-in-metering-with-audio-insights-in-unreal-engine.md) — An overview of Audio Insight's audio analysis and visualization tools.
- [Analyzers and Output Metering in Audio Insights](analyzers-and-output-metering-in-audio-insights-in-unreal-engine.md) — Check your final mix against industry loudness standards and inspect its waveform and frequency content.
- [Modulation in Audio Insights](modulation-in-audio-insights-in-unreal-engine.md) — An overview of Audio Insight's audio analysis and visualization tools.

## Extending Audio Insights

Unreal Engine includes a plugin template to extend the functionality of Audio Insights with your own workflow. To access this in Unreal Editor, go to **Edit > Plugins** and click **Add** in the upper right to select the **Audio Insights Template**:

![Image](https://dev.epicgames.com/community/api/documentation/image/90f90e9c-7e27-4702-af10-62f4d10a308b)

This creates the base code for you to begin development on a custom plugin that is integrated with Audio Insights similar to how the Audio Modulation Insights plugin appears (as the **Modulation** tab in Audio Insight's middle panel). To learn how to develop a new plugin, see the comments in the base code.

To build a custom plugin using an agentic workflow, add the following file to your prompts to create an Audio Insights plugin from scratch:

`Engine\Plugins\AudioInsights\Templates\AUDIO_INSIGHTS_PLUGIN_GUIDE.md`

A plugin created this way can respond to cache controls for timeline playback, send asset selection notices to the Details dashboard, and get compiled into the standalone version of Unreal Insights for standalone game support.
