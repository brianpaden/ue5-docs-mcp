# Modulation in Audio Insights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/modulation-in-audio-insights-in-unreal-engine

> Application Version: 5.8

An overview of Audio Insight's audio analysis and visualization tools.

The Modulation Dashboard is a consolidated view of Unreal Engine's Audio Modulation system that displays a live window of all active modulator asset values, including Control Buses, Parameter Patches, Generators, and Control Bus Mixes, along with their bypass states, contributing modulators, and the connections between them. This dashboard is enabled using the Audio Modulation Insights plugin.

![Image](https://dev.epicgames.com/community/api/documentation/image/3a8a3118-a7f8-4a61-a9b1-ca87a7bf4d41)

The **Modulation** dashboard has two panes, the modulator pane on the left, and the contributor pane on the right. The modulator pane has a list of all the modulation assets active at that moment. You can filter by asset type using the dropdown menu near the top of the dashboard:

![Image](https://dev.epicgames.com/community/api/documentation/image/8dfe3327-ac33-4011-9932-a2422ce7e60a)

When you select a specific modulator in the modulator pane, the contributor pane opens up to show the values of each modulator that contributes to the selected asset, with the final contributed value shown.

**Modular Type** can be one of four types, each with its own icon:

- **Control Bus**: A named modulation value that other systems read/write.
- **Bus Mix**: A snapshot applying values to multiple buses at once.
- **Generator**: A value source (LFO, envelope follower, etc.).
- **Parameter Patch**: A combined output formed from multiple input modulators.

Modular values shows the modulator's current output, shown in linear-volume formatting. Bus Mixes intentionally show no value; they are containers, not signal sources.
