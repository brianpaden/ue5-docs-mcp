# Tracks

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/sequencer-track-list-in-unreal-engine

> Application Version: 5.8

Create tracks that affect your actors in Sequencer.

In Sequencer, Actor properties and other elements are accessed by the adding of tracks to your timeline. Depending on the track's type, they can be used to organize your tracks, create keyframes, or enable other auxiliary functions.

#### Prerequisites

- You have an understanding of [Sequencer](how-to-make-movies-in-unreal-engine.md) and its [Interface](sequencer-cinematic-toolbar-in-unreal-engine.md).

## Track List

Below is a list of the main tracks you can add in Sequencer.

- [Object Binding Track](cinematic-actor-tracks-in-unreal-engine.md) — The Object Binding Track is a track that binds Actors and Objects to Sequencer and provides controls to manipulate their specialized properties or components.
- [Animation Track](cinematic-animation-track-in-unreal-engine.md) — The Animation Track enables the adding of Animation Sequences to your Skeletal Mesh track.
- [Audio Track](cinematic-audio-track-in-unreal-engine.md) — An overview of the animation blending tools for non-linear animation.
- [Event Track](cinematic-event-track-in-unreal-engine.md) — Event Tracks support the creation of custom events that are scripted in a dedicated Sequencer Blueprint layer.
- [Geometry Cache Track](cinematic-geometry-cache-track-in-unreal-engine.md) — The Geometry Cache Track enables the scrubbing and playback of cloth and other Alembic mesh simulations on Static Meshes.
- [Fade Track](cinematic-color-fade-track-in-unreal-engine.md) — The Fade Track in Sequencer is used to fade the entire screen to a solid color. With it, you can fade to black, white, or any other color.
- [Level Visibility Track](cinematic-level-visibility-track-in-unreal-engine.md) — Set the contents of Levels to be visible or hidden with the Level Visibility track.
- [Material Tracks](animate-materials-in-unreal-engine-cinematic.md) — Animate Materials in Sequencer in various ways using Material Tracks with different features.
- [Time Dilation Track](cinematic-playback-rate-in-unreal-engine.md) — Speed up or slow down your Cinematics with the Time Dilation Track.
- [Subsequences Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-subscequences-track-in-unreal-engine?application_version=5.5) — Organize and enable multiple artists to work in the same sequence by using the Subsequences Track.
- [Media Track](cinematic-movie-media-track-in-unreal-engine.md) — The Media Track provides controls for the playback of movies and images from Sequencer using Unreal Engine's Media Framework features.
- [Camera Cut Track](cinematic-camera-cut-track-in-unreal-engine.md) — The Camera Cut Track controls which Cine Camera Actor is currently active during playback in Sequencer.
- [Folder Track](organize-cinematic-tracks-in-unreal-engine.md) — Folder Tracks allow for the organization of your tracks within Sequencer's Outliner.
- [Transform and Property Tracks](cinematic-transform-and-property-tracks-in-unreal-engine.md) — Sequencer's Property Tracks are used to animate an Actor's common variables or properties such as transform, floats, or color.
- [Console Variable Track](cinematic-console-variable-track-in-unreal-engine.md) — Adjust render settings and other console variables in your real-time cinematic using the Console Variable Track
- [Customizable Sequencer Track](customizable-sequencer-track-in-unreal-engine.md) — Create your own tracks for use in Sequencer using Blueprints and the Customizable Sequencer Track feature.

## Adding Tracks

Sequencer provides a variety of ways to add tracks to your timeline.

Clicking **Add Track (+)** in Sequencer's Outliner reveals the list of tracks to add to your sequence. Select any track here to add it to Sequencer.

![sequencer track list](https://dev.epicgames.com/community/api/documentation/image/4864830e-00f8-4d0b-bf9a-c1da1d2c7265)

Right-clicking in the empty region of the outliner will also bring up the track list.

![sequencer track list](https://dev.epicgames.com/community/api/documentation/image/50795a42-f164-425a-aab3-e4ce4b05db1d)

### Adding Actors

One of the most common track Sequencer uses is the [Object Binding Track](cinematic-actor-tracks-in-unreal-engine.md). These are tracks that bind to **Skeletal Meshes**, **Static Meshes**, **Effects**, **Blueprints**, **Components** and other objects in a Level.

You can add Actors to your sequence by navigating in the **Add Track (+)** menu to the **Actor To Sequencer** submenu. Here you can choose any Actor currently in your Level to add to your sequence, or you can also search for a specific Actor using the search bar.

![actor to sequencer](https://dev.epicgames.com/community/api/documentation/image/ab19bad3-d3ee-4ee8-99e5-7b070734ce5a)

> [!NOTE]
> If an Actor is already selected in your Level, then it will be listed at the top of the **Actor To Sequencer** list for convenience.

You can also drag Actors from other windows, like the  and add them into Sequencer.

![actor to sequencer drag drop](https://dev.epicgames.com/community/api/documentation/image/dbb54013-10df-4e51-b2a0-9503b147f9a4)

Actors can also be added as [Spawnables](animating-characters-and-objects/Sequencer/Overview/SpawnablesPossessables) by dragging them from the [Content Browser](content-browser-in-unreal-engine.md) or [Place Actors](placing-actors-in-unreal-engine.md) panels.

![actor to sequencer content browser place actor](https://dev.epicgames.com/community/api/documentation/image/ee3e0f6b-0f27-4861-a1ff-b835ef429ab4)

### Adding Components

Some tracks allow for components and other track types to be added under their main header track. This is done to access specific track functionality, such as transform, components, properties, and other similar features.

To add a component track, hover over the track and click **Add Track (+)** to view a list of tracks available for the selected track. Typically, this list will be filtered based on the types of tracks and components that track or Actor can support.

![add child track](https://dev.epicgames.com/community/api/documentation/image/9397e067-9a01-46d6-8f6a-b07b3abd4675)

As you can with most menus in Unreal Engine, you can type to filter the results in the **Add Track (+)** menu, making it easier to locate a specific property, component, or other track to add.

![type to filter tracks](https://dev.epicgames.com/community/api/documentation/image/881c50e2-ba72-4f7c-9e4e-22621b6e6957)

## Organization

Most tracks have properties that allow for them to be edited and displayed in different ways. These properties are saved in Sequencer and can be shared with others working on your project.

### Renaming

To assist in organization, all top-level tracks and components can be renamed in Sequencer. You can rename a track by triple-clicking on the track text, or right-clicking and selecting **Rename**, or by pressing **F2**.

![rename track](https://dev.epicgames.com/community/api/documentation/image/396bc178-1814-4d4c-b3b5-88571aff54eb)

> [!NOTE]
> When renaming a track bound to an Actor in the Level, the Actor in the level also renames.
>
> ![rename track renames actor](https://dev.epicgames.com/community/api/documentation/image/640fea49-6a70-4d69-8234-bc1053c96a36)

Most, but not all tracks can be renamed. Typically, you cannot rename a track if it is a property. However, some property tracks can be renamed, such as Transform.

![rename track restrict](https://dev.epicgames.com/community/api/documentation/image/59db1f66-77ca-42d3-8461-b449d93e96f5)

*Tracks in Green can be renamed, tracks in Red cannot.*

### Lock

Tracks can be locked to prevent keyframes on them and their subtracks from being edited. Right-click a track and select **Locked** to lock that track. When a track is locked, all keyable tracks under it will display with a red border denoting the lock state.

![lock track](https://dev.epicgames.com/community/api/documentation/image/ec4204b0-7f8e-468c-b89b-6ac6f9d41e37)

### Pin

You can **Pin** tracks so that they will appear in a separate outliner section at the top of your Sequencer outliner. Right-click a track and select **Pinned** to pin that track.

![pin track](https://dev.epicgames.com/community/api/documentation/image/b264e393-a6c4-4eec-abea-db69520d48ea)

> [!NOTE]
> Only one track can be pinned within each sequence.

### Mute

Muting tracks causes them to become inactive and to not display any of their properties or keyframe results from Sequencer. Right-click a track and select **Mute** to mute that track.

![mute track](https://dev.epicgames.com/community/api/documentation/image/93a92080-1e07-410f-b807-d891a37979b5)

> [!NOTE]
> If the **[Object Binding Track](cinematic-actor-tracks-in-unreal-engine.md)** is muted, it will also hide the Actor in the viewport.

### Solo

When you **Solo** a track, all other tracks will be muted, allowing for the soloed track to be viewed in isolation. Right-click a track and select **Solo** to solo that track.

![solo track](https://dev.epicgames.com/community/api/documentation/image/a51a35bb-c912-4729-9d75-286590984600)

> [!NOTE]
> Soloing and muting are editor-only operations and do not impact the Level at runtime, unless you are previewing through **[Play In Editor](building-virtual-worlds/level-editor/in-editor-testing)**.

### Reordering

Tracks can be reordered in the outliner by dragging them above or below each other. Visual cues appear when dragging to indicate where the track will be placed.

![reorder tracks](https://dev.epicgames.com/community/api/documentation/image/cf31edb8-5e65-4c0f-b66a-d671210c3f28)

## Search and Filter

You can search and filter for specific track names using Sequencer's search field. Typing the full or partial name of a track will filter out tracks that do not match that name and will include child tracks as part of its search.

![search track](https://dev.epicgames.com/community/api/documentation/image/90c5b59b-44d9-48cd-8d8c-d8fb2dfb1c56)

Clicking the **Filters** button will also reveal a list of common track types that you can filter for.

![filter track](https://dev.epicgames.com/community/api/documentation/image/e8659893-72d7-44d5-a084-a1650901df35)

> [!NOTE]
> When a filter is applied, the **Filter** button will indicate with a red dot.
>
> ![filter indication](https://dev.epicgames.com/community/api/documentation/image/f3d88e9e-0060-4250-aa7d-f6d82314ae9f)

## Adding Conditions

Adding a condition to a track creates custom logic that controls the active state of the track during playback. For example, you can use conditions to deactivate a track on certain platforms, or to deactivate a track when it's outside of the view distance.

To add a condition to a track, right-click the track, go to **Edit Track**, and select a condition from the **Condition** dropdown.

![The Condition dropdown](https://dev.epicgames.com/community/api/documentation/image/ba7d0242-f32e-4ffe-9a84-4df879b05b76)

You can either pick an existing condition class, or create a custom condition class. The existing condition classes include the following:

- **Group Condition**: Set multiple conditions using logic gates.
- **Platform Condition**: Set whether the section is active on different platforms.
- **Scalability Condition**: Set whether the section is active on different scalability levels, based on the engine scalability settings.

Every condition has the following options:

- **Editor Force True**: A checkbox that forces the condition to always be true while playing in the editor. In play outside of the editor, the checkbox status is ignored.
- **Invert**: A checkbox that will invert the condition result behavior. For example, if the condition returns false, then the active state is set to true.

You can also create a custom condition class, either in the level sequence Director Blueprint or a custom Blueprint. Both options can be found in the Condition dropdown:

- To create a custom condition in the Director Blueprint, click **Director Blueprint Condition** > **Create New Condition Endpoint**.
- To create a custom condition Blueprint class, click **Condition Class** > **Create new Condition Blueprint Class**.

Sections that have conditions have a condition icon on the left side of the section row.

![The condition icon on the left side of the section row](https://dev.epicgames.com/community/api/documentation/image/951e7bd2-1d34-4595-8393-636d6a348b09)

By default, conditions work for sections that have been converted to ECS.

#### Creating a Custom Condition

When the user creates a custom condition in the Director Blueprint, it creates a new function named **Evaluate Condition**. For Blueprint asset conditionals, it will create a function override for **On Evaluate Condition**.

![The On Evaluate Condition node and the Return Node in the Blueprint editor](https://dev.epicgames.com/community/api/documentation/image/ca4668dd-c690-4423-b732-fa0d00652a7d)

On the **On Evaluate Condition** node, the **Condition Context** pin has a struct that breaks out into the following pins:

- **World Context**: The world context object instance where the condition is being evaluated.
- **Binding**: The binding where this condition exists.
- **Bound Objects**: An array of the objects bound by the binding.

![The World Context, Binding, and Bound Object pins under Condition Context](https://dev.epicgames.com/community/api/documentation/image/87507ebb-2fe8-4182-8ec9-0329ae8bb240)

To pass the result, pass the **Return Value** bool to the **Return Node**. Here are some examples:

![The example condition described in the caption](https://dev.epicgames.com/community/api/documentation/image/6a07ce8d-9a2b-43e4-a08a-17e8637d44ea)

_This condition checks whether the binding is a static mesh actor and whether the static mesh is a cube._

![The example condition described in the caption](https://dev.epicgames.com/community/api/documentation/image/9521ff71-285e-4b63-9d9b-9e9968fa9c2c)

_This condition checks the current game instance to see whether the player is hurt._

Custom Director Blueprint conditions have the following settings:

- **Scope**: Sets where the condition should get its result based on the world, on the binding, or on the owner object. ![The options under Scope (Global, Binding, Owner Object)](https://dev.epicgames.com/community/api/documentation/image/5da3609b-0ce8-4836-abd5-89fbc7ccec4c)

- Check Frequency: Sets whether the condition should be checked once, or on every tick. ![The options under Check Frequency (Once, On Tick)](https://dev.epicgames.com/community/api/documentation/image/45bef6b6-5df3-4904-8b2e-c732649d3260)

Blueprint conditions don't have these settings by default, but they can access these settings using function overrides.

![The function overrides for Get Check Frequency and Get Scope](https://dev.epicgames.com/community/api/documentation/image/f2abb6a3-bd1b-4d23-9fcd-d37e3b26c7ba)
