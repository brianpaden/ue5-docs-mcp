# Skeletal Mesh Animation System

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletal-mesh-animation-system-in-unreal-engine

> Application Version: 5.8

Unreal Engine's system for animation and controlling characters.

Character animations in Unreal Engine are built on the foundation of a **Skeletal Mesh**, a rigged mesh that can be manipulated to create animations. In addition, **Animation Blueprints** can be augmented to Skeletal Meshes to apply logic that governs animation behavior and interactions within levels.

Unreal Engine provides a variety of animation tools to work with Skeletal Meshes to further enhance your animations. This page provides an overview of these primary systems.

![skeletal mesh editor](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/07dd510c-da64-4067-9c13-7439b2720cb1/overview.png)

## Animation Editors

Here you will find information about the **Animation Editors** in Unreal Engine, such as the **Skeleton Editor**, the **Animation Sequence Editor**, and the **Skeletal Mesh Editor**.

%animating-characters-and-objects/SkeletalMeshAnimation/Persona:topic%

- [Skeleton Editor](skeleton-editor-in-unreal-engine.md) — An in depth look at the Skeleton Editor mode in Unreal Engine.

- [Skeletal Mesh Editor](skeletal-mesh-editor-in-unreal-engine.md) — An in depth look at the Skeletal Mesh Editor mode in Unreal Engine.

- [Animation Sequence Editor](animation-sequence-editor-in-unreal-engine.md) — An in depth look at the Animation Sequence Editor in Unreal Engine.

## Animation Blueprints

In Unreal Engine, **Animation Blueprints** are a powerful and versatile system that provides you with the ability to visually script your animation behavior. With Animation Blueprints, you can control animation blending, script interactions, and create other procedural behaviors.

- [Animation Blueprints](animation-blueprints-in-unreal-engine.md) — Animation Blueprints are visual scripts that are used for the creation and control of complex animation behaviors.

- [Animation Blueprint Editor](animation-blueprint-editor-in-unreal-engine.md) — An overview of the Animation Blueprint Editor and its user interface.

- [Graphing in Animation Blueprints](graphing-in-animation-blueprints-in-unreal-engine.md) — Edit, blend, and manipulate poses on Skeletal Meshes using various graphs in Animation Blueprints.

- [State Machines](state-machines-in-unreal-engine.md) — Create logic-based branching animation by using State Machines.

- [Animation Node Reference](animation-blueprint-nodes-in-unreal-engine.md) — Descriptions of the various animation nodes available for use in Animation Blueprints.

- [Animation Slots](animation-slots-in-unreal-engine.md) — Insert entry-points within your Anim Graph to play animation from using Slots.

- [Sync Groups](animation-sync-groups-in-unreal-engine.md) — Synchronize the cycles of animations with different lengths using Sync Groups.

- [Animation Blueprint Linking](animation-blueprint-linking-in-unreal-engine.md) — Modularize your Animation Blueprint logic by using Animation Blueprint Linking and Templates.

## Animation Assets and Features

These pages contain information about the various **Animation Assets** and their associated features available to you.

- [Animation Assets and Features](animation-assets-and-features-in-unreal-engine.md) — Here you can find pages related to Animation Assets and Features in Unreal Engine.

- [Animation Sequences](animation-sequences-in-unreal-engine.md) — Animation assets that contains animations for skeletal meshes.

- [Motion Matching](motion-matching-in-unreal-engine.md) — Use Motion Matching to create responsive animation systems, that select animation poses from a database, to match a dynamicsystem query at runtime.

- [Dynamic Asset Selection](dynamic-asset-selection-in-unreal-engine.md) — Use Choosers Tables and Proxy Assets to dynamically select Assets such as Animations at runtime.

- [ML Deformer Framework](ml-deformer-framework-in-unreal-engine.md) — Use the ML Deformer Framework to train Models to make high quality character mesh deformation selections at runtime.

- [Skeletons](skeletons-in-unreal-engine.md) — Learn about Skeletons, Bones, and animation data management in Unreal Engine.

- [Blend Spaces](blend-spaces-in-unreal-engine.md) — Blend Spaces are graphs where you can plot any number of animations to be blended between based on the values of multiple inputs.

- [Animation Montage](animation-montage-in-unreal-engine.md) — Animation Montages are animation assets that enable you to combine animations in a single asset and control playback using Blueprints.

- [IK Rig](unreal-engine-ik-rig.md) — Retarget and procedurally adjust animations using IK Rig and Retargeting tools.

- [Locomotion](locomotion-in-unreal-engine.md) — An overview of Character Locomotion features in Unreal Engine.

- [Animation Composite](animation-composites-in-unreal-engine.md) — Animation Composites serve as a way to combine multiple animations together and treat them as a single unit.

- [Animation Pose Assets](animation-pose-assets-in-unreal-engine.md) — Describes the Animation Pose Asset which can be used to drive animation through weighted curve data.

- [Deformer Graph](deformer-graph-in-unreal-engine.md) — Use Deformer Graphs to create and edit custom mesh deformations for skinned characters and objects.

- [Animation Modifiers](animation-modifiers-in-unreal-engine.md) — Animation Modifiers enable users to define a sequence of actions for a given animation sequence or skeleton.

- [Mirroring Animation](mirroring-animation-in-unreal-engine.md) — Mirror animation in Unreal Engine using the Mirror Data Table.

- [Skin Weight Profiles](skin-weight-profiles-in-unreal-engine.md) — Describes how you can use Skin Weight Profiles to improve visual fidelity on lower end platforms.

- [Vertex Animation Tool](vertex-animation-tool-in-unreal-engine.md) — User guide for the 3ds Max Vertex Animation tool set.

- [Morph Target Previewer](morph-target-previewer.md) — User guide for the editing modes available in the Animation Editor.

## Live Link

The pages below will help you set up and operate **Live Link**, a tool for real-time streaming of animation data from external DCC environments.

- [Live Link](live-link-in-unreal-engine.md) — Describes how to enable and use the Live Link Plugin and features within the animation system in Unreal Engine.

- [Using Live Link Data](using-live-link-data-in-unreal-engine.md) — Provides an overview of the features available for using Live Link to stream data to Actors.

- [Connecting Unreal Engine to MotionBuilder with Live Link](live-link-stream-motionbuilder-to-unreal-engine.md) — Connect Unreal Engine to Autodesk Motionbuilder with the Live Link Plugin.

- [Live Link Plugin Development](live-link-plugin-development-in-unreal-engine.md) — An overview of plugin development and integration with Live Link.

- [Live Link Curve Debugger](live-link-curve-debugger-in-unreal-engine.md) — Using the Live Link Curve Debugger, you can quickly see what the output is of various Live Link curves are in an easy to debug manner.

- [Live Link FreeD](live-link-freed-in-unreal-engine.md) — Add tracking and camera data through Live Link with the FreeD protocol, commonly used for camera tracking and Pan, Tilt, Zoom (PTZ) cameras.

- [LiveLinkXR](livelinkxr-in-unreal-engine.md) — Use LiveLink with XR devices through the LiveLinkXR plugin

- [Live Link VRPN](live-link-vrpn-in-unreal-engine.md) — Add tracking and input data from VR peripherals with the Live Link VRPN plugin.

- [Connecting your Master Lockit System](connecting-your-master-lockit-system-in-unreal-engine.md) — Guide on how to use the LiveLink MasterLockit Plugin with a virtual camera

- [Connecting your Preston System](connecting-your-preston-system-in-unreal-engine.md) — A guide to how to use the LiveLink Preston MDR Plugin with a virtual camera.

## Debugging and Optimization

For performance and debugging concerns, the following pages contain information about animation debugging and optimization.

- [Animation Sharing Plugin](animation-sharing-plugin-in-unreal-engine.md) — Create a character animation system that can be efficiently shared across multiple characters.

- [Animation Insights](animation-insights-in-unreal-engine.md) — Use the Animation Insights to observe and profile your project's gameplay and animation performance during runtime.

- [Animation Budget Allocator](animation-budget-allocator-in-unreal-engine.md) — System for constraining the time taken for animation data by dynamically throttling Skeletal Mesh Component ticking.

- [Animation Optimization](animation-optimization-in-unreal-engine.md) — Use a variety of methods and techniques to optimize Animation Blueprint's performance and stability.

- [Animation Compression](animation-compression-in-unreal-engine.md) — Use Animation Compression to reduce the memory impact of your project's animation data.

- [Rewind Debugger](animation-rewind-debugger-in-unreal-engine.md) — With the Rewind Debugger you can record real-time segments of projects and preserve the data for debugging workflows.

## Workflow Guides and Examples

Contained below are guides and content examples created using Unreal Engine's animation tool kit.

- [Fix Foot Sliding with IK Retargeter](fix-foot-sliding-with-ik-retargeter-in-unreal-engine.md) — Use Speed Planting workflows to resolve feet sliding problems when retargeting between very different characters.

- [Retargeting Bipeds with IK Rig](retargeting-bipeds-with-ik-rig-in-unreal-engine.md) — Learn how to retarget two different bipedal characters using Unreal Engine's IK Rig and Retargeting features.

- [Using Retarget Profiles](animating-ik-retarget-settings-in-unreal-engine.md) — Override and animate IK Retargeter settings at runtime on your retargeted characters.

- [Runtime IK Retargeting](runtime-ik-retargeting-in-unreal-engine.md) — Use Retarget Pose From Mesh to enable dynamic runtime retargeting on your characters.

- [Working with Modular Characters](working-with-modular-characters-in-unreal-engine.md) — Create characters by combining multiple skeletal mesh components.

- [How to Create a Custom Deformer Graph](how-to-create-a-custom-deformer-graph-in-unreal-engine.md) — How to create a custom Deformer Graph asset to deform a mesh a character at runtime.

- [How to Use the ML Deformer](how-to-use-the-machine-learning-deformer-in-unreal-engine.md) — Train machine learning mesh deformation models for skinned characters using the ML Deformer.

- [Using Layered Animations](using-layered-animations-in-unreal-engine.md) — Demonstrates how to blend animations together, in this case, a character that can move and fire a weapon at the same time.

- [Creating an Aim Offset](creating-an-aim-offset-in-unreal-engine.md) — Using an Aim Offset, a character aims a weapon in the direction of your mouse or controller.

- [Animation Blueprint Override](animation-blueprint-override-in-unreal-engine.md) — Illustrates how you can override animations in a child Animation Blueprint.

- [Creating Dynamic Animations](creating-dynamic-animations-in-unreal-engine.md) — Using AnimDynamics to provide physically based secondary animations to a character.

- [Blending Animations](blending-animations-in-unreal-engine.md) — Transitioning smoothly between two animations on a single Skeletal Mesh

- [Locomotion Based Blending](locomotion-based-blending-in-unreal-engine.md) — Example of a Blend Space used to blend a character's animations from walking and jogging.

- [Copy a Pose from another Skeletal Mesh](copy-a-pose-in-unreal-engine.md) — Shows how you can copy the pose from one Skeletal Mesh to another Skeletal Mesh using the Copy Pose From Mesh Animation Blueprint node.

- [Creating a Pose Asset](creating-a-pose-asset-in-unreal-engine.md) — How to use the Animation Editor to generate a single frame Pose Asset.

- [Curve Driven Animation](curve-driven-animation-in-unreal-engine.md) — Illustrates how you can use a Pose Asset and Curve Data to create a new Animation Sequence driven by animation curve data.

- [Facial Animation Sharing](facial-animation-sharing-in-unreal-engine.md) — Describes the method in which you can share facial animation using Pose Assets, Animation Blueprints, and Anim Curves.

- [Recording Facial Animation from an iOS Device](recording-face-animation-on-ios-device-in-unreal-engine.md) — Use the Live Link Face app, ARKit, and Live Link to capture facial animations and apply them to characters in Unreal Engine.

- [Editing Animation Layers](editing-animation-layers.md) — An idle animation is edited to create a new reload animation through Animation Layer Editing.

- [Using Animation Blueprint Linking](using-animation-blueprint-linking-in-unreal-engine.md) — Illustrates how you can dynamically switch between subsections of an Animation Graph.

- [Physics-Based Animation](physics-driven-animation-in-unreal-engine.md) — You can blend the results of physics-based animations to ragdoll your characters.

- [Animation Pose Snapshot](animation-pose-snapshot-in-unreal-engine.md) — Animation Pose Snapshots can capture a runtime Skeletal Mesh Pose inside a Blueprint and can be used for blending in or out of additional poses within an Animation Blueprint.

- [Using Retargeted Animations](using-retargeted-animations-in-unreal-engine.md) — Examples of how to set up and use Retargeted Animations for multiple characters.

- [Using Sub Anim Instances](using-sub-anim-instances-in-unreal-engine.md) — Showcases how you can use Sub Animation Blueprint Instances within other Animation Blueprints.

- [How to Get Animation Variables](how-to-get-animation-variables-in-animation-blueprints-in-unreal-engine.md) — How to get Animation Variables to animate characters in the Animation Blueprint Event Graph and Thread Safe Functions.

- [Setting Up a Character](setting-up-a-character-in-unreal-engine.md) — A high-level overview of how to set up a basic character or Skeletal Mesh in Unreal Engine.

## Animation Shortcuts and Tips

Here you can find workflow shortcuts, tips, and console commands to foster more efficient and productive techniques when utilizing the many animation tools Unreal Engine has to offer.

- [Animation Shortcuts and Tips](animation-shortcuts-and-tips-unreal-engine.md) — Workflow shortcuts and tips for animators and animation programmers in Unreal Engine.
