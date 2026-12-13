# Grappling Hook Movement Mode

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mover-03-grappling-hook-movement-mode

> Application Version: 5.8

Build a Movement Mode in C++ that gives a character the ability to grapple towards a target.

When you created the sprinting movement modifier in [Sprint Movement Modifier](mover-02-sprint-movement-modifier.md), you only needed to temporarily change an existing movement mode to make the character run faster. For grappling, you need the character to move in a completely new way: fly towards a grapple point in the environment and then fall once reaching that grapple point. To make the character move in this way, you’ll create a new Movement Mode that defines how the player character moves when using the Grappling Hook action.

When the player activates the Grappling Hook action, the new Movement Mode tests if the player is looking at a grapple point in range and starts interpolating the location of the player to the grapple point.

## Create the Grapple Point Blueprint

The grapple point Blueprint is the Actor spawned in the level that the player grapples towards. Your grapple point will have an emissive Material that lights up when the player is looking at it and it’s in grappling range.

### Create an Emissive Material

First, you’ll create a Material and Material Instance to use in the grapple point Blueprint.

> [!NOTE]
> A Material asset defines how a level object is rendered and a Material Instance is a lightweight version of that Material where you can customize exposed Material parameters. Grapple points use a Material Instance so Blueprints can increase the emissive intensity at runtime to indicate the player can grapple to that point.

To create the emissive Material and Material Instance, follow these steps:

1. In the **Content Browser**, in the **Content > Parkour** folder, create a new folder named `Materials`.
2. In the new **Materials** folder, right-click and create a new Material, and name it `M_Emissive`. This will be the parent of the Material Instance used in the Grappling Hook.
3. Open the Material. In the **Material Graph**, in the Material root node, change **Roughness** and **Specular** to **0**.
4. Create a **VectorParameter** node and name it `BaseColor`.
5. Connect the **BaseColor** parameter node’s **RGB** value to the Material root node’s **Base Color** pin.
6. Create another **VectorParameter** and name it `EmissiveColor`. ![Image](https://dev.epicgames.com/community/api/documentation/image/3365946a-9cff-41a3-a516-c742b58053c3)
7. Create a **ScalarParameter** and name it `Intensity`. Set its **Default Value** to **3**.
8. Add a **Multiply** node to multiply **EmissiveColor** and **Intensity**. Connect the result to the Material root node’s **Emissive Color** pin.
9. Click the **BaseColor** parameter node. In the **Details** panel, expand the **Default Value** section and set **R**, **G**, and **B** to **1**. Do the same for **EmissiveColor**. The final Material Graph should look like this: ![Image](https://dev.epicgames.com/community/api/documentation/image/b63537b6-9d2a-4118-879d-9ed5b07bf394)
10. Click **Apply** and **Save**, and close the Material.
11. Return to the **Content Browser**. Right-click **M\_Emissive** and select **Create Material Instance**. Name it `MI_EmissiveBlue`.
12. Open the Material Instance. Override and change these parameter values: Set **EmissiveColor** to a blue color. ![Image](https://dev.epicgames.com/community/api/documentation/image/e1dad899-e3bd-48e7-b1c3-58b2492bb114) Set **Intensity** to **0**. The grapple point should start dull and white and only become emissive and blue when active.
13. Save and close the Material Instance.

### Set up Grapple Point Appearance

In this tutorial, the grapple point is a simple rectangular prism. You can follow this design or create your own look for the grapple points.

To set up the Grapple Point Blueprint, follow these steps:

1. In the **Content Browser**, in the **Content > Parkour > Blueprints** folder, right-click and create a new Blueprint Class.
2. Select **Actor** as the parent class.
3. Name the Blueprint `BP_GrapplePoint` and open it.
4. In the Blueprint Editor, in the **Components** panel, select **DefaultSceneRoot**, click **Add**, and add a **Static Mesh** component. The mesh should be a child of the scene root.
5. Name the mesh component `GrapplePoint`. ![Image](https://dev.epicgames.com/community/api/documentation/image/b206b662-a70a-4117-92dd-fee6cde950cb)
6. In the **Details** panel, set the **Static Mesh** to **SM\_Ramp**.
7. Click **Compile**. > [!TIP] > If you can’t see the mesh in the Viewport, zoom out.
8. In the **Materials** section, set **Element 0** to **MI\_EmissiveBlue**. ![Image](https://dev.epicgames.com/community/api/documentation/image/325f6d8e-7dc7-498a-9f34-742902de0eef)
9. Transform the prism shape so the flat, square side is facing up and is a 0.5m square: Set the **Rotation X** value to **-45**. Set the **Scale X**, **Y**, and **Z** values to **0.5**. ![Image](https://dev.epicgames.com/community/api/documentation/image/956519a8-caed-4153-940b-237f92374a5e)

### Add Grapple Point Logic

The grapple point should test its distance from the player and if the player camera is pointed at the grapple point. If the conditions pass, it should increase its Material’s emissive intensity and start to glow.

#### Store the Player Pawn as a Variable

To get and save the player Pawn, follow these steps:

1. Go to BP\_GrapplePoint’s **EventGraph** tab.
2. From **Event BeginPlay**, drag off the exec pin and create a **Get Player Controller from Input Device** node.
3. Drag off the **Return Value** pin and add a **Get Controlled Pawn** node.
4. Before saving the Pawn object, check if it’s the expected Pawn type. Drag off the **Get Controlled Pawn** node’s **Return Value** pin and add a **Cast to BaseAnimatedMannyPawn** node. > [!TIP] > You cast to the Pawn’s parent `BaseAnimatedMannyPawn` class here because it’s the most general Pawn type that exposes the components you need in this Blueprint (the direction of the Pawn’s camera component in this case).
5. Connect the exec flow from **Get Player Controller** to the **Cast To** node.
6. If the **Cast To** succeeds, store the typed reference to the Pawn: In the **Cast To** node, right-click the **As Base Animated Manny Pawn** pin and select **Promote to Variable**. In the **My Blueprint** panel, rename the new variable `PlayerPawn`. ![Image](https://dev.epicgames.com/community/api/documentation/image/25944b48-1a88-42a4-bff0-58609edd1c67)

#### Change a Grapple Point’s Glow

Every frame, the Blueprint should lower or raise emissive intensity depending on whether the grapple point is within range and in the player’s line of sight.

To make the grapple point stop glowing when grappling conditions aren’t met, follow these steps:

1. In the My Blueprint panel, create a new variable of type float named CurrentIntensity. You’ll use this variable to store the grapple point Material’s current state.
2. From **Event Tick**, create a **Branch** node. This Branch will check if the distance between the grapple point Actor and player is less than 20 meters and returns False if out of range. You’ll set up its Condition later.
3. From the **False** exec pin, add a **Set Current Intensity** node and keep the value **0**. ![Image](https://dev.epicgames.com/community/api/documentation/image/5fb5d7fa-81fd-4a68-8e66-dc95edaeb469)
4. Drag off the **Set** node’s exec pin and add a **Set Scalar Parameter Value on Materials** node: The **Target** should be the **Grapple Point** mesh. For the **Parameter Value** pin, connect the **Set** node’s output pin. For the **Parameter Name**, enter **Intensity**. ![Image](https://dev.epicgames.com/community/api/documentation/image/fa934085-8239-4c3c-a5df-c923f2ffcd08)

To make the grapple point glow when both grappling conditions are met, follow these steps:

1. From the **Branch** node’s **True** pin, add another **Branch** node. This second Branch node compares the vectors of the grapple point and player camera. It returns True if the vectors are roughly aligned (player is looking at the grapple point) and False if they are not aligned (player is looking away). You’ll set up the condition later.
2. Connect the second **Branch** node’s **False** pin to the **Set Current Intensity = 0.0** node so the **False** result of both Branch nodes turns off the grapple point’s glow. ![Image](https://dev.epicgames.com/community/api/documentation/image/4a1a7f65-d676-4a99-bfbc-75134525114f)
3. Select the **Set Current Intensity**, **Set Scalar Parameter**, and **Grapple Point** nodes. Press **Ctrl + D** to duplicate them and move the copies above the originals, after the second **Branch** node.
4. Connect the second **Branch** node’s **True** pin to the new **Set Current Intensity** node, and change the value to `3.0`. ![Image](https://dev.epicgames.com/community/api/documentation/image/8f3c6c8b-0bb1-447a-8ea5-f7f89add70b6)

#### Check for Distance to Player

Now you’ll build the conditions for each Branch node.

To test if the player is in range of the grapple point, subtract the player’s location from the grapple point’s location, get the length of that vector, and check if it is less than 20 meters (2000 units).

> [!NOTE]
> Instead of using a **Distance (Vector)** node, these instructions split the distance calculation into two steps so you can use the result of the subtraction operation for a future calculation.

To add the condition that tests player distance from a grapple point Actor, follow these steps:

1. To the left of the **Event Tick** node, add two **Get Actor Location** nodes, placing one above the other.
2. For the second **Get Actor Location** node, from the **My Blueprint** panel, drag the **Player Pawn** variable onto the **Target** pin.
3. Connect both **Get Actor Location** nodes to a new **Subtract** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/fcfced95-6fc6-4d2e-ab4e-b4e92030e8d1)
4. Drag the **Subtract** node’s output pin and add a **Vector Length** node to calculate the distance.
5. Drag off the **Return Value** pin and add a **Less (<)** node.
6. For the lower value of the **Less** node, enter `2000`.
7. Connect the result to the first **Branch** node’s **Condition** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/222a9aa6-2bc8-4c83-820a-d963c2b32eea)

#### Check for Player Camera Direction

To add the condition that tests player camera direction, follow these steps:

1. Drag off the **Subtract** node’s output pin and add a **Normalize** node above your **Event Tick** logic. Normalizing the vector converts it to a direction only, no length. ![Image](https://dev.epicgames.com/community/api/documentation/image/664273ca-11a8-451d-b5ba-1b0e5acb9f11)
2. Get the direction of the player camera: Under the **Normalize** node, add a **Get Player Pawn** variable reference. Drag off **Player Pawn**’s pin, search for `get camera variable`, and add a **Get Camera** node. Drag off the **Camera** pin and add a **Get Forward Vector** node (in the **Transformation** section of the node actions list).
3. To compare two vector directions, get the dot product of those vectors. Add a **Dot Product** node and connect the **Normalize** and **Get Forward Vector** nodes to the **Dot** node’s inputs. ![Image](https://dev.epicgames.com/community/api/documentation/image/b91710d7-de64-4953-9a96-41eb5523a2b1)
4. The dot product returns a 1 if the vectors are perfectly aligned, 0 if perpendicular, and -1 if the vectors point in the opposite direction. To make the grapple point activate when the player is roughly looking at it rather than aiming directly at it, add some tolerance to the dot product result. Drag off the dot product’s result and add a **Greater (>)** node. Enter `0.88` as the node’s second input.
5. Connect the Greater node’s output pin to the second Branch node’s Condition pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/156550c2-6879-49fe-bcaf-26b0959e3f04) If the dot product of the player and grapple point direction vectors is greater than 0.88, the Branch returns true.
6. Save and compile the Blueprint.

The finished event graph should look like this:

_Blueprint graph snippet:_

```text
Begin Object Class=/Script/BlueprintGraph.K2Node_Event Name="K2Node_Event_0" ExportPath="/Script/BlueprintGraph.K2Node_Event'/Game/Parkour/Blueprints/BP_GrapplingHook.BP_GrapplingHook:EventGraph.K2Node_Event_0'"
   EventReference=(MemberParent="/Script/CoreUObject.Class'/Script/Engine.Actor'",MemberName="ReceiveBeginPlay")
   bOverrideFunction=True
   NodePosX=-16
   NodePosY=192
   bCommentBubblePinned=True
   NodeGuid=CF0FDEEC4A336B491755D6B9D0389300
   CustomProperties Pin (PinId=E25B56AA4FC60E13586CBAA085D6A493,PinName="OutputDelegate",Direction="EGPD_Output",PinType.PinCategory="delegate",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent="/Script/CoreUObject.Class'/Script/Engine.Actor'",MemberName="ReceiveBeginPlay"),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
   CustomProperties Pin (PinId=7DC92DFE46CE4899253AF6AA070B522C,PinName="then",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_0 61EBB875407EA58DBEBD90BD00D195F9,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
End Object
```

<!-- truncated: 10 of 335 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

### Test the Grapple Point

Return to the level editor, add a **BP\_GrapplePoint** to your level, and play the level and check that it's a plain color when looking away, and emissive when looking at it.

![Image](https://dev.epicgames.com/community/api/documentation/image/5088ad28-6f01-4ae3-8d08-799d53c68570)

## Build the Grappling Hook Actor Component

When implementing mechanics with Mover, keep in mind that only one Movement Mode can be active at a time. When a Movement Mode isn’t active, its code isn’t running, so it can’t continuously check for the conditions it requires to activate. To switch between Movement Modes, you need another system that can act as a link between the game, player, and a Movement Mode. You can build a new Actor Component class and add it to your character to act as this link. The Actor Component checks for the conditions required to queue a Movement Mode.

Here, the Grappling Hook Actor Component checks whether the player is aiming at a grapple point in range. If they are, the character can queue the Grappling Hook Movement Mode with the grapple point information gathered by the Actor Component.

> [!TIP]
> When building characters in Unreal Engine, implement character gameplay abilities as Actor Components to keep them modular and reusable across various characters.

### Create the Actor Component Class

To set up a new Grappling Hook component, follow these steps:

1. In Unreal Editor, go to **Tools > New C++ Class**.
2. For the parent class, select **Actor Component**.
3. Name the class `GrapplingHookActorComponent` and click **Create Class**.
4. Similar to BP\_GrapplePoint, the Actor Component also needs to check the player’s range and line of sight to the grapple point. In `GrapplingHookActorComponent.h`, declare the following public variables: `TSubclassOf<AActor> GrapplePointClass`: The type of Actor the component should search for when looking for valid grapple targets in range. > [!NOTE] > `TSubclassOf<Type>` is a variable that stores a class type that inherits from *Type*. You’ll set this to **BP\_GrapplePoint** in the Pawn Blueprint. `float MaxGrappleRange`: How far away the component can detect a BP\_GrapplePoint. The default value is `2000.f` to match BP\_GrapplePoint. `float DotProductThreshold`: Adjusts how aligned the player camera view has to be with the grapple point for the Movement Mode to activate. Set to `0.87f`.
5. Add a `UPROPERTY` macro to all three properties with `EditAnywhere`, `BlueprintReadWrite`, and a category named `“Grapple”` to expose each to the level editor and Blueprints. ```cpp UCLASS( ClassGroup=(Custom), meta=(BlueprintSpawnableComponent) ) class PARKOURGAME_API UGrapplingHookActorComponent : public UActorComponent { GENERATED_BODY() public: // Sets default values for this component's properties UGrapplingHookActorComponent(); UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Grapple") ``` <!-- truncated: 10 of 27 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)
6. Declare a public function named `FindClosestGrappleTarget`. Give it a `UFUNCTION` macro with `BlueprintCallable` and `Category = "Grapple"`. ```cpp public: // Sets default values for this component's properties UGrapplingHookActorComponent(); UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Grapple") TSubclassOf<AActor> GrapplePointClass; UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Grapple") float MaxGrappleRange = 2000.f; ``` <!-- truncated: 9 of 19 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

Your final `GrapplingHookActorComponent.h` should look like this:

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "GrapplingHookActorComponent.generated.h"


UCLASS(ClassGroup = (Custom), meta = (BlueprintSpawnableComponent))
```

<!-- truncated: 10 of 41 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

### Implement the FindClosestGrappleTarget Function

The Grappling Hook component is responsible for finding a grapple point in range, so all of its logic is handled in the `FindClosestGrappleTarget` function. Like BP\_GrapplePoint, this function calculates the distance and line of sight between the player and grapple points. It returns false if there is no valid grapple target, or it returns information about the closest valid grapple target it found.

#### Check for Valid Input and Gather Actor Information

1. In `GrapplingHookActorComponent.cpp` file, add the following `#include` statements: ```cpp #include "Camera/CameraComponent.h" #include "Kismet/GameplayStatics.h" ```
2. Inside the `FindClosestGrappleTarget` function, add an `if` statement to check if the `GrapplePointClass` isn’t set in the component’s properties.
3. In the `if` statement, print a log message to warn the user there is no `GrapplePointClass`, and then return `false`. ```cpp bool UGrapplingHookActorComponent::FindClosestGrappleTarget(FVector& TargetLocation, AActor*& TargetGrapple) const { if (!GrapplePointClass) { UE_LOG(LogTemp, Warning, TEXT("GrappleTargetFinderComponent: GrapplePointClass not set!")); return false; } ```
4. Add an `if` statement to check that the component is attached to an owning `AActor`. If it doesn’t have an owner, return `false`. ```cpp bool UGrapplingHookActorComponent::FindClosestGrappleTarget(FVector& TargetLocation, AActor*& TargetGrapple) const { if (!GrapplePointClass) { UE_LOG(LogTemp, Warning, TEXT("GrappleTargetFinderComponent: GrapplePointClass not set!")); return false; } AActor* Owner = GetOwner(); if (!Owner) ``` <!-- truncated: 10 of 13 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)
5. Get the forward vector of the player’s camera component or the player itself: Declare a new `FVector` named `Forward`. Call `Owner->FindComponentByClass()` on the `CameraComponent` and save a pointer to it. Add an `if` statement to check if the camera component you saved is valid. If the camera component is valid, call `GetForwardVector().GetSafeNormal()` on the camera component and assign that value to Forward. If the camera component isn’t valid, call `GetActorForwardVector().GetSafeNormal()` on the owning character instead. ```cpp // Try to get the camera component UCameraComponent* Camera = Owner->FindComponentByClass<UCameraComponent>(); FVector Forward; if (Camera) { Forward = Camera->GetForwardVector().GetSafeNormal(); } else { // Fallback to Actor forward vector ``` <!-- truncated: 10 of 12 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)
6. To find the closest grapple point, you’ll need to also save the player’s location and a list of all BP\_GrapplePoint instances: Declare a const `FVector` named `OwnerLoc` to store the owning character’s location. Call `GetActorLocation()` to set the value. Declare a `TArray` of `AActor` pointers named `GrapplePoints`. To populate the array, call `UGameplayStatics::GetAllActorsOfClass(UWorld, SearchClass, StorageArray)`. Use `GetWorld()` to retrieve the current `UWorld`, and pass the `GrapplePointClass` and `GrapplePoints` array. ```cpp // Get owner location const FVector OwnerLoc = Owner->GetActorLocation(); // Gather grapple points TArray<AActor*> GrapplePoints; UGameplayStatics::GetAllActorsOfClass(GetWorld(), GrapplePointClass, GrapplePoints); ```
7. Before you loop through all grapple points in the array, declare variables you’ll use and update inside the loop: An `AActor` pointer named `ClosestGrapple`. You’ll update this in the loop when you first find a grapple point in range and any time you find a closer grapple point. A `float` named `ClosestDistSq`. Instead of using square root calculations to find the distance to each grapple point in the array, you’ll use the distance squared. Each time you find a new closest grapple point in the array, you’ll update `ClosestDistSq`. Since you haven’t found a grapple point yet, use the `MaxGrappleRange` as the closest distance. You’ll compare the distance to each element in the array with `ClosestDistSq`. ```cpp AActor* ClosestGrapple = nullptr; float ClosestDistSq = MaxGrappleRange * MaxGrappleRange; ```

#### Check all Grapple Points

To loop through all grapple points and check each for distance and line of sight, follow these steps:

1. Add a `for` loop that loops through each element in the `AActor*` grapple point array. ```cpp for (AActor* GrapplePoint : GrapplePoints) { ```
2. Inside the loop, first check that the `GrapplePoint` element is valid. If it’s not valid, skip that iteration of the loop.
3. Just like with BP\_GrapplePoint, you’ll need to calculate the dot product between the direction the player is facing and the direction from the player to the grapple point: Declare a `const FVector` to subtract the player’s location from the `GrapplePoint’`s location and then get the safe normal of the result. ```cpp const FVector ToGrapplePoint = (GrapplePoint->GetActorLocation() - OwnerLoc).GetSafeNormal(); ``` Use F`Vector::DotProduct()` to calculate the dot product between `Forward` and `ToGrapplePoint` and save the result. ```cpp const float Dot = FVector::DotProduct(Forward, ToGrapplePoint); ```
4. Get the `FVector::DistSquared()` from `OwnerLoc` to this `GrapplePoint`. ```cpp const float DistSq = FVector::DistSquared(OwnerLoc, GrapplePoint->GetActorLocation()); ```
5. Move to the next iteration of the loop if either: `Dot` (the alignment of player camera versus grapple point) is less than the `DotProductThreshold`. The distance to this grapple point is greater than the distance to the closest grapple point you’ve found so far. ```cpp // Dot product closer to 1 = looking directly at grappling point. 0.87 -> Arbitrary number that is more forgiving if (Dot < DotProductThreshold) continue; if (DistSq > ClosestDistSq) continue; ```
6. Check if there are any obstructing objects like walls between the player and the grapple point: Declare a `FHitResult` named `Hit` to store line trace hit result information. > [!NOTE] > `FHitResult` is a struct in UE that stores information about the result of a collision query, including the Actor or component that was hit and where you hit it. Declare a `FCollisionQueryParams` struct instance named `Params` to configure how the line trace behaves. The `FCollisionQueryParams` constructor takes the following arguments: `FCollisionQueryParams Params(TraceName, UseComplexCollision, IgnoreActor)` `TraceName`: Add a debug tag with `SCENE_QUERY_STAT(GrappleTrace)`. `UseComplexCollision`: Use true for more precise collision detection because grappling requires additional accuracy. `IgnoreActor`: Use `Owner` to make the line trace ignore the character when performing the trace. ```cpp // Line trace to check whether there's a wall FHitResult Hit; FCollisionQueryParams Params(SCENE_QUERY_STAT(GrappleTrace), true, Owner); ``` Perform a line trace from the character’s location to this grapple point’s location. Use `GetWorld()->LineTraceSingleByChannel()` passing: `Hit`: The FHitResult to store hit result information in: `OwnerLoc`: The start of the trace `GrapplePoint->GetActorLocation()`: The end of the trace. The collision channel for the trace: `ECC_Visibility` > [!TIP] > Use `ECC_Visibility` for line-of-sight camera checks. A `FCollisionQueryParams` object: `Params` Save the result in a `bool` named `bHit`. ```cpp bool bHit = GetWorld()->LineTraceSingleByChannel( Hit, OwnerLoc, GrapplePoint->GetActorLocation(), ECC_Visibility, Params ); ```
7. Add an `if` statement that checks if the line trace hit an object and that object is not this grapple point: If `true`, skip to the next loop iteration. If `false`, that means you’ve found a close grapple point that is visible. Update `ClosestDistSq` to this grapple point’s distance and update `ClosestGrapple` to this grapple point Actor. ```cpp if (bHit && Hit.GetActor() != GrapplePoint) { // Something blocking (wall) continue; } // Grapple Point valid and visible ClosestDistSq = DistSq; ClosestGrapple = GrapplePoint; ```
8. If no grapple points are found in range, `ClosestGrapple` is still null after the loop finishes. Add an `if` statement to check if `ClosestGrapple` has a value: If it has a value, set the `TargetLocation` and `TargetGrapple` output variables, and return true. You’ll use these variables later in Blueprints to queue the Grappling Hook Movement Mode. Otherwise, return `false`. ```cpp if (ClosestGrapple) { TargetLocation = ClosestGrapple->GetActorLocation(); TargetGrapple = ClosestGrapple; return true; } return false; ```
9. Save and compile your code.

Now, the `FindClosestGrappleTarget()` function returns false if there are no targets in range, if the player is not looking at any targets, or if there’s a wall blocking all potential targets.

Your finished `GrapplingHookActorComponent.cpp` file should look like this:

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.

#include "GrapplingHookActorComponent.h"
#include "Camera/CameraComponent.h"
#include "Kismet/GameplayStatics.h"

// Sets default values for this component's properties
UGrapplingHookActorComponent::UGrapplingHookActorComponent()
{
	// Set this component to be initialized when the game starts, and to be ticked every frame. 
```

<!-- truncated: 10 of 114 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

## Create the Grappling Hook Movement Mode

The Grappling Hook Movement Mode is where the actual movement code resides, and it gets activated when the Grappling Hook component returns a valid grapple point and target location.

When active, this Movement Mode interpolates the location of the player to the target location, and then launches them in the direction of the movement. It also attaches the player’s Cable Component to the grapple point instance while grappling.

To see how the default Walking and Falling Movement Modes are implemented, you can find their classes in `/All/EngineData/Plugins/Classes_Mover/Mover/Public/DefaultMovementSet/Modes`. They provide a base template to work with when implementing custom movement modes. In the Grappling Hook Movement Mode, the player won’t have much control over the player character,  so it functions somewhat similar to the Falling Movement Mode.

### Create and Set Up a New Movement Mode Class

First, create the Movement Mode class and add the necessary includes, forward declarations, and overrides.

To set up a new Movement Mode class, follow these steps:

1. In Unreal Editor, go to **Tools > New C++ Class**.
2. In the **Choose Parent Class** window, click **All Classes**, search for `BaseMovementMode`, and select that as the parent class. ![Image](https://dev.epicgames.com/community/api/documentation/image/0b415683-34c4-4ec7-ad4b-bea6caf0e1be)
3. Name the class `GrapplingHookMovementMode` and click **Create Class**.
4. In the header file, add an include for `CableComponent`: ```cpp #include "CoreMinimal.h" #include "MovementMode.h" #include "CableComponent.h" #include "GrapplingHookMovementMode.generated.h" ``` The Cable Component attaches itself to the grapple point when grappling.
5. To support the Movement Mode functionality, include a forward declaration for Legacy Movement Settings: ```cpp class UCommonLegacyMovementSettings; ``` > [!TIP] > Movement Modes use Common Legacy Movement Settings to access shared movement configuration values, such as acceleration, gravity, and movement speed.
6. In the class declaration, add `Blueprintable` and `BlueprintType` specifiers to the `UClass` macro.
7. Add a `public` section and declare a constructor. ```cpp UCLASS(Blueprintable, BlueprintType) class PARKOURGAME_API UGrapplingHookMovementMode : public UBaseMovementMode { GENERATED_BODY() public: UGrapplingHookMovementMode(const FObjectInitializer& ObjectInitializer); }; ``` > [!TIP] > Tip: The constructor includes `FObjectInitializer` so the Movement Mode can register shared movement settings during initialization.
8. Override `BaseMovementMode`’s core Movement Mode functions: `GenerateMove_Implementation`: Builds the movement intent (what movement should happen). `SimulationTick_Implementation`: Applies the actual movement simulation each frame. ```cpp public: UGrapplingHookMovementMode(const FObjectInitializer& ObjectInitializer); virtual void GenerateMove_Implementation(const FMoverSimContext& SimContext, const FMoverTickStartData& StartState, const FMoverTimeStep& TimeStep, FProposedMove& OutProposedMove) const override; virtual void SimulationTick_Implementation(const FSimulationTickParams& Params, FMoverTickEndData& OutputState) override; ``` In this Movement Mode, Simulation Tick will handle all movement since grappling input is only processed when the Movement Mode is activated, and no other input should affect the character when grappling. `GenerateMove_Implementation` isn’t used for movement here, but is still required because Mover expects Movement Modes to define their own generate-move step.
9. Add a `protected` section and declare the following properties and overrides: ```cpp protected: UPROPERTY() TObjectPtr<const UCommonLegacyMovementSettings> CommonLegacySettings; virtual void Deactivate(const FMoverEventContext& Context, FName NextModeName, const FMoverSimContext& SimContext) override; virtual void OnRegistered(const FName ModeName, const FMoverSimContext& SimContext) override; virtual void OnUnregistered(const FMoverSimContext& SimContext) override; ``` > [!NOTE] > The protected section of the Movement Mode’s header contains internal state and engine functions that are used by the Movement Mode.
10. In `GrapplingHookMovementMode.cpp`, add the following includes: ```cpp #include "GrapplingHookMovementMode.h" #include "MoveLibrary/MovementUtils.h" #include "MoveLibrary/FloorQueryUtils.h" #include "MoverComponent.h" #include "DefaultMovementSet/Settings/CommonLegacyMovementSettings.h" #include "DefaultMovementSet/InstantMovementEffects/BasicInstantMovementEffects.h" #include UE_INLINE_GENERATED_CPP_BY_NAME(GrapplingHookMovementMode) ``` > [!NOTE] > `UE_INLINE_GENERATED_CPP_BY_NAME` ensures Unreal Engine includes the generated code for this class as part of this compilation unit. It’s a modern UE build pattern that manages .gen.cpp files for you.
11. Add the constructor for the Movement Mode. ```cpp UGrapplingHookMovementMode::UGrapplingHookMovementMode(const FObjectInitializer& ObjectInitializer) : Super(ObjectInitializer) { SharedSettingsClasses.Add(UCommonLegacyMovementSettings::StaticClass()); GameplayTags.AddTag(Mover_IsOnGround); } ``` > [!NOTE] > The constructor initializes the Movement Mode by registering shared settings and adding default gameplay tags. Here, you are registering this movement mode as “grounded” in the Mover system for state checks.

### Implement GenerateMove

For your grappling Movement Mode, this function should retrieve the Pawn’s Mover Component, input data, current sync state, and delta time before any grapple-specific logic runs. GenerateMove runs every frame.

To implement the `GenerateMove_Implementation` override, follow these steps:

1. Implement the function and add the following standard set up for any Movement Mode: ```cpp //Movement will be handled by simulation tick void UGrapplingHookMovementMode::GenerateMove_Implementation(const FMoverSimContext& SimContext, const FMoverTickStartData& StartState, const FMoverTimeStep& TimeStep, FProposedMove& OutProposedMove) const { const UMoverComponent* MoverComp = GetMoverComponent(); const FCharacterDefaultInputs* CharacterInputs = StartState.InputCmd.InputCollection.FindDataByType<FCharacterDefaultInputs>(); const FMoverDefaultSyncState* StartingSyncState = StartState.SyncState.SyncStateCollection.FindDataByType<FMoverDefaultSyncState>(); check(StartingSyncState); const float DeltaSeconds = TimeStep.StepMs * 0.001f; } ```

### Add Standard Setup Code to SimulationTick

`SimulationTick_Implementation` is where movement is handled. To start implementing this function, you’ll first need to add the following block of code that sets up any type of Movement Mode:

```cpp
void UGrapplingHookMovementMode::SimulationTick_Implementation(const FSimulationTickParams& Params, FMoverTickEndData& OutputState)
{
	/*
	// --- Standard Movement Mode Setup Code STARTS ---
	*/
	UMoverComponent* MoverComp = GetMoverComponent();
	const FMoverTickStartData& StartState = Params.StartState;
	// The component this Movement Mode is responsible for moving 
USceneComponent* UpdatedComponent = Params.MovingComps.UpdatedComponent.Get();
	UPrimitiveComponent* UpdatedPrimitive = Params.MovingComps.UpdatedPrimitive.Get();
```

<!-- truncated: 10 of 68 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

This code gathers the standard Movement Mode context, validates required components, pulls the starting sync and input data, converts delta time, and prepares working variables for movement and orientation updates. You’ll use this block of code again when setting up your wall running Movement Mode in the next module of this tutorial series.

> [!TIP]
> This tutorial shows all standard setup code; however, after you’ve finished implementing the Movement Mode, you can optionally trim any local variables you don’t end up using.

### Set Up and Validate Grappling-Specific Properties

Next, in `SimulationTick_Implementation`, perform a one-time initialization of the class’ properties when the Movement Mode becomes active. This initialization sets some variables only once at the start of the movement.

Because of how the Movement Mode is queued in Blueprints, the first frame is evaluated by the `SimulationTick` function before the `TargetLocation` is initialized. Therefore, it’s useful to have a boolean tracking if `TargetLocation` has already been initialized.

To declare and initialize grappling-related properties and components, follow these steps:

1. In the header file, declare the following public variables: A `bool` to track if initialization has been completed: ```cpp // Tracks if grapple setup has already run bool bIsLocationInitialized = false; ``` A `UPROPERTY` for the location of the target, the grapple point Actor at that target, and the character’s grapple Cable Component: ```cpp // The location to move the character towards. Blueprints sets this to the target grapple point's location when switching to this Movement Mode. UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Mover") FVector TargetLocation = FVector::ZeroVector; // The BP_GrapplePoint Actor to attach the cable component to. Blueprints sets this when switching to this movement. UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Mover") AActor* TargetGrapplePoint; // The character's grapple cable component UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Grapple") ``` <!-- truncated: 10 of 11 lines --> — see [source](mover-03-grappling-hook-movement-mode.md) Two `FVectors` for the character’s starting position and direction towards the grapple point. ```cpp // The character's position when the grapple begins FVector StartLocation = FVector(0, 0, 0); // Normalized direction from start location to grapple target FVector GrappleDirection = FVector(0, 0, 0); ``` Two `float` values to control the speed and time of the grapple movement. ```cpp // The character's travel speed (cm/s) while grappling UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Mover") float GrappleSpeed = 6000.f; // Total time of the grapple movement (or the time it takes for the Alpha to go from 0 to 1). float TotalTime = 0.5f; ``` > [!NOTE] > You won’t use `TotalTime`’s default value, but it’s best practice to set one to ensure the variable is initialized.
2. In the `.cpp` file, at the end of `SimulationTick_Implementation`, add an `if` statement to check if `TargetLocation` is set and not 0. ```cpp void UGrapplingHookMovementMode::SimulationTick_Implementation(const FSimulationTickParams& Params, FMoverTickEndData& OutputState) { /* // --- Standard Movement Mode Setup Code STARTS --- */ UMoverComponent* MoverComp = GetMoverComponent(); const FMoverTickStartData& StartState = Params.StartState; // The component this Movement Mode is responsible for moving USceneComponent* UpdatedComponent = Params.MovingComps.UpdatedComponent.Get(); UPrimitiveComponent* UpdatedPrimitive = Params.MovingComps.UpdatedPrimitive.Get(); ``` <!-- truncated: 10 of 75 lines --> — see [source](mover-03-grappling-hook-movement-mode.md) > [!NOTE] > When the Movement Mode is queued, `TargetLocation` and similar variables won’t be set in the first frame, so make sure values are set before changing movement.
3. Add another `if` statement to handle one-time variable initialization when the Movement Mode is first activated. ```cpp if (TargetLocation != FVector::ZeroVector) { // Initialize grapple state, storing start location and direction to the target if (!bIsLocationInitialized) { } } ```
4. Set the player’s `StartLocation` by calling `GetActorLocation()` on the Mover Component’s owner.
5. Set the player’s `GrappleCable` by calling `FindComponentByClass<UCableComponent>()`. ```cpp if (TargetLocation != FVector::ZeroVector) { // Initialize grapple state, storing start location and direction to the target if (!bIsLocationInitialized) { StartLocation = MoverComp->GetOwner()->GetActorLocation(); GrappleCable = MoverComp->GetOwner()->FindComponentByClass<UCableComponent>(); } } ```
6. In a new `if` statement, check that the `GrappleCable` is valid. ```cpp if (TargetLocation != FVector::ZeroVector) { // Initialize grapple state, storing start location and direction to the target if (!bIsLocationInitialized) { StartLocation = MoverComp->GetOwner()->GetActorLocation(); GrappleCable = MoverComp->GetOwner()->FindComponentByClass<UCableComponent>(); // --- New Code Start --- if (!GrappleCable) ``` <!-- truncated: 10 of 18 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)
7. Add another `if` statement to check that the `TargetGrapplePoint` is valid. ```cpp if (TargetLocation != FVector::ZeroVector) { // Initialize grapple state, storing start location and direction to the target if (!bIsLocationInitialized) { StartLocation = MoverComp->GetOwner()->GetActorLocation(); GrappleCable = MoverComp->GetOwner()->FindComponentByClass<UCableComponent>(); if (!GrappleCable) { ``` <!-- truncated: 10 of 25 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)
8. Use a Time = Distance/Speed calculation to calculate the `TotalTime`. Add `0.1` to the result as a minimum duration and ensure the grapple always takes a small amount of time to prevent snapping. ```cpp if (!TargetGrapplePoint) { if (GEngine) GEngine->AddOnScreenDebugMessage(-1, 2.f, FColor::Red, TEXT("No valid grapple target found!")); return; } // --- New Code Start --- TotalTime = 0.1f + (TargetLocation - StartLocation).Size() / GrappleSpeed; // --- New Code End --- ```
9. Set `GrappleDirection` to the safe normal of the vector from `StartLocation` to `TargetLocation`. ```cpp TotalTime = 0.1f + (TargetLocation - StartLocation).Size() / GrappleSpeed; // --- New Code Start --- GrappleDirection = (TargetLocation - StartLocation).GetSafeNormal(); // --- New Code End --- ```
10. Finish setting up the `GrappleCable` so the player can see the cable attaching to the grapple point: Set the visibility of `GrappleCable` to true. Call `SetAttachEndToComponent` on the `GrappleCable` to set the `TargetGrapplePoint`’s root component as the attachment point. ```cpp TotalTime = 0.1f + (TargetLocation - StartLocation).Size() / GrappleSpeed; GrappleDirection = (TargetLocation - StartLocation).GetSafeNormal(); // --- New Code Start --- GrappleCable->SetVisibility(true); GrappleCable->SetAttachEndToComponent(TargetGrapplePoint->GetRootComponent()); // --- New Code End --- ```
11. You’ve finished setting up and validating grappling variables, so at the end of if `(!bIsLocationInitialized)`, set `bIsLocationInitialized` to true so this code only runs once when the player first enters the Grappling Hook Movement Mode. ```cpp if (TargetLocation != FVector::ZeroVector) { // Initialize grapple state, storing start location and direction to the target if (!bIsLocationInitialized) { StartLocation = MoverComp->GetOwner()->GetActorLocation(); GrappleCable = MoverComp->GetOwner()->FindComponentByClass<UCableComponent>(); if (!GrappleCable) { ``` <!-- truncated: 10 of 32 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

### Implement Grappling-Specific Movement Logic

To advance and track the grapple movement, follow these steps:

1. In the header file, in the `public` section, declare two more `float` variables: ```cpp // How long the current grapple movement has been active float ElapsedTime = 0.f; // Velocity (cm/s) applied after grappling is complete UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Mover") float GrappleExitVelocity = 2500.f; ```
2. In the `.cpp` file, outside of the if (!bIsLocationInitialized) statement, update ElapsedTime, adding DeltaSeconds (the time that has passed since the last frame).
3. You’ll use linear interpolation (lerp) to move the player from their start location to the grapple point over time. Declare a `float` named `Alpha` to represent the blend value of the Lerp. The player is at their start position when the time is 0, and at the grapple point when the time is `TotalTime`. ```cpp if (TargetLocation != FVector::ZeroVector) { // Initialize grapple state, storing start location and direction to the target if (!bIsLocationInitialized) { StartLocation = MoverComp->GetOwner()->GetActorLocation(); GrappleCable = MoverComp->GetOwner()->FindComponentByClass<UCableComponent>(); if (!GrappleCable) { ``` <!-- truncated: 10 of 36 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)
4. Declare an FVector named `LocationToPlaceActor`. Use the `Lerp` function from Unreal Engine’s `FMath` utility library to calculate where the player should be in this frame. ```cpp // Lerping location based on Alpha (Elapsed Time over Total Time) ElapsedTime += DeltaSeconds; float Alpha = ElapsedTime / TotalTime; // --- New Code Start --- FVector LocationToPlaceActor = FMath::Lerp(StartLocation, TargetLocation, Alpha); // --- New Code End --- ```
5. The setup code at the beginning of `SimulationTick` declared a scene component named `UpdatedComponent`, which is the component the Movement Mode is responsible for moving (usually the Pawn’s root collision component). Call `SetWorldLocation()` on `UpdatedComponent` to move it to `LocationToPlaceActor`. ```cpp // Lerping location based on Alpha (Elapsed Time over Total Time) ElapsedTime += DeltaSeconds; float Alpha = ElapsedTime / TotalTime; FVector LocationToPlaceActor = FMath::Lerp(StartLocation, TargetLocation, Alpha); // --- New Code Start --- UpdatedComponent->SetWorldLocation(LocationToPlaceActor); // --- New Code End --- ```
6. Set `UpdatedComponent’`s `ComponentVelocity` to `GrappleDirection * GrappleExitVelocity`. ```cpp // Lerping location based on Alpha (Elapsed Time over Total Time) ElapsedTime += DeltaSeconds; float Alpha = ElapsedTime / TotalTime; FVector LocationToPlaceActor = FMath::Lerp(StartLocation, TargetLocation, Alpha); UpdatedComponent->SetWorldLocation(LocationToPlaceActor); // --- New Code Start --- UpdatedComponent->ComponentVelocity = GrappleDirection * GrappleExitVelocity; // --- New Code End --- ```
7. Now that you’ve moved the component, you have to report that movement to Mover using the `OutputSyncState`. The position, rotation and velocity of `UpdatedComponent` and `OutputSyncState` must match so the visual component and the Mover system’s internal state stay in sync. Call `OutputSyncState.SetTransforms_WorldSpace`, which has the following mandatory arguments: `OutputSyncState.SetTransforms_WorldSpace(FVector Location, FRotator Orientation, FVector WorldVelocity, FVector AngularVelocity, UPrimitiveComponent *RelativeBase = (UPrimitiveComponent*)nullptr)` ```cpp // Lerping location based on Alpha (Elapsed Time over Total Time) ElapsedTime += DeltaSeconds; float Alpha = ElapsedTime / TotalTime; FVector LocationToPlaceActor = FMath::Lerp(StartLocation, TargetLocation, Alpha); UpdatedComponent->SetWorldLocation(LocationToPlaceActor); UpdatedComponent->ComponentVelocity = GrappleDirection * GrappleExitVelocity; // --- New Code Start --- OutputSyncState.SetTransforms_WorldSpace(LocationToPlaceActor, ``` <!-- truncated: 10 of 13 lines --> — see [source](mover-03-grappling-hook-movement-mode.md) > [!TIP] > For multiplayer games, `OutputSyncState` keeps the server synced with clients.

### End the Grappling Movement

To finish and transition out of the grapple movement when the player reaches the target, follow these steps:

1. After moving the player and updating `OutputSyncState`, check if the player has reached the grapple point. Add an `if` statement that checks if `Alpha` is close to `1`. ```cpp // Lerping location based on Alpha (Elapsed time over Total Time) ElapsedTime += DeltaSeconds; float Alpha = ElapsedTime / TotalTime; FVector LocationToPlaceActor = FMath::Lerp(StartLocation, TargetLocation, Alpha); UpdatedComponent->SetWorldLocation(LocationToPlaceActor); UpdatedComponent->ComponentVelocity = GrappleDirection * GrappleExitVelocity; OutputSyncState.SetTransforms_WorldSpace(LocationToPlaceActor, UpdatedComponent->GetComponentRotation(), ``` <!-- truncated: 10 of 19 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)
2. Inside the `if` statement, reset the following variables: `ElapsedTime` `bIsLocationInitialized` `TargetLocation`
3. Set the visibility of `GrappleCable` to `false` to hide the cable in game when the player has finished using it. You only want the cable to be visible when using the grappling hook. > [!NOTE] > Normally, you’d also want to stop cable simulations and updates when it isn’t visible to reduce unnecessary calculations.
4. Queue the Falling Movement Mode. ```cpp //If Alpha is close to 1, Queue "Falling" Movement Mode and reset variables. if (Alpha >= 0.99f) { // --- New Code Start --- ElapsedTime = 0.f; bIsLocationInitialized = false; TargetLocation = FVector::ZeroVector; GrappleCable->SetVisibility(false); MoverComp->QueueNextMode("Falling", false); // --- New Code End --- ``` <!-- truncated: 10 of 11 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

Your finished `SimulationTick_Implementation` function should look like this:

```cpp
void UGrapplingHookMovementMode::SimulationTick_Implementation(const FSimulationTickParams& Params, FMoverTickEndData& OutputState)
{
	/*
	// --- Standard Movement Mode Setup Code STARTS ---
	*/
	UMoverComponent* MoverComp = GetMoverComponent();
	const FMoverTickStartData& StartState = Params.StartState;
	// The component this Movement Mode is responsible for moving 
	USceneComponent* UpdatedComponent = Params.MovingComps.UpdatedComponent.Get();
	UPrimitiveComponent* UpdatedPrimitive = Params.MovingComps.UpdatedPrimitive.Get();
```

<!-- truncated: 10 of 120 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

### Implement Deactivate()

`Deactivate()` runs when the Movement Mode stops being active, or when the player switches to another Movement Mode. Use this function to clean up any state or references the Movement Mode was using.

If the game or player interrupts the grappling movement, you want to perform the same variable cleanup you did when the grapple movement finished successfully.

To implement `Deactivate()`, follow these steps:

1. Add the function header and call `Super::Deactivate();` inside the function.
2. Copy and paste the same four properties you reset at the end of `SimulationTick`. ```cpp // Reset variables when Movement Mode stops being active void UGrapplingHookMovementMode::Deactivate(const FMoverEventContext& Context, FName NextModeName, const FMoverSimContext& SimContext) // Same thing as if Alpha gets close to 1 - Cleaning references and resetting variables { Super::Deactivate(Context, NextModeName, SimContext); TargetLocation = FVector::ZeroVector; ElapsedTime = 0.f; GrappleCable->SetVisibility(false); bIsLocationInitialized = false; } ```

### Implement OnRegistered() and OnUnregistered()

`OnRegistered()` runs once when the Movement Mode is connected to the Mover system and ready to use. Use it to perform one-time set up of references like shared settings.

To implement `OnRegistered()`, follow these steps:

1. Add the function header and call `Super::OnRegistered(ModeName)` inside the function.
2. Get a reference to `CommonLegacyMovementSettings`.
3. Get a reference to the player character’s `MoverComponent`. ```cpp void UGrapplingHookMovementMode::OnRegistered(const FName ModeName, const FMoverSimContext& SimContext) { Super::OnRegistered(ModeName, SimContext); CommonLegacySettings = GetMoverComponent()->FindSharedSettings<UCommonLegacyMovementSettings>(); ensureMsgf(CommonLegacySettings, TEXT("Failed to find instance of CommonLegacyMovementSettings on %s. Movement may not function properly."), *GetPathNameSafe(this)); } ```

`OnUnregistered()` runs when the Movement Mode is removed from the `MoverComponent`, such as when the `MoverComponent` is destroyed. Use it for final cleanup, such as unbinding events or clearing external references. For example, if this Movement Mode had subscribed to an event on another component, you would unbind it here. The grappling Movement Mode doesn’t require any cleanup here, but this is an example to show the full Movement Mode lifecycle.

To implement `OnUnregistered()`, follow these steps:

1. Call the parent function.
2. Reset any references set in `OnRegistered()` (like `CommonLegacySettings`). ```cpp void UGrapplingHookMovementMode::OnUnregistered(const FMoverSimContext& SimContext) { CommonLegacySettings = nullptr; Super::OnUnregistered(SimContext); } ```
3. Compile and save your code.

### Complete Code

Your finished `GrapplingHookMovementMode.h` file should look like this:

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.

#pragma once

#include "CoreMinimal.h"
#include "MovementMode.h"
#include "CableComponent.h"
#include "GrapplingHookMovementMode.generated.h"

class UCommonLegacyMovementSettings;
```

<!-- truncated: 10 of 68 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

Your finished `GrapplingHookMovementMode.cpp` file should look like this:

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.


#include "GrapplingHookMovementMode.h"
#include "MoveLibrary/MovementUtils.h"
#include "MoveLibrary/FloorQueryUtils.h"
#include "MoverComponent.h"
#include "DefaultMovementSet/Settings/CommonLegacyMovementSettings.h"
#include "DefaultMovementSet/InstantMovementEffects/BasicInstantMovementEffects.h"
```

<!-- truncated: 9 of 162 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

## Add Grapple to the Character Blueprint

Now that you’ve implemented the movement behavior, you can add the Movement Mode to BP\_ParkourPawn.

### Add the Movement Mode

To add the grappling Movement Mode to the player character, follow these steps:

1. In Unreal Editor, open your Pawn Blueprint.
2. In the **Components** panel, click **Add** to add a **GrapplingHookActor** component.
3. Select the **ExtendedCharacterMoverComponent**.
4. In the **Details** panel, in the **Mover** section, expand **Movement Modes**.
5. Click (**+**) next to the **Movement Modes** category heading to add another map element.
6. Enter `GrapplingHook` as the mode name. You’ll reference this name in Event Graph logic.
7. In the new map element’s dropdown list, select **Grappling Hook Movement Mode**. ![Image](https://dev.epicgames.com/community/api/documentation/image/51eed693-b945-4baa-8b08-c946da460370)

### Connect the Grapple Point Class

Your character’s Grappling Hook Actor Component handles finding grapple targets. When you implemented this Actor Component, you exposed a **Grapple Point Class** property to Blueprints to tell the component what type of Actor and level object to use for grappling.

To tell the Grappling Hook Actor Component to search for BP\_GrapplePoint level objects, follow these steps:

1. In the **Components** panel, select **GrapplingHookActor**.
2. In the **Details** panel, in the **Grapple** section, for **Grapple Point Class**, select **BP\_GrapplePoint**.

### Add the Cable Component

To add the Cable Component to the character, follow these steps:

1. In the **Components** panel, select the **SK\_Mannequin** component.
2. Click **+ Add**, and select **Cable**. Name it `GrapplingCable`. ![Image](https://dev.epicgames.com/community/api/documentation/image/8944d858-2945-49ed-a798-4d18419a5733)
3. With the Cable Component selected, in the **Details** panel, in the **Sockets** section, for **Parent Socket**, click the folder search icon and select the **hand\_r** bone. ![Image](https://dev.epicgames.com/community/api/documentation/image/5b00a705-85a7-4995-b121-a0a32058415d)
4. In the **Cable** section, set: **Cable Length** to `300`. **Num Segments** to `5`. **Cable > Advanced > Skip Cable Update when Not Visible** to **True**.
5. In the **Cable Rendering** section, set **Cable Width** to `8`. ![Image](https://dev.epicgames.com/community/api/documentation/image/77e76f46-b30e-4e68-84e5-7c1354af647b)
6. In the **Rendering** section, turn off **Visible by default**.

### Queue the Movement Mode

The input action logic in the Pawn’s event graph should search for a valid grapple target and queue the `GrapplingHookMovementMode` if `FindClosestGrappleTarget()` finds a target.

> [!TIP]
> When working in node graphs, ensure **Context Sensitive** is enabled in the node actions list as often as possible so Unreal Engine can automatically add appropriate targets to function nodes for you.

To queue the Movement Mode, follow these steps:

1. Go to the Pawn’s **EventGraph** tab and go to the groups of nodes that capture various movement inputs.
2. Right-click in the empty area of the graph, search for `IA_GrapplingHook`, and create a new **IA\_GrapplingHook** node (in the **Enhanced Action Event** category).
3. Click the arrow at the bottom of the node to see more pin options. From the **Started** exec pin, create a **Branch** node. You only want to queue grappling if there is a valid grapple point in range. ![Image](https://dev.epicgames.com/community/api/documentation/image/cc9bb86f-9dc9-471d-940e-01638edca01c)
4. Drag off the **Condition** pin and add a **Find Closest Grapple Target** function node. Unreal Engine automatically adds the **GrapplingHookActor** component as the Target. > [!TIP] > You created `FindClosestGrappleTarget()` in the `GrapplingHookActor` component class.
5. Drag off the **Branch** node’s **True** pin and add a **Queue Next Movement Mode** node. Unreal Engine automatically adds the Pawn’s **Mover Component** as the **Target**.
6. For the **Desired Mode Name** pin, enter `GrapplingHook`. This must match the name you entered in the **Movement Modes** list in the Mover Component’s **Details** panel. ![Image](https://dev.epicgames.com/community/api/documentation/image/aad1e85d-0715-45af-997d-079c73db8389)
7. Save and compile the Blueprint.

### Send Grapple Point Information to the Movement Mode

Your game can now queue the new Movement Mode, but before the first frame of the Movement Mode runs, you’ll need to tell it about the grapple target. Use the **OnMovementModeChanged** event to set up a Movement Mode instance with the information it needs to perform the movement behavior.

To execute logic when the Grappling Hook Movement Mode becomes active, follow these steps:

1. In the **My Blueprint** panel, in the **Graphs** section, expand **EventGraph** and double-click **Event OnMovementModeChanged\_Event** to go to that node in the graph.
2. Delete all nodes connected to the event node. ![Image](https://dev.epicgames.com/community/api/documentation/image/e2890506-f31b-4036-9f53-732ceb993ddd)
3. Drag off the event node’s exec pin and add a **Switch on Name** node.
4. Set up the **Switch on Name** node to have an output for your Grappling Hook movement mode: In the node, click **Add pin**. In the **Details** panel, uncheck **Has Default Pin**. Expand the **Pin Names** array and rename the first element to `GrapplingHook`. ![Image](https://dev.epicgames.com/community/api/documentation/image/5e6e2084-68e2-42fd-aa7c-4048ec40312b) > [!NOTE] > With a **Switch on Name** node, you can branch off to different configurations depending on which Movement Mode has activated. You’ll add a Wall Running option to this Switch in the next part of this tutorial series.
5. Connect the event’s **New Movement Mode Name** pin to the **Switch** node’s **Selection** pin.

Now that you know grappling is active, first get the character’s Grappling Hook Movement Mode object from the Mover Component so you can access that instance’s `TargetLocation` and `TargetGrapplePoint` variables. `FindMovementModeByName` returns a base class Movement Mode object, so you need to use a **Cast To** node on that object to treat it as a Grappling Hook Movement Mode object and access variables specific to that Movement Mode class.

To access the character’s Grappling Hook Movement Mode object, follow these steps:

1. Drag off the **Switch** node’s **Grappling Hook** pin and add a **Cast To GrapplingHookMovementMode** node.
2. To the left of the **Cast To** node, add a **Find Movement Mode by Name** function node (where the Target is your **Extended Character Mover Component**).
3. Set up the **Find Movement Mode by Name** node: Connect the **Return Value** to the **Cast To** node’s **Object** pin. For the **Movement Mode Name**, enter `GrapplingHook`. ![Image](https://dev.epicgames.com/community/api/documentation/image/3812f9cd-a81a-4160-88f9-1aa661081626)

To find the closest grapple target and send its information to the Movement Mode instance, follow these steps:

1. Below the **Cast To** node, add a **Find Closest Grapple Target** function node (where the target is **GrapplingHookActor**).
2. Right-click the **Target Location** pin and click **Split Struct Pin**. ![Image](https://dev.epicgames.com/community/api/documentation/image/cba62ca0-a37e-4ed1-9734-dcc79fe42049) > [!NOTE] > You’ll need to apply an offset to the location’s Z value to lower the character relative to the grapple point, so split the vector into three separate values.
3. Drag off the **Cast To**’s top exec pin and add a **Set TargetLocation** node (under **Class > Grappling Hook Movement Mode** in the node actions list).
4. Set up the **Set TargetLocation** node: Right-click the **Target Location** pin and select **Split Struct Pin**. Connect the **Cast To** node’s **As Grappling Hook Movement Mode** pin to the **Set** node’s **Target** pin. Connect the **Find Closest Grapple Target** node’s **Target Location X** and **Y** pins to the corresponding pins in the **Set** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/9db34743-ae6f-4bc8-9866-ee581ba2a894) Connect the function node’s **Target Location Z** pin to a new **Subtract** node, and connect the result to the **Set** node’s **Z** pin. In the **My Blueprint** panel, create a new **float** variable named **GrappleZAxisOffset**. Compile the Blueprint, set its default value to `100`, and drag the variable onto the **Subtract** node’s second input pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/7cdd565f-bff8-45f3-8627-d515aceb9578) > [!NOTE] > This offset should lower the target location the character is flying towards so that their head lines up with the grapple point Actor instead of the middle of their body.
5. Drag off the **Set Target Location** node’s exec output pin and add a **Set TargetGrapplePoint** node.
6. Set up the new **Set TargetGrapplePoint** node: Connect the **Cast To** node’s **As Grappling Hook Movement Mode** pin to the new **Set** node’s **Target** pin. Connect the **Find Closest Grapple Target** node’s **Target Grapple** output to the **Set** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/7b0e1854-373a-4c05-ac66-117b4276f180)
7. Save and compile the Blueprint.

The final OnMovementModeChanged\_Event logic should look like this:

_Blueprint graph snippet:_

```text
Begin Object Class=/Script/UnrealEd.EdGraphNode_Comment Name="EdGraphNode_Comment_4" ExportPath="/Script/UnrealEd.EdGraphNode_Comment'/Game/Parkour/Blueprints/BP_ParkourPawn.BP_ParkourPawn:EventGraph.EdGraphNode_Comment_4'"
   CommentColor=(R=0.000000,G=1.000000,B=0.886645,A=1.000000)
   bCommentBubbleVisible_InDetailsPanel=False
   NodePosX=-2192
   NodePosY=624
   NodeWidth=1952
   NodeHeight=608
   bCommentBubblePinned=False
   bCommentBubbleVisible=False
   NodeComment="Listening to mode switch"
```

<!-- truncated: 10 of 136 lines --> — see [source](mover-03-grappling-hook-movement-mode.md)

## Test the Grapple Hook Movement

Play your game, aim the camera at your grapple point, and press **G** to test the grappling movement. You may need to adjust the size of the floor or height of your walls to keep the character in the level.

Watch how the cable attaches to the grapple point. You may need to open BP\_GrapplePoint, select the mesh component, and translate the mesh up or down the X axis until the grapple cable always hits the mesh. For example, in the sample level shown in this tutorial, the grapple point’s mesh has a Location transform of (60, 0, 0).

As you test the grappling movement, also pay attention to how the character moves towards the grapple point. Check that the Z offset lines the cable up with the grapple point, and pay attention to the feel of the grappling speed and distance.

> [!NOTE]
> If you decide to change the maximum grappling range, remember to update the calculation in BP\_GrapplePoint that changes the emissive intensity of the grapple point to indicate when it’s in or out of range of the player.

### Adjust Grapple Hook Behavior

To adjust grapple speed and exit velocity, select your Pawn’s **ExtendedCharacterMoverComponent** and expand the **GrappleHook Movement Mode** properties.

![Image](https://dev.epicgames.com/community/api/documentation/image/b03f8534-e5a8-4e35-b297-8ccfd5b6e1a6)

[Video: V_JQdl1x](https://dev.epicgames.com/community/api/cms/videos/V_JQdl1x/embed.html)

## Next Up

Next, you’ll create a Wall Running Component and Movement Mode that performs line traces to the right and left of the character to search for walls, checks if the player is approaching a wall at an appropriate speed, and then moves the player along the wall.

- [Wall Running Movement Mode](mover-04-wall-running-movement-mode.md) — Build a Movement Mode in C++ that gives a character the ability to run along walls and jump from wall to wall.
