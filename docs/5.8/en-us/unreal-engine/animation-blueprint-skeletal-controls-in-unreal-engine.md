# Skeletal Controls

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprint-skeletal-controls-in-unreal-engine

> Application Version: 5.8

Animation nodes that enable direct manipulation and applying solvers to the bones of the target Skeleton.

With **Skeletal Control** [Animation Blueprint](animation-blueprints-in-unreal-engine.md) nodes you can take direct control of a character's [Skeleton asset](skeletons-in-unreal-engine.md). Skeletal Control nodes can be used within a character's Animation Blueprint, on the **AnimGraph**, to control an individual bone, create IK chains, and other procedural, dynamic bone-driven animations.

![overview skeletal control nodes](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/c333b115-2c6c-4188-b5e9-80607355ffb4/overview.png)

Skeletal Control nodes are structured similarly to other AnimBP nodes. The node can receive an animation pose through the **input pin** and generates a modified pose through the **output pin**. Most Skeletal Control nodes operate and compute transforms in the **Component Space**. Animation poses generated in **Component Space** calculate bone transforms relative to the [Skeletal Mesh Component](skeletal-mesh-assets-in-unreal-engine.md) of your character as opposed to the bone's Parent Bone. Component space pose pins appear as blue in the Anim Graph.

![skeletal control animation blueprint node with highlighted input and ouput pins component pose](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/4f4ab242-c386-477f-92d0-1d03a96af957/inputoutput.png)

You can convert poses from Local Space to Component space with [space conversion nodes](animation-blueprint-component-space-conversion-in-unreal-engine.md).

![space conversion nodes](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/06a35cb1-def6-4ed0-afee-6fc57aa68653/overview.png)
> [!WARNING]
>
> Space Conversion nodes have an associated cost to your project's performance. It is recommended that space conversions occur as infrequently as possible by grouping specific space reliant functions together, near the final pose node when possible.

An **alpha value** is also common among Skeletal Control nodes. Similar to [Blend nodes](animation-blueprint-blend-nodes-in-unreal-engine.md) the alpha value controls the degree of applied modification to the source pose, when generating the new pose.

![skeletal control node with the alpha pin highlighted](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/86d8373e-627e-4e2c-8ae5-c36208b51a01/alpha.png)

In the case of Skeletal Control nodes, a float value between 0.0 and 1.0 is used as the alpha value to determine the weight of the applied Skeletal Transform. A value of 0.0 gives full weighting to the input pose, while a value of 1.0 gives full weighting to the control's computed Transform.

Within the **Details** panel of each Skeletal Control node, you can also set the **LOD Threshold** in which the node is considered. The value defined as the LOD Threshold will be the highest LOD level the Skeletal Control node will be used. Any higher [LOD levels](skeletal-mesh-lods-in-unreal-engine.md), (lower quality models), will ignore the Skeletal Control node.

![lod level of detail threshold property in details panel of skeletal control nodes](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/65dfde09-265e-4197-b652-e51e4349e916/lodthreshold.png)

By restricting the LOD level Skeletal Control nodes to compute bone transforms, you can reduce the performance cost of your animation system.

## Skeletal Control Nodes

Here you can reference additional documentation about each of the Skeletal Control Nodes you can use in your projects.

- [AnimDynamics](animation-blueprint-animdynamics-in-unreal-engine.md) — Describes how the AnimDynamics AnimBP node can be used as a light-weight physics simulation solution that you can use to apply physics-based secondary animation to characters.

- [Apply a Percentage of Rotation](animation-blueprint-apply-percent-of-rotation-in-unreal-engine.md) — Describes how Apply a Percentage of Rotation drives the Rotation of a target bone with a specified percentage of the Rotation of another bone within the Skeleton.

- [Bone Driven Controller](animation-blueprint-bone-driven-controller-in-unreal-engine.md) — Describes the Bone Driven Controller node which allows a 'Driver' bone to dynamically affect the motion of a target object.

- [CCDIK](animation-blueprint-ccdik-in-unreal-engine.md) — Describes how to access and use the CCDIK Skeletal Control node to set up and control IK chains.

- [Copy Bone](animation-blueprint-copy-bone-in-unreal-engine.md) — Describes the Copy Bone node which copies the Transform data or any component of it from one bone to another.

- [Hand IK Retargeting](animation-blueprint-hand-ik-retargeting-in-unreal-engine.md) — Describes the Hand IK Retargeting control which can be used to handle retargeting of IK bones.

- [Look At](animation-blueprint-head-look-at-in-unreal-engine.md) — Describes how the Look At control can be used to specify a bone to trace or follow another bone.

- [Modify Curve](animation-blueprint-modify-curve-in-unreal-engine.md) — Describes the Modify Curve node which can be used to modify animation curves with arbitrary logic inside Animation Graphs.

- [Observe Bone](animation-blueprint-observe-bone-in-unreal-engine.md) — Describes how you can debug a specified Bone with the Observe Bone node.

- [RigidBody](animation-blueprint-rigid-body-in-unreal-engine.md) — Describes the RigidBody node and how it can be used as a lightweight physics simulation inside Animation Blueprints.

- [Spline IK](animation-blueprint-spine-ik-in-unreal-engine.md) — Describes how the Spline IK Solver node can be used for controlling character spines or bone chains within Animation Blueprints.

- [Spring Controller](animation-blueprint-spring-controller-in-unreal-engine.md) — Describes the Spring Controller which is used to limit how far a bone can stretch from its reference pose before force is applied in the opposite direction.

- [Trail Controller](animation-blueprint-trail-controller-in-unreal-engine.md) — Describes how the Trail Controller node can be used affect a chain of bones.

- [Transform Bone](animation-blueprint-transform-bone-in-unreal-engine.md) — Describes the Transform (Modify) Bone skeletal control node which can be used to modify the transform of a specified bone.

- [Twist Corrective](animation-blueprint-twist-corrective-in-unreal-engine.md) — Describes how the Twist Corrective control can be used to drive curve values based on the twist of one bone relative to another.

- [Two Bone IK](animation-blueprint-two-bone-ik-in-unreal-engine.md) — Describes how the Two Bone IK control can be used to apply IK to a 3-joint chain.
