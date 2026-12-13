# Cinematics and Sequencer

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematics-and-movie-making-in-unreal-engine

> Application Version: 5.8

Sequencer is Unreal Engine's multi-track editor used for creating and previewing cinematic sequences in real time.

Unreal Engine contains robust Cinematic tools enabling you to create animated and cinematic sequences. You can pilot cameras to create level fly-throughs, animate lights, move objects, animate characters, render output sequences, and more. At the core of these workflows is **Sequencer**, a powerful non-linear editing suite. Sequencer is the primary tool you will be using to create Cinematic content in Unreal Engine.

This page contains links to documentation covering Unreal Engine's Cinematic tools and real-world examples of their associated workflows.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/34d56187-f42f-4c60-8941-be0fe1441d70)

## Starting Out

If you're just starting to learn about Cinematics and Unreal Engine, the following pages cover the basics of the Sequencer Editor. Simple guides are provided to assist you in learning common actions you might perform when creating Cinematics.

- [Sequencer Basics](how-to-make-movies-in-unreal-engine.md) — Get started making cinematics and animations with Sequencer.

- [Create Camera Animation](how-to-animate-cinematic-cameras-in-unreal-engine.md) — A beginner's look at how to create camera animation in Sequencer.
- [Apply Animation to a Character](how-to-add-cinematic-animation-to-a-character-in-unreal-engine.md) — A beginner's guide at how to add character animation in Sequencer.
- [Animate a Light](how-to-animate-lights-in-unreal-engine.md) — A beginner's guide at how to animate lights in Sequencer.
- [Enable Particles](how-to-trigger-cinematic-particle-effects-in-unreal-engine.md) — A beginner's look at how to enable different types of particles in Sequencer.

## Sequencer Editor

These pages describe tools, features, and workflows of the Sequencer Editor and tools related to Sequencer.

- [Sequencer Overview](unreal-engine-sequencer-movie-tool-overview.md) — Learn about Level Sequences and the primary features of the Sequencer Editor.

- [Sequencer Editor](sequencer-cinematic-editor-unreal-engine.md) — An overview of the Sequence Editor's user interface, tools, and options.
- [Curve Editor](animation-curve-editor-in-unreal-engine.md) — Tweak your keyframes and curves by using the Curve Editor and tools within it.
- [Tracks](sequencer-track-list-in-unreal-engine.md) — Create tracks that affect your actors in Sequencer.
- [Sequences, Shots, and Takes](sequences-shots-and-takes-in-unreal-engine.md) — Edit cinematics in a non-linear editor using Sequences, Shots, and Takes.
- [Actor Sequence Component](sequencer-blueprint-component-in-unreal-engine.md) — Describes how you can embed Sequences within Actor Blueprints using an Actor Sequence Component.
- [Take Recorder](take-recorder-in-unreal-engine.md) — Record Editor, Gameplay, and Live Link Actors with Take Recorder.
- [Keyframing](creating-animation-keyframes-in-unreal-engine.md) — Animate objects, actors, and properties in Sequencer by keyframing them and utilizing sections.
- [Editor Preferences and Project Settings](cinematic-editor-and-project-settings-in-unreal-engine.md) — Tweak Sequencer's behavior using Editor and Project Settings.
- [Render Movie](old-render-movie-in-unreal-engine.md) — Describes the options available to you when rendering out your cinematic sequences.
- [Importing and Exporting FBX files](import-and-export-cinematic-fbx-animations-in-unreal-engine.md) — Describes how you can export FBX files from Sequencer and import FBX files to Sequencer.
- [Template Sequences](template-sequences-in-unreal-engine.md) — Reuse animation data created in sequencer with Template Sequences.
- [Sequencer Tags and Groups](cinematic-tags-and-groups-in-unreal-engine.md) — Reference your Sequencer Actors using Tags for Blueprint scripting, and organize your tracks with Groups.
- [Custom Binding](dynamic-binding-in-sequencer.md) — Create custom binding types using Blueprints or custom classes to bind objects to tracks in Sequencer.
- [Spawnables and Possessables](spawn-temporary-actors-in-unreal-engine-cinematics.md) — Spawn temporary Actors, lights, and other objects in your scene by using Spawnables.
- [Sequencer Playlists](sequencer-playlists-in-unreal-engine.md) — Prepare and trigger Sequences during your virtual production session.
- [Python Scripting in Sequencer](python-scripting-in-sequencer-in-unreal-engine.md) — Learn common Python scripting commands and features used with Sequencer.

## Cameras

The following pages contain information on setting up and using Cameras in your Cinematics.

- [Cameras in Sequencer](movie-and-cinematic-cameras-in-unreal-engine.md) — Learn about using cameras and its features for your cinematics.

- [Cine Camera Actor](cinematic-cameras-in-unreal-engine.md) — The Cine Camera Actor is used as the primary camera type for filming cinematic content in Unreal Engine.
- [Virtual Cameras](virtual-cameras-in-unreal-engine.md) — Control Cameras inside Unreal Engine by using a modular component system to manipulate and output Camera data.
- [Camera Rigs](camera-jibs-and-dollies-in-unreal-engine.md) — Film with real-world techniques in Unreal Engine by using Camera Rigs.
- [Camera Shakes](camera-shakes-in-unreal-engine.md) — Create camera shake effects in Unreal Engine.
- [Cinematic Viewport](cinematic-viewport-controls-in-unreal-engine.md) — Use the Cinematic Viewport to add filmmaking controls in the viewport.
- [Image Plate](full-screen-movies-in-unreal-engine.md) — Play full screen videos and image sequences on your cameras using Image Plates.

## Rendering

Unreal Engine's Movie Render Queue allows you to output your Cinematic scenes to an image sequence. These pages describe how to use this tool.

- [Movie Render Pipeline](movie-render-pipeline-in-unreal-engine.md) — Use the Movie Render Pipeline to render and export linear content.

- [Transitioning to Movie Render Graph from Movie Render Queue](transitioning-to-the-movie-render-graph-from-movie-render-queue-in-unreal-engine.md) — Learn about the Movie Render Graph feature in Unreal Engine.

- [Programming a Render in Movie Render Graph](programming-a-render-in-mrg-in-unreal-engine.md) — Movie render graph scripting and concept discussion.

- [Callback Scripts](movie-render-graph-callback-scripts-in-unreal-engine.md) — Introduction to the new ways of adding Callbacks to the Movie Render Graph.

- [Render Passes](cinematic-render-passes-in-unreal-engine.md) — Learn about the different render pass layers in Movie Render Queue.

- [Still Image Render](render-multiple-camera-angle-stills-in-unreal-engine.md) — Quickly render multiple camera angles to individual images in MRQ using the Still Image Render tool.

- [Using Command Line Rendering with MRQ](using-command-line-rendering-with-move-render-queue-in-unreal-engine.md) — An overview of using Command Line Rendering with Movie Render Queue.

- [Movie Render Queue in Runtime Builds](movie-render-queue-in-runtime-in-unreal-engine.md) — How to use Movie Render Queue in a distributed build to create movies on end-users' devices

- [Render Settings and Formats](cinematic-render-settings-and-formats-in-unreal-engine.md) — Customize your render output and visuals with render settings and formats for MRQ and MRG.

## Workflow Guides and Examples

These how-to guides will walk you through how to create certain Cinematic content examples.

- [Creating Camera Cuts Using Sequencer](creating-camera-cuts-using-sequencer-in-unreal-engine.md) — Learn how to create camera cuts in Sequencer.
- [Creating Level Sequences with Dynamic Transforms](creating-level-sequences-with-dynamic-transforms-in-unreal-engine.md) — Dynamically change locations of your Sequencer content using Transform Origin Actors.
- [Blending Gameplay and Sequencer Animation](blend-gameplay-animation-to-cinematic-animation-in-unreal-engine.md) — Seamlessly blend character and camera animation from Sequencer to gameplay using Animation Blueprints and Slots.
- [Switching Actor Materials in Sequencer](change-material-in-unreal-engine-cinematic-movie.md) — How to change materials for an Actor in a Sequence.
- [Referencing the Player in Sequencer](how-to-reference-the-player-in-unreal-engine-cinematics.md) — Reference the player in Sequencer by using a proxy substitute, then changing the binding at runtime.
- [Rendering Out Cinematic Movies](rendering-out-cinematic-movies-in-unreal-engine.md) — Shows you can render out your cinematic sequences to a saved movie file on your computer.
- [Rendering from Multiple Camera Angles](rendering-from-multiple-camera-angles-in-unreal-engine.md) — Learn how to render from multiple cinematic cameras within the same sequence without needing to create extra shots or takes.
- [Calling Events through Sequencer](fire-blueprint-events-during-cinematics-in-unreal-engine.md) — Example of how you can use Sequencer's Event Track to fire off Events in Blueprint.
- [Trigger Level Blueprint Events from Sequencer](trigger-level-blueprint-events-from-sequencer-in-unreal-engine.md) — Use Blueprint Interfaces to communicate Sequencer's Event Track to a Level Blueprint
- [Using Take Recorder](record-gameplay-in-unreal-engine.md) — How-to use Take Recorder to record sequences with motion capture.
- [Actor Rebinding in Blueprints with Sequencer](change-cinematic-track-bindings-in-unreal-engine.md) — This example illustrates how you can apply Sequences to dynamic objects at runtime that are different than the one the Sequence was authored with.
- [Applying Burn Ins](applying-burn-ins-to-your-movie-in-unreal-engine.md) — Shows how you can apply overlays from UMG to rendered Sequencer movies.
- [Controlling Anim Instances with Sequencer](control-animation-blueprint-parameters-from-sequencer-in-unreal-engine.md) — Shows how to animate variables on anim instances through possessables
- [Importing & Exporting Edit Decision Lists (EDLs)](import-and-export-edl-in-unreal-engine.md) — Illustrates how you can import and export EDLs for use in external video editing software applications.
- [Triggering Sequences from Gameplay](play-cinematics-from-blueprints-in-unreal-engine.md) — Illustrates how to trigger a Sequence from an in-game event.
- [Keeping or Restoring Changes Made by Sequencer](what-happens-when-my-cinematic-ends-in-unreal-engine.md) — Describes how to keep any changes made through Sequencer when it has completed or restore changes back to their original state.
- [Blending Animation Blueprints with Sequencer](blending-animation-blueprints-with-sequencer-in-unreal-engine.md) — Describes how you can take a the pose from an Animation Blueprint and blend it with animations defined inside a Level Sequence.

## Cheat Sheet and Workflow shortcuts

These pages contain small workflow tips, hotkeys, and other time-saving shortcuts.

- [Cinematic Shortcuts and Tips](cinematic-workflow-tips-for-sequencer-in-unreal-engine.md) — Tips, tricks, and shortcuts for your cinematic workflow.

- [Sequencer Hotkeys](sequencer-hotkeys-in-unreal-engine.md) — A list and description of Sequencer's main hotkeys.

## Cinematic Samples

You can also browse and download pre-made projects to learn how these content examples were made with Sequencer.

- [Meerkat Demo](meerkat-sample-project-for-unreal-engine.md) — How to set up the Meerkat demo, render it with Movie Render Queue, and explore its animation and optimization features
- [Slay](slay-sample-project-for-unreal-engine.md) — Fully realize your virtual production workflows in Unreal Engine by learning about Slay and its cinematic techniques.
