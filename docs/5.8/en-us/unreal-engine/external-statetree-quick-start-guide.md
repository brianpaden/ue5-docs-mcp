# External StateTree Quick Start Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/external-statetree-quick-start-guide

> Application Version: 5.8

## Introduction

Unreal Engine 5.4 introduced the ability to link a StateTree asset within another StateTree. This enables a more modular approach when building and reusing StateTrees in your project.

You can now create State Trees with specific functionality and reuse them when needed.

This guide will go through the steps of creating a simple State Tree and linking it to the State Tree created in the [StateTree Quickstart Guide](https://dev.epicgames.com/documentation/unreal-engine/statetree-quick-start-guide?application_version=5.8).

## Goals

In this guide you will create a State Tree that rotates a moving target when it is hit. You will add this State Tree as an external asset to another StateTree that handles the movement of the target.

## Objectives

- Create a new Hit Reaction StateTree and StateTree Task that rotate the moving target when hit
- Add the Hit Reaction StateTree to the ShootingTarget StateStree as an external asset and configure it
- Modify BP\_ShootingTarget and STT\_MoveAlongSpline to accommodate this new functionality

## 1- Prerequisites

This guide will use the StateTree created in the [StateTree Quickstart Guide](https://dev.epicgames.com/documentation/unreal-engine/statetree-quick-start-guide?application_version=5.8) to demonstrate how to use an external StateTree. Please complete the Quickstart Guide to follow along the examples in this document.

Once you complete the Quickstart guide, press **Play** to verify the behavior.

![Moving target](https://dev.epicgames.com/community/api/documentation/image/e6189e2a-471c-4411-ae0f-00480bb31255)

## 2 - Create a StateTree Task to rotate the target

In this section you will create a StateTree Task that rotates the moving target.

1. Right click in the **Content Browser** and click **Blueprint Class** from the **Create Basic Asset** section. In the **Pick Parent Class** window, expand **All Classes** and search for **StateTree Task Blueprint Base**. Select it and click **Select**. Name the asset **STT\_RotateTarget**. ![Create a new Blueprint class](https://dev.epicgames.com/community/api/documentation/image/ef5ef36f-7fcd-4911-9a6b-c51db05d48b9) ![Select the StateTree Task Blueprint Base class](https://dev.epicgames.com/community/api/documentation/image/11ac28b0-e803-4144-bd8c-43d426e1aebd)
2. Double click **STT\_RotateTarget** to open it. Create a new variable and call it **ContextActor**. ![Create a new variable and call it ContextActor](https://dev.epicgames.com/community/api/documentation/image/a2f18525-4ef6-4c81-b609-dc41a3125a1d)
3. Go to the **Details** panel, click the **Variable Type** dropdown and select **Actor Object Reference**. Click the **Category** textbox and enter **Context**. This will automatically bind the variable to the Context Actor in the StateTree. **Compile** and **Save** the Blueprint. ![Set the Variable Type to Actor Object Reference and the Category to Context](https://dev.epicgames.com/community/api/documentation/image/28aca12c-03c8-4e34-b3b2-2af346dfcf8f)
4. Go to the **Functions** section and click the **Override** dropdown. Click **EnterState** to create the **EventEnterState** node in the **Event Graph**. Repeat this process and click on **ExitState**. ![Override the Enter State and Exit State events](https://dev.epicgames.com/community/api/documentation/image/301b61b9-afed-45e0-b178-e95d8ad651b1) ![Two nodes are created in the Event Graph](https://dev.epicgames.com/community/api/documentation/image/0b7ffdf8-8613-46d5-98ba-6399390ef23c)
5. Drag the **Context Actor** into the Event Graph and select **Get ContextActor**. Drag from **ContextActor** and search for then select **Add Actor Component By Class**. Click the **Class** dropdown and search for then select **Rotating Movement Component**. ![Add a Rotating Movement Component to the Context Actor](https://dev.epicgames.com/community/api/documentation/image/28f8a9a0-d248-4bc2-abc8-105368635814)
6. Right click the **Return Value** pin of the **Add Rotating Movement Component** node and click **Promote to Variable**. Name the variable **RotatingMovementComp**. Drag from the **RotatingMovementComp** pin and search for then select **Set Rotation Rate** and enter **720** as the **Z** value. ![Create a variable for the rotating component and name it Rotating Movement Comp. Set the Rotation Rate to have a Z value of 720](https://dev.epicgames.com/community/api/documentation/image/0418f91a-3d7f-4ade-882d-4172a6b5ac02)
7. Drag **RotatingMovementComp** to the **Event Graph** and select **Get RotatingMovementComp**. Drag from **RotatingMovementComp** and search for then select **Is Valid**. Connect the **EventEnterState** node to the **Is Valid** node. Connect the **Is Not Valid** pin of the **Is Valid** node to the **Add Rotating Movement Component** node. ![Check if the Rotating Movement Component is valid. If not, connect to the previous nodes](https://dev.epicgames.com/community/api/documentation/image/f0e3ebef-b58b-46f7-b131-5bfa1b94de10)
8. Drag **RotatingMovementComp** to the **Event Graph** and select **Get RotatingMovementComp**. Drag from **RotatingMovementComp** and search for then select **Set Component Tick Enabled**. Check the **Enabled** pin to set it to **True**. ![Enable Tick on the Rotating Movement Component](https://dev.epicgames.com/community/api/documentation/image/39be78b1-b6e8-453d-b3bd-159fe498b67e)
9. Drag **RotatingMovementComp** to the **Event Graph** and select **Get RotatingMovementComp**. Drag from **RotatingMovementComp** and search for then select **Set Component Tick Enabled.** Make sure the **Enabled** pin is set to **False** (unchecked). Connect the **EventExitState** node to the **SetComponentTickEnabled** node. ![Disable Tick on the Rotating Movement Component](https://dev.epicgames.com/community/api/documentation/image/a24f1409-5b1a-485d-8571-3a54e0ac01aa)
10. Verify your Blueprint graph looks like the example below. ![Verify your Blueprint code looks like this](https://dev.epicgames.com/community/api/documentation/image/508b4dbd-0dac-439e-9138-7f6b1a3d68ab)

### Section Results

In this section you created a StateTree Task that adds a **Rotating Actor component** to the target actor and rotates it.

## 3 - Create a StateTree to rotate the target

In this section you will create a StateTree that rotates the moving target when it is hit. This StateTree will be linked to the **ST\_ShootingTarget** StateTree from the StateTree Quickstart Guide.

1. Right click in the Content Browser and click Artificial Intelligence > StateTree. Click StateTree Component and name the asset ST\_Reaction. ![Create a new State Tree](https://dev.epicgames.com/community/api/documentation/image/1ffef634-8169-4313-a67f-126158bf96c8) ![Click State Tree Component](https://dev.epicgames.com/community/api/documentation/image/32c68215-a1a1-4474-955c-befc7bc73d8f)
2. Double click **ST\_Reaction** to open it. Expand the **Schema** section and click the **Context Actor Class** dropdown. Search for and select **BP\_ShootingTarget**. ![Set the Context Actor Class to BP_ShootingTarget](https://dev.epicgames.com/community/api/documentation/image/749334b2-fe67-4e1f-8161-ef16050c970f)
3. Click **+Add State** to create a new State. Name the State **Reaction**. ![Add a new State and name it Reaction](https://dev.epicgames.com/community/api/documentation/image/dc298347-e451-45f3-a4e5-1341b89a21a5)
4. Add a **Delay Task** and enter **0.5** for its **Duration**. Then add a new Task and select **STT Rotate Target** from the dropdown. ![Add a Delay and a STT Rotate Target tasks](https://dev.epicgames.com/community/api/documentation/image/f179add6-fa6f-40ef-9c95-1038af1616e6)
5. Create a **Transition** and set the **Trigger** to **On State Completed** and **Transition To** to **Tree Succeeded**. ![Set Transition to Tree Succeeded](https://dev.epicgames.com/community/api/documentation/image/00abac99-817c-4d88-905c-a9fe6b328cfd)
6. **Compile** and **Save** the StateTree.

### Section Results

In this section you created the **ST\_Reaction** StateTree which runs the **STT\_RotateTarget** task. This task rotates the target when the StateTree is executed.

## 4 - Add the External StateTree

In this section you will add **ST\_Reaction** as an external (linked) StateTree to **ST\_ShootingTarget**.

1. Open **ST\_ShootingTarget** and click **+Add State** to create a new State. Name the State **Hit Reaction**. ![Add a new State and called it Hit Reaction](https://dev.epicgames.com/community/api/documentation/image/83b195f2-bef9-4de6-8d06-88f3f3c843b9)
2. Select the **Hit Reaction** State and go to the **Details** panel. Click the **Type** dropdown and select **Linked Asset**. Click the **Linked Asset** dropdown and select **ST\_Reaction**. ![Add ST_Reaction as a linked asset](https://dev.epicgames.com/community/api/documentation/image/a5c2fdf9-c3b0-468d-bd8c-8889b07297cf)
3. Add an **Enter Condition**, click the **If** dropdown and select **Integer Compare**. Click the **Operator** dropdown and select **Less**. Set the **Right** value to **5**. Click the **Left** dropdown and select **Actor > Hit Count**. ![Add an enter condition that compares whether the Hit Count is less than 5](https://dev.epicgames.com/community/api/documentation/image/a86b8e5d-ec06-4cc9-b3c5-e53f7178d94f)
4. Add a new **Transition** and set the **Trigger** to **On State Completed**. Set **Transition To** to **Idle**. ![Add a transition that triggers when the State completes and it transitions to the Idle State](https://dev.epicgames.com/community/api/documentation/image/3b9c71d0-4a27-473d-acdb-b6e9c279a2d8)
5. Select the **MoveAlongSpline** State and create a new **Transition**. Click the **Trigger** dropdown and select **On Event**. Click the **Event Tag** dropdown and select **Manage Gameplay Tags**. ![Add a new Transition that triggers on an event](https://dev.epicgames.com/community/api/documentation/image/a3fda873-59b1-4d5c-bef4-6807b48547d5)
6. Click the **+** button to add a new entry called **StateTree**. Add another entry below it and call it **HitReaction**, as seen below. ![Add the Gameplay Tags State Tree - Hit Reaction](https://dev.epicgames.com/community/api/documentation/image/eff7970f-8496-48aa-825a-1b3650be649d)
7. Click the **Event Tag** dropdown and select **StateTree > Hit Reaction**. Set **Transition To** to **Hit Reaction**. ![Set the Event Tag to StateTree.HitReaction and transition to the Hit Reaction State](https://dev.epicgames.com/community/api/documentation/image/d464bd19-36eb-4693-b2cd-6130154b130a)

### Section Results

In this section you modified **ST\_ShootingTarget** by adding **ST\_Reaction** as an external StateTree in the **Hit Reaction** State. You also modified the **MoveAlongSpline** State to transition to **Hit Reaction** when a gameplay event is called.

## 5 - Modify BP\_ShootingTarget

In this section you will modify the **ShootingTarget** Blueprint so it sends a Hit Reaction event to the StateTree and causes the target to rotate.

1. In the **Content Browser**, double click **BP\_ShootingTarget** to open it. Create a new Float variable and name it **DistanceTraveled**. ![Create a new Float variable and name it DistanceTraveled](https://dev.epicgames.com/community/api/documentation/image/273aef29-f976-450c-99ce-a4f807bb0950)
2. Drag the **StateTree** component to the **Event Graph**. Drag from the **StateTree** reference and search for then select **Send State Tree Event**. Connect the **++** node to the **Send State Tree Event** node. ![Add a Send State Tree Event node](https://dev.epicgames.com/community/api/documentation/image/d3a5ba64-1db3-4a3b-894f-be01ebe4691a)
3. Drag from the **Event** pin in the **Send State Tree Event** node and search for then select **Make StateTree Event**. ![Drag from the Event pin and search for then select Make StateTree Event](https://dev.epicgames.com/community/api/documentation/image/1a939278-fc46-406b-95f7-872593993d5b)
4. Click the **Tag** dropdown and select **StateTree > Hit Reaction**. ![Click the Tag dropdown and select StateTree > Hit Reaction](https://dev.epicgames.com/community/api/documentation/image/4ea5c097-08dc-4751-abd9-728f52da07e5)
5. Drag from the **Hit Component** pin of the **OnComponentHit** node and search for then select **Get Display Name**. Drag from the **Return Value** pin of the **Get Display Name** node and connect it to the **Origin** pin of the **Make StateTree Event** node. ![Connect the Hit Component to the Origin pin of the Make StateTree Event node](https://dev.epicgames.com/community/api/documentation/image/d286380f-8427-4e48-8c94-0afd352e1970)
6. **Compile** and **Save** the Blueprint.

### Section Results

In this section you modified the **ShootingTarget** Blueprint so it sends a StateTree **Hit Reaction** event when it is hit.

## 6 - Modify STT\_MoveAlongSpline

In this section you will modify **STT\_MoveAlongSpline** to use the **DistanceTraveled** variable from **BP\_ShootingTarget** instead of a local distance variable to calculate its position along the spline.

1. In the **Content Browser**, double click **STT\_MoveAlongSpline** to open it. Click the **Override** dropdown next to Functions and select **EnterState** to create the **Event EnterState** node in the **Event Graph**. ![Override the Enter State event](https://dev.epicgames.com/community/api/documentation/image/748bc6d1-8503-4422-b77f-0cc4ecc6ed93)
2. Drag the **Actor** variable to the **Event Graph** and select **Get Actor**. Drag from **Actor** and search for then select **Cast to BP\_ShootingTarget**. Right click the **As BP\_ShootingTarget** pin in the **Cast to BP\_ShootingTarget** node and select **Promote to Variable**. Connect the **Event EnterState** node to the **Cast to BP\_ShootingTarget** node. ![Drag from Actor and search for then select Cast to BP_ShootingTarget. Save this as a variable](https://dev.epicgames.com/community/api/documentation/image/1799c5f3-b30c-4fca-a48f-47041cbf99cc)
3. Drag **AsBPShootingTarget** to the **Event Graph** and select **Get AsBPShootingTarget**. Drag from **AsBPShootingTarget** and search for then select **Get Distance Traveled**. Connect **DistanceTraveled** to the **Distance** pin of the **Get Location at Distance Along Spline** node. This replaces the current connection to Distance. ![Connect DistanceTraveled to the Distance pin of the Get Location at Distance Along Spline node](https://dev.epicgames.com/community/api/documentation/image/44f78752-5fba-4a0f-b4c8-c51965685410)
4. Drag **AsBPShootingTarget** to the **Event Graph** and select **Get AsBPShootingTarget**. Drag from **AsBPShootingTarget** and search for then select **Get Distance Traveled**. Connect **DistanceTraveled** to the **Less Than** node, replacing the connection with Distance. ![Connect DistanceTraveled to the Less Than node](https://dev.epicgames.com/community/api/documentation/image/bf6230cb-00a1-4284-ad20-8242791f117c)
5. Drag **AsBPShootingTarget** to the **Event Graph** and select **Get AsBPShootingTarget**. Drag from **AsBPShootingTarget** and search for then select **Get Distance Traveled**. Connect **DistanceTraveled** to the **+** node, replacing the connection with Distance. Drag **AsBPShootingTarget** to the **Event Graph** and select **Get AsBPShootingTarget**. Drag from the node and search for then select **Set DistanceTraveled**. Replace the **Set Distance** node connected to the **True** pin of the **Branch** node. ![Connect DistanceTraveled to the + node and replace the Set Distance node with the Set Distance Traveled node](https://dev.epicgames.com/community/api/documentation/image/5d049c6b-cf98-4554-a0af-1fc27f6d67c8)
6. Drag **AsBPShootingTarget** to the **Event Graph** and select **Get AsBPShootingTarget**. Drag from the node and search for then select **Set DistanceTraveled**. Replace the **Set Distance** node connected to the **True** pin of the **Branch** node. ![Replace the Set Distance node with the Set Distance Traveled node](https://dev.epicgames.com/community/api/documentation/image/3e0b23ee-5757-48e8-90b0-3669c9b22290)
7. **Compile** and **Save** the Blueprint.

### Section Results

In this section you modified **STT\_MoveAlongSpline** to use the **DistanceTraveled** variable from **BP\_ShootingTarget**, instead of a local Distance variable.

## 7 - Test your Results

Press **Play** and shoot at the target. You should see the target spin when it's hit and resume moving after 0.5 seconds.

![The target now rotates when hit](https://dev.epicgames.com/community/api/documentation/image/f605739f-33e4-4b6d-8ebf-b2051d03f7e2)
