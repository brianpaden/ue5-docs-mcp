# Wall Running Movement Mode

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mover-04-wall-running-movement-mode

> Application Version: 5.8

Build a Movement Mode in C++ that gives a character the ability to run along walls and jump from wall to wall.

The player character you’ve been building in this tutorial now has a Sprint Movement Modifier and Grappling Hook Movement Mode. In this part of the series, you’ll implement another Movement Mode class that gives the player the ability to run along walls if the player is moving fast enough. Understanding both the Grappling Hook and Wall Run implementations gives you a good base for learning the Mover system so you can start creating your own custom Movement Modes.

Similar to the Grappling Hook, creating the Wall Run move also involves making an Actor Component that checks for wall running conditions and facilitates communication between the Pawn and Movement Mode. Unlike with the Grappling Hook, the player still has some control over character movement and can perform a jump action while in the Wall Run Movement Mode.

The wall running Actor Component will perform line traces to the sides of the character, detecting walls and passing information about the wall and wall jump status to the Wall Run Movement Mode. When the Movement Mode is active, it automatically moves the player along the wall until the wall run ends. You’ll also implement wall jumping and modify the Pawn’s existing jump logic to execute the wall jump.

## Create the Wall Running Component

Your Wall Run Actor Component will be responsible for:

- Finding valid walls and wall information using a line trace.
- Handling wall jump requests.
- Enforcing cooldowns to prevent re-entering a wall run and restarting jump input.

### Set Up a New Actor Component Class

To set up a new Wall Running component, follow these steps:

1. In Unreal Editor, go to **Tools > New C++ Class** and create a new **Actor Component** class.
2. Name the class `WallRunActorComponent` and click **Create Class**.
3. Declare the following exposed public functions. Give them a `UFUNCTION` macro with `BlueprintCallable` and `Category = “Wall Run”`. `bool FindWall(FVector& OutWallLocation, FVector& OutWallNormal) const;` `void SetWallJump();` `void SetCooldown();` `void ResetCooldown();` `void ResetWallJump();`
4. Declare a `public` `bool` variable named `bShouldWallJump` and set its default value to `false`. No `UPROPERTY` macro is needed here. ```cpp // Copyright Epic Games, Inc. All Rights Reserved. #pragma once #include "CoreMinimal.h" #include "Components/ActorComponent.h" #include "WallRunActorComponent.generated.h" UCLASS( ClassGroup=(Custom), meta=(BlueprintSpawnableComponent) ) ``` <!-- truncated: 10 of 50 lines --> — see [source](mover-04-wall-running-movement-mode.md)
5. Declare `protected` variables. Expose them to Blueprints with a `UPROPERTY` that contains `EditAnywhere` and `Category = "Wall Run"`. `float TraceDistance = 85.f;` `bool bIsOnCooldown = false;` `float ForwardAngleDegrees = 15.f;` `float WallRunCD = 0.8f;` `float WallJumpCD = 0.2f;` `float WallNormalTolerance = 0.35f;` ```cpp protected: // How long the line trace will be UPROPERTY(EditAnywhere, Category = "Wall Run") float TraceDistance = 85.f; // Indicates if the wall run cooldown is currently active UPROPERTY(EditAnywhere, Category = "Wall Run") bool bIsOnCooldown = false; // The angular offset (degrees) used to bias left/right wall traces more toward the player's forward direction ``` <!-- truncated: 10 of 24 lines --> — see [source](mover-04-wall-running-movement-mode.md) > [!NOTE] > `WallJumpCD` and `bShouldWallJump` also affect normal jumping behavior. No jump movements can activate while `WallJumpCD` is active.
6. Also in the `protected` section, declare a `FTimerHandle` for the wall running cooldown and the jump cooldown. ```cpp FTimerHandle ResetCDTimerHandle; FTimerHandle ResetWallJumpTimerHandle; ``` > [!NOTE] > A `TimerHandle` is used by Unreal Engine’s TimerManager to store and control a timer instance. It’s like a remote control for your timer.

The finished `WallRunActorComponent.h` file should look like this:

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "WallRunActorComponent.generated.h"


UCLASS( ClassGroup=(Custom), meta=(BlueprintSpawnableComponent) )
```

<!-- truncated: 10 of 80 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Set up WallRunActorComponent.cpp

In `WallRunActorComponent.cpp`, add the following includes:

```cpp
#include "WallRunActorComponent.h"
// --- New Code Start ---
#include "GameFramework/Actor.h"
#include "Engine/World.h"
// --- New Code End ---
```

### Disable Ticking in the Constructor

This Movement Mode uses cooldowns, jump actions, and wall detection to control movement behavior, so per-frame updates and checks aren’t needed. Disable ticking to avoid unnecessary overhead.

The component’s constructor should look like this:

```cpp
UWallRunActorComponent::UWallRunActorComponent()
{
    PrimaryComponentTick.bCanEverTick = false;
}
```

### Define SetCooldown()

`SetCooldown()` starts the wall run cooldown timer.

This component class has functions that work with timers and line traces. These operations use the `UWorld`, which is the top-level runtime context for everything in your level. Always check that the `UWorld` is valid before calling functions or storing pointers that rely on it.

The `SetCooldown()` function does the following:

1. Sets `bIsOnCooldown` to true, indicating a wall run cooldown is active.
2. Gets the `UWorld` and checks that it’s valid.
3. Calls `SetTimer()` on the `UWorld`’s `FTimerManager` so `ResetCooldown()` runs on this component after the wall running cooldown expires. Pass `SetTimer()` the following arguments: `ResetCDTimerHandle`: The FTimerHandle identifier for the timer. `this`: The owning object. `&UWallRunActorComponent::ResetCooldown`: Pointer to a function to call after the timer has expired. `WallRunCD`: The number of seconds the timer should run. `false`: Whether the timer loops or not.

```cpp
void UWallRunActorComponent::SetCooldown()
{
	// Activates wall run cooldown state, blocking wall run attempts
	bIsOnCooldown = true;

	if (UWorld* World = GetWorld())
	{
		// Schedules ResetCooldown() to run after WallRunCD seconds (one-shot timer) 
		World->GetTimerManager().SetTimer(
			ResetCDTimerHandle, this, &UWallRunActorComponent::ResetCooldown, WallRunCD, false);
```

<!-- truncated: 10 of 12 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define ResetCooldown()

`ResetCooldown()` sets `bIsOnCooldown` to false.

```cpp
void UWallRunActorComponent::ResetCooldown()
{
    bIsOnCooldown = false;
}
```

### Define SetWallJump()

`SetWallJump()` performs the same operations as `SetCooldown()` but for the wall jump cooldown.

```cpp
void UWallRunActorComponent::SetWallJump()
{
	// Marks that a wall jump has been requested (consumed by Movement Mode)
	bShouldWallJump = true;

	if (UWorld* World = GetWorld())
	{
		// Schedules ResetWallJump() to clear the jump request after WallJumpCD seconds (one-shot timer)
		World->GetTimerManager().SetTimer(
			ResetWallJumpTimerHandle, this, &UWallRunActorComponent::ResetWallJump, WallJumpCD, false);
```

<!-- truncated: 10 of 12 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define ResetWallJump()

`ResetWallJump()` sets `bShouldWallJump` to false.

```cpp
void UWallRunActorComponent::ResetWallJump()
{
    bShouldWallJump = false;
}
```

### Define FindWall()

The `FindWall()` function performs a line trace from either side of the character and then returns `true` if it finds a valid wall and `false` if it doesn’t. The angles of these line traces also mean that the player must be running roughly alongside a wall to detect it — approaching a wall head on won’t register a hit.

The function also sets two parameters to pass by reference:

- `OutWallLocation`: The location of the wall hit by the line trace.
- `OutWallNormal`: The surface normal of the wall hit by the line trace.

The Wall Run Movement Mode uses `OutWallLocation` and `OutWallNormal` to calculate the player's starting position on the wall and the direction they move along its surface.

To implement `FindWall()`, you’ll use rotators to orient line trace directions by applying a yaw offset to a base direction. Vectors are useful when working with directions, while rotators are best when you want to modify orientation.

To define variables and gather data needed for the line trace in `FindWall()`, follow these steps:

1. In the function, store the component’s owning player and return `false` if the player isn’t valid. ```cpp bool UWallRunActorComponent::FindWall(FVector& OutWallLocation, FVector& OutWallNormal) const { AActor* Owner = GetOwner(); if (!Owner) return false; } ```
2. Return `false` if wall running is currently on cooldown. ```cpp bool UWallRunActorComponent::FindWall(FVector& OutWallLocation, FVector& OutWallNormal) const { AActor* Owner = GetOwner(); if (!Owner) return false; if (bIsOnCooldown) return false; } ```
3. Declare and get two new `FVectors`: `Start`: the player’s current location. `Right`: The player’s right vector. ```cpp bool UWallRunActorComponent::FindWall(FVector& OutWallLocation, FVector& OutWallNormal) const { AActor* Owner = GetOwner(); if (!Owner) return false; if (bIsOnCooldown) return false; // --- New Code Start --- FVector Start = Owner->GetActorLocation(); FVector Right = Owner->GetActorRightVector(); // --- New Code End --- ``` <!-- truncated: 10 of 11 lines --> — see [source](mover-04-wall-running-movement-mode.md)
4. Convert the player’s `Right` vector into a `FRotator`: Declare a `FRotator` named `RightRot`. An `FRotator` stores the pitch (up/down tilt), yaw (turn left/right), and roll (sideways tilt) around each axis. Use `FRotationMatrix::MakeFromX(Right)` to convert the player’s `Right` vector into a full 3D coordinate frame. This rotation matrix uses `Right` as the forward X axis and calculates Y and Z to maintain orthogonality. Call `.Rotator();` on the `FRotationMatrix` to convert it to a `FRotator` to store in `RightRot`. > [!NOTE] > The vector is first converted into a rotation matrix to fully define the orientation in 3D space before converting it to a rotator. Converting directly from vector to rotator only defines the forward direction (yaw and pitch). ```cpp FRotator RightRot = FRotationMatrix::MakeFromX(Right).Rotator(); ```
5. Rotate the `RightRot`’s `Yaw` forward by `ForwardAngleDegrees` to bias the angle forward so a line trace will detect walls the player is moving towards, not directly beside.
6. Get the normalized vector of `RightRot` to use in the line trace. ```cpp bool UWallRunActorComponent::FindWall(FVector& OutWallLocation, FVector& OutWallNormal) const { AActor* Owner = GetOwner(); if (!Owner) return false; if (bIsOnCooldown) return false; FVector Start = Owner->GetActorLocation(); FVector Right = Owner->GetActorRightVector(); // Rotate the side traces slightly forward ``` <!-- truncated: 10 of 16 lines --> — see [source](mover-04-wall-running-movement-mode.md)
7. Repeat the process for the left side, using the negated `Right` vector to build the rotation matrix. Because the left direction faces the opposite way, add `ForwardAngleDegrees` to the `Yaw` instead of subtracting it, so both traces angle toward the player's forward direction. ```cpp // Rotate the side traces slightly forward FRotator RightRot = FRotationMatrix::MakeFromX(Right).Rotator(); RightRot.Yaw -= ForwardAngleDegrees; FVector RightDir = RightRot.Vector(); // --- New Code Start --- FRotator LeftRot = FRotationMatrix::MakeFromX(-Right).Rotator(); LeftRot.Yaw += ForwardAngleDegrees; FVector LeftDir = LeftRot.Vector(); // --- New Code End --- ```
8. Declare an array with `LeftDir` and `RightDir` as elements.
9. To set up variables and collision query parameters to perform line traces and store hits, declare the following local variables: `FHitResult Hit` `FCollisionQueryParams Params;` Add `AddIgnoredActor(Owner);` to `Params` so line traces ignore the Pawn. ```cpp FRotator LeftRot = FRotationMatrix::MakeFromX(-Right).Rotator(); LeftRot.Yaw += ForwardAngleDegrees; FVector LeftDir = LeftRot.Vector(); // --- New Code Start --- // Set up traces TArray<FVector> Directions = { LeftDir, RightDir }; FHitResult Hit; FCollisionQueryParams Params; ``` <!-- truncated: 10 of 12 lines --> — see [source](mover-04-wall-running-movement-mode.md) > [!NOTE] > Setting up the `Params` variable creates and configures collision query settings for the line traces so the trace doesn’t register hits on the player.

To perform the line trace and save a hit, follow these steps:

1. Add a `for` loop that repeats the line trace for each `FVector` (right and left) in the `Directions` array. ```cpp FHitResult Hit; FCollisionQueryParams Params; Params.AddIgnoredActor(Owner); // --- New Code Start --- for (const FVector& Dir : Directions) { } // --- New Code End --- ```
2. In the loop, calculate where the trace should end by starting at the player and moving `TraceDistance` units (cm) in the `Dir` vector’s direction. ```cpp for (const FVector& Dir : Directions) { // --- New Code Start --- FVector End = Start + Dir * TraceDistance; // --- New Code End --- } ```
3. Perform a line trace with `GetWorld()->LineTraceSingleByChannel()`, storing the boolean result in a new variable named `bHit`. Pass the line trace `Hit`, `Start`, `End`, the `ECC_Visibility` collision channel (used for line-of-sight camera checks), and `Params`. This simulates a line trace from `Start` to `End`, colliding with any visible objects that aren’t the player, and stores the hit result data in `Hit`. The line trace returns `true` if it hit something and `false` if it didn’t. ```cpp for (const FVector& Dir : Directions) { FVector End = Start + Dir * TraceDistance; // --- New Code Start --- bool bHit = GetWorld()->LineTraceSingleByChannel(Hit, Start, End, ECC_Visibility, Params); // --- New Code End --- } ```

To process the hit result, follow these steps:

1. After the line trace and still within the `for` loop, add an `if` statement to check `bHit`. ```cpp for (const FVector& Dir : Directions) { FVector End = Start + Dir * TraceDistance; bool bHit = GetWorld()->LineTraceSingleByChannel(Hit, Start, End, ECC_Visibility, Params); // --- New Code Start --- if (bHit) { ``` <!-- truncated: 9 of 13 lines --> — see [source](mover-04-wall-running-movement-mode.md)
2. If there’s a hit, get and save the Actor that was hit, and check that the Actor is valid.
3. Ignore the Actor if it has a `NoWallRun` tag. ```cpp if (bHit) { AActor* HitActor = Hit.GetActor(); if (!HitActor) continue; // If Actor is tagged NoWallRun, skip it and continue to next loop iteration if (HitActor->ActorHasTag(FName("NoWallRun"))) { continue; } ``` <!-- truncated: 10 of 11 lines --> — see [source](mover-04-wall-running-movement-mode.md) > [!NOTE] > In the level editor, you’ll add this tag to Actors in your level to block wall running on those Actors.
4. Get and save the hit’s impact normal, and then calculate the cross product of the impact normal and a `FVector::UpVector`. ```cpp if (bHit) { AActor* HitActor = Hit.GetActor(); if (!HitActor) continue; // If Actor is tagged NoWallRun, skip it and continue to next loop iteration if (HitActor->ActorHasTag(FName("NoWallRun"))) { continue; } ``` <!-- truncated: 10 of 18 lines --> — see [source](mover-04-wall-running-movement-mode.md) > [!TIP] > Similar to the dot product calculations you used in [Grappling Hook Movement Mode](mover-03-grappling-hook-movement-mode.md), you can use the **cross product** to measure how different the hit surface **normal** is from an **up** (vertical) vector. The magnitude of the cross product equals the area of the parallelogram formed by these two vectors. The area of that parallelogram is smaller if the vectors are similar and larger if they are perpendicular. > > So, if the hit surface normal is parallel to the up vector (a floor or ceiling), the cross product is zero; if it’s perpendicular to the up vector (a vertical wall), the cross product has its highest possible magnitude. > > ![Image](https://dev.epicgames.com/community/api/documentation/image/e748dd6c-7f89-457f-8151-6633e7fbaebe) > > _The length of the cross product vector is large when the hit surface normal (n) is very different from an up vector (and therefore the hit surface is vertical)._
5. Add an `if` statement to compare the cross product with `WallNormalTolerance`. > [!TIP] > `Cross.Size()` returns the magnitude of the Cross vector.
6. If the hit surface passes the wall check: Get the impact point of the line trace hit and save it to `OutWallLocation`. Get the safe normal of the impact normal and save it to `OutWallNormal`. Return `true`. ```cpp if (bHit) { AActor* HitActor = Hit.GetActor(); if (!HitActor) continue; // If Actor is tagged NoWallRun, skip it if (HitActor->ActorHasTag(FName("NoWallRun"))) { continue; } ``` <!-- truncated: 10 of 26 lines --> — see [source](mover-04-wall-running-movement-mode.md)
7. After the `if (bHit)` statement, at the end of the function, return `false`.

The finished `WallRunActorComponent.cpp` file should look like this:

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.

#include "WallRunActorComponent.h"
#include "GameFramework/Actor.h"
#include "Engine/World.h"

// Sets default values for this component's properties
UWallRunActorComponent::UWallRunActorComponent()
{
	PrimaryComponentTick.bCanEverTick = false;
```

<!-- truncated: 10 of 131 lines --> — see [source](mover-04-wall-running-movement-mode.md)

## Create the Wall Running Movement Mode

The Wall Run Movement Mode builds on what you learned implementing the Grappling Hook Movement Mode. With wall running, you’ll use more variables that interact with the movement.

The Movement Mode will:

- Get the location and normal vector from a target wall (passed from the Wall Run Actor Component).
- Tilt the camera to give visual feedback to the player.
- Check the wall’s location and vector every frame in case the wall curves or changes to a different angle.
- Constrict the player camera so they can’t look too far from the direction the Pawn is running along the wall, as it would feel unnatural to look back while wall running forward.

### Create and Set Up the Movement Mode Class

First, create a new Movement Mode class for wall running.

To set up the Wall Run Movement Mode class, follow these steps:

1. In Unreal Editor, create a new C++ class of type **BaseMovementMode**. Name it `WallRunMovementMode`.
2. In the header file, add the following includes and forward declarations: ```cpp // Copyright Epic Games, Inc. All Rights Reserved. #pragma once #include "CoreMinimal.h" #include "MovementMode.h" // --- New Code Start --- #include "Camera/CameraComponent.h" #include "WallRunActorComponent.h" // --- New Code End --- ``` <!-- truncated: 10 of 18 lines --> — see [source](mover-04-wall-running-movement-mode.md)
3. In the `UCLASS` macro, add `Blueprintable` and `BlueprintType` specifiers.
4. In the `public` section, declare the class constructor. ```cpp UCLASS(Blueprintable, BlueprintType) class PARKOURGAME_API UWallRunMovementMode : public UBaseMovementMode { GENERATED_BODY() public: UWallRunMovementMode(const FObjectInitializer& ObjectInitializer); }; ```
5. Declare overrides for the core functions and `CommonLegacySettings` (same as the Grappling Hook Movement Mode). ```cpp UCLASS(Blueprintable, BlueprintType) class PARKOURGAME_API UWallRunMovementMode : public UBaseMovementMode { GENERATED_BODY() public: UWallRunMovementMode(const FObjectInitializer& ObjectInitializer); virtual void GenerateMove_Implementation(const FMoverSimContext& SimContext, const FMoverTickStartData& StartState,const FMoverTimeStep& TimeStep, FProposedMove& OutProposedMove) const override; ``` <!-- truncated: 9 of 22 lines --> — see [source](mover-04-wall-running-movement-mode.md)
6. In the cpp file, include the following headers: ```cpp // Copyright Epic Games, Inc. All Rights Reserved. #include "WallRunMovementMode.h" #include "GameFramework/Pawn.h" #include "Camera/CameraComponent.h" #include "MoveLibrary/MovementUtils.h" #include "MoveLibrary/FloorQueryUtils.h" #include "MoverComponent.h" #include "DefaultMovementSet/Settings/CommonLegacyMovementSettings.h" #include "DefaultMovementSet/InstantMovementEffects/BasicInstantMovementEffects.h" ``` <!-- truncated: 10 of 12 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Implement Core Functions

To set up the class constructor and `GenerateMove` functions, follow these steps:

1. Add a class constructor that registers shared settings and adds the `Mover_IsOnGround` gameplay tag. ```cpp UWallRunMovementMode::UWallRunMovementMode(const FObjectInitializer& ObjectInitializer) : Super(ObjectInitializer) { SharedSettingsClasses.Add(UCommonLegacyMovementSettings::StaticClass()); GameplayTags.AddTag(Mover_IsOnGround); } ```
2. Add the implementation for `GenerateMove`. This is the same setup used in the Grappling Hook Movement Mode. ```cpp //Movement handled by simulation tick void UWallRunMovementMode::GenerateMove_Implementation(const FMoverSimContext& SimContext, const FMoverTickStartData& StartState, const FMoverTimeStep& TimeStep, FProposedMove& OutProposedMove) const { const UMoverComponent* MoverComp = GetMoverComponent(); const FCharacterDefaultInputs* CharacterInputs = StartState.InputCmd.InputCollection.FindDataByType<FCharacterDefaultInputs>(); const FMoverDefaultSyncState* StartingSyncState = StartState.SyncState.SyncStateCollection.FindDataByType<FMoverDefaultSyncState>(); check(StartingSyncState); const float DeltaSeconds = TimeStep.StepMs * 0.001f; ``` <!-- truncated: 10 of 11 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define InitializeWallRun()

`InitializeWallRun()` runs once at the start of a wall run movement once a valid wall is detected. It does the following to set up the initial state needed for wall running:

- Positions the character at a consistent offset from the wall.
- Computes the tangent direction to move along the wall.
- Aligns that direction with the player’s forward movement.
- Applies an initial camera roll based on which side the wall is on.

To implement `InitializeWallRun()`, follow these steps:

1. In the header file, in the protected section, declare the function.The function takes the following arguments: `float DeltaSeconds`: time step for the current frame `UMoverComponent* MoverComp`: the player’s Mover Component ```cpp // Initializes wall run state when a valid wall is first detected // Computes starting position, movement direction along the wall, and applies initial camera tilt void InitializeWallRun(float DeltaSeconds, UMoverComponent* MoverComp); ```
2. Declare the following `public` variables and references: ```cpp // World-space location where the wall was detected (set by wall detection logic) UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) FVector HitLocation = FVector::ZeroVector; // Surface normal of the detected wall (used to determine orientation and movement direction) UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) FVector WallNormal = FVector(0, 0, 0); // Desired offset distance from the wall to keep the character from clipping into it UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) ``` <!-- truncated: 10 of 30 lines --> — see [source](mover-04-wall-running-movement-mode.md) > [!NOTE] > Your Pawn Blueprint will use `FindWall()` in the `WallRunActorComponent` to provide `HitLocation` and `WallNormal` to the Movement Mode class.
3. In the .cpp file, implement the function. First, calculate the `StartLocation` where the player should begin on the wall by offsetting `HitLocation`. ```cpp void UWallRunMovementMode::InitializeWallRun(float DeltaSeconds, UMoverComponent* MoverComp) { // Offset start position slightly away from the wall StartLocation = HitLocation + WallNormal * DistanceFromWall; } ```
4. Calculate the cross product of the detected wall’s surface normal and an up vector and get the safe normal of the resulting vector. Save the result as the `WallTangentVector`, or the direction that runs along the wall’s surface. The wall tangent becomes the axis the player moves along during the wall run. ```cpp void UWallRunMovementMode::InitializeWallRun(float DeltaSeconds, UMoverComponent* MoverComp) { // Offset start position slightly away from the wall StartLocation = HitLocation + WallNormal * DistanceFromWall; // --- New Code Start --- // Compute a horizontal direction along the wall (perpendicular to wall normal) WallTangentVector = FVector::CrossProduct(FVector::UpVector, WallNormal).GetSafeNormal(); // --- New Code End --- } ``` > [!NOTE] > The resulting vector of a cross product is always perpendicular to the input vectors.
5. Get and save the player’s current forward vector to compare with the wall tangent vector. ```cpp void UWallRunMovementMode::InitializeWallRun(float DeltaSeconds, UMoverComponent* MoverComp) { // Offset start position slightly away from the wall StartLocation = HitLocation + WallNormal * DistanceFromWall; // Compute a horizontal direction along the wall (perpendicular to wall normal) WallTangentVector = FVector::CrossProduct(FVector::UpVector, WallNormal).GetSafeNormal(); // --- New Code Start --- // Ensure wall run direction aligns with player forward direction ``` <!-- truncated: 10 of 14 lines --> — see [source](mover-04-wall-running-movement-mode.md)
6. The wall tangent can point in either direction along the wall. Add an `if` statement that checks if the dot product between the tangent and the player’s forward vector is less than 0. If it is, negate the wall tangent to align it with forward movement. ```cpp FVector ForwardVector = MoverComp->GetOwner()->GetActorForwardVector(); // --- New Code Start --- if (FVector::DotProduct(WallTangentVector, ForwardVector) < 0.f) WallTangentVector *= -1.f; // --- New Code End --- ```
7. Add an `if` statement to check that the player’s camera is valid. If it is, you can set up the camera to roll slightly while wall running.
8. In the `if` statement, detect which side of the player the wall is on by measuring alignment between the wall normal and player’s right vector: Get and save the player’s right vector with `GetActorRightVector()`. Calculate the dot product of `WallNormal` and `PlayerRight` and save it in a new `float` named `WallSideSign`. ```cpp // Ensure wall run direction aligns with player forward direction FVector ForwardVector = MoverComp->GetOwner()->GetActorForwardVector(); if (FVector::DotProduct(WallTangentVector, ForwardVector) < 0.f) WallTangentVector *= -1.f; // --- New Code Start --- if (Camera) { // Determine which side of the player the wall is on (left/right) FVector PlayerRight = MoverComp->GetOwner()->GetActorRightVector(); ``` <!-- truncated: 10 of 14 lines --> — see [source](mover-04-wall-running-movement-mode.md) > [!NOTE] > If the dot product is greater than 0, the wall is on the right side of the player. If the dot product is less than 0, the wall is on their left side.
9. In the header file, you set a default `CameraTargetRoll` of `11` degrees, which is appropriate if the wall is on the right side of the player. If the wall is to the left, negate the default value to roll the other way. Declare a new float named `FinalRoll` and set it to the inverse of `CameraTargetRoll` if `WallSideSign` is less than 0. > [!TIP] > Store the result in a new variable instead of modifying `CameraTargetRoll` (a fixed tuning parameter). Inverting `CameraTargetRoll` directly alters the base configuration for future calculations. ```cpp if (Camera) { FVector PlayerRight = MoverComp->GetOwner()->GetActorRightVector(); float WallSideSign = FVector::DotProduct(WallNormal, PlayerRight); // --- New Code Start --- float FinalRoll = (WallSideSign > 0.f ? CameraTargetRoll : -CameraTargetRoll); // --- New Code End --- } ```
10. Get the current relative rotation of the player camera, set the roll to `FinalRoll`, and then apply the new rotation settings back to the camera component. ```cpp if (Camera) { FVector PlayerRight = MoverComp->GetOwner()->GetActorRightVector(); float WallSideSign = FVector::DotProduct(WallNormal, PlayerRight); float FinalRoll = (WallSideSign > 0.f ? CameraTargetRoll : -CameraTargetRoll); // --- New Code Start --- TargetRot = Camera->GetRelativeRotation(); TargetRot.Roll = FinalRoll; Camera->SetRelativeRotation(TargetRot); ``` <!-- truncated: 10 of 12 lines --> — see [source](mover-04-wall-running-movement-mode.md)
11. After the `if` statement, set `bIsLocationInitialized` to `true` to avoid calling this function again in future frames.

Your finished `InitializeWallRun()` function should look like this:

```cpp
void UWallRunMovementMode::InitializeWallRun(float DeltaSeconds, UMoverComponent* MoverComp)
{
	// Offset start position slightly away from the wall 
	StartLocation = HitLocation + WallNormal * DistanceFromWall;

	// Compute a horizontal direction along the wall (perpendicular to wall normal)
	WallTangentVector = FVector::CrossProduct(FVector::UpVector, WallNormal).GetSafeNormal();

	// Ensure wall run direction aligns with player forward direction
	FVector ForwardVector = MoverComp->GetOwner()->GetActorForwardVector();
```

<!-- truncated: 10 of 31 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define ApplyMovementAlongWall()

`ApplyMovementAlongWall()` uses the setup from `InitializeWallRun()` to move the player continuously along the wall each frame of the wall run movement.

This function:

- Advances the character along the wall tangent (the direction computed during initialization).
- Orients the player to face down the wall tangent.
- Maintains a consistent offset from the wall surface and keeps movement aligned to the wall plane.

To implement `ApplyMovementAlongWall()`, follow these steps:

1. In the header file, in the protected section, declare the function with the following arguments: `float DeltaSeconds`: The time step for the current frame. `UMoverComponent* MoverComp`: The player's Mover Component. `USceneComponent* UpdatedComponent`: The scene component to move. `FMoverDefaultSyncState& OutputSyncState`: The Mover sync state to update. ```cpp // Moves the character along the wall surface each tick void ApplyMovementAlongWall(float DeltaSeconds, UMoverComponent* MoverComp, USceneComponent* UpdatedComponent, FMoverDefaultSyncState& OutputSyncState); ```
2. Declare the following `public` variables: ```cpp // Tracks how long the current wall run interpolation has been active, in seconds float ElapsedTime = 0.f; // Duration in seconds for the lerp alpha to travel from 0 to 1 UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) float TotalTime = 1.3f; // Speed at which the character moves along the wall surface, in units (cm) per second UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) float WallRunSpeed = 1500.f; ``` <!-- truncated: 10 of 13 lines --> — see [source](mover-04-wall-running-movement-mode.md)
3. In the `.cpp` file, define `ApplyMovementAlongWall()` and increment `ElapsedTime` by `DeltaSeconds`: ```cpp void UWallRunMovementMode::ApplyMovementAlongWall(float DeltaSeconds, UMoverComponent* MoverComp, USceneComponent* UpdatedComponent, FMoverDefaultSyncState& OutputSyncState) { // Advance elapsed time for this frame ElapsedTime += DeltaSeconds; } ```
4. To move the player each frame, you’ll lerp them from their current location forward by `WallRunSpeed` cm/s. Declare a new `FVector` to calculate and store the lerp endpoint. Add `WallTangentVector` scaled by `WallRunSpeed` to `StartLocation`. ```cpp void UWallRunMovementMode::ApplyMovementAlongWall(float DeltaSeconds, UMoverComponent* MoverComp, USceneComponent* UpdatedComponent, FMoverDefaultSyncState& OutputSyncState) { // Advance elapsed time for this frame ElapsedTime += DeltaSeconds; // --- New Code Start --- // Calculate the lerp target FVector LerpEndLocation = StartLocation + WallTangentVector * WallRunSpeed; // --- New Code End --- } ```
5. For the lerp’s alpha weight, calculate the ratio of `ElapsedTime` to `TotalTime`. ```cpp // Calculate the lerp target FVector LerpEndLocation = StartLocation + WallTangentVector * WallRunSpeed; // --- New Code Start --- // Interpolation weight: 0 at the start of the lerp, 1 at TotalTime seconds float Alpha = ElapsedTime / TotalTime; // --- New Code End --- ```
6. Lerp `LocationToPlaceActor` between `StartLocation` and `LerpEndLocation` using `Alpha`. Set the world location of `UpdatedComponent` to `LocationToPlaceActor`. ```cpp // Interpolation weight: 0 at the start of the lerp, 1 at TotalTime seconds float Alpha = ElapsedTime / TotalTime; // --- New Code Start --- // Lerp the character's placement location between start and target LocationToPlaceActor = FMath::Lerp(StartLocation, LerpEndLocation, Alpha); // --- New Code End --- ``` > [!NOTE] > When you implement `SimulationTick` later in this part of the tutorial, you’ll make `StartLocation` and `ElapsedTime` update every frame. This means that each frame, the player restarts a new lerp from their current position towards a fresh target ahead; they are always near the beginning of a new lerp and they should never reach `LerpEndLocation`.
7. Apply the new location to `UpdatedComponent`. ```cpp // Lerp the character's placement location between start and target LocationToPlaceActor = FMath::Lerp(StartLocation, LerpEndLocation, Alpha); // --- New Code Start --- UpdatedComponent->SetWorldLocation(LocationToPlaceActor); // --- New Code End --- ``` > [!NOTE] > Just like in the Grappling Hook Movement Mode, you’ll define `UpdatedComponent` in `SimulationTick`’s setup code, retrieving it from Mover. It’s the scene component that Mover moves in the world (usually the Pawn’s root collision component).
8. Apply the correct movement direction and orientation to the Pawn while on the wall: Set `UpdatedComponent`’s velocity to `WallTangentVector * WallRunSpeed` to orient the character in the correct direction. ```cpp // Apply location, velocity, and rotation to UpdatedComponent UpdatedComponent->SetWorldLocation(LocationToPlaceActor); // --- New Code Start --- UpdatedComponent->ComponentVelocity = WallTangentVector * WallRunSpeed; // --- New Code End --- ``` To rotate the player and ensure they continue to face down the wall, you’ll need to pass a rotator yaw value to `UpdatedComponent`. Use `ToOrientationRotator()` to convert `WallTangentVector` to a `FRotator` and store the result in a new variable named `WallRunRotation`. Then, zero out the pitch and roll to keep the character upright. ```cpp // Apply location, velocity, and rotation to UpdatedComponent UpdatedComponent->SetWorldLocation(LocationToPlaceActor); UpdatedComponent->ComponentVelocity = WallTangentVector * WallRunSpeed; // --- New Code Start --- FRotator WallRunRotation = WallTangentVector.ToOrientationRotator(); // Keep the character upright; zero out pitch and roll WallRunRotation.Pitch = WallRunRotation.Roll = 0.f; // --- New Code End --- ``` Apply the new rotation to `UpdatedComponent`. ```cpp // Keep the character upright; zero out pitch and roll WallRunRotation.Pitch = WallRunRotation.Roll = 0.f; // --- New Code Start --- UpdatedComponent->SetWorldRotation(WallRunRotation); // --- New Code End --- ```
9. Update the `OutputSyncState` to keep Mover in sync with the player’s state: Call `OutputSyncState.SetTransforms_WorldSpace()`, passing the same location, rotation, and world velocity you just applied to `UpdatedComponent`. ```cpp UpdatedComponent->SetWorldRotation(WallRunRotation); // --- New Code Start --- // Sync OutputSyncState with the same transforms to keep Mover in sync OutputSyncState.SetTransforms_WorldSpace( LocationToPlaceActor, WallRunRotation, WallTangentVector * WallRunSpeed, FVector::ZeroVector, nullptr); ``` <!-- truncated: 10 of 11 lines --> — see [source](mover-04-wall-running-movement-mode.md) > [!TIP] > Remember that `UpdatedComponent` and `OutputSyncState` must always receive identical transforms. Mover uses both to track the character's position, and mismatched values can cause desync.
10. As long as there is a wall, the player should never reach the end of the lerp, but it’s best practice to add a safety check just in case this happens. At the end of the function, add an `if` statement to check if `Alpha` is approaching 1. In the `if` statement, reset `ElapsedTime` and set `StartLocation` to the character's current world location so the next call of this function can calculate a new lerp end target further in front of the player. ```cpp // Sync OutputSyncState with the same transforms to keep Mover in sync OutputSyncState.SetTransforms_WorldSpace( LocationToPlaceActor, WallRunRotation, WallTangentVector * WallRunSpeed, FVector::ZeroVector, nullptr); // --- New Code Start --- // Safety fallback: reset interpolation state if Alpha approaches 1 ``` <!-- truncated: 10 of 16 lines --> — see [source](mover-04-wall-running-movement-mode.md)

Your finished `ApplyMovementAlongWall()` function should look like this:

```cpp
void UWallRunMovementMode::ApplyMovementAlongWall(
	float DeltaSeconds, UMoverComponent* MoverComp,
	USceneComponent* UpdatedComponent, FMoverDefaultSyncState& OutputSyncState)
{
	// Advance elapsed time for this frame
	ElapsedTime += DeltaSeconds;

	// Calculate the lerp target: one WallRunSpeed unit along the wall from StartLocation
	FVector LerpEndLocation = StartLocation + WallTangentVector * WallRunSpeed;
```

<!-- truncated: 9 of 40 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define ProcessWallJump()

`ProcessWallJump()` checks whether a wall jump has been requested and, if so, applies the appropriate launch velocity and transitions the character to Falling.

This function:

- Checks if a wall jump has been requested.
- Applies a launch velocity that carries the character off the wall and upward.
- Transitions to Falling Movement Mode.

To implement `ProcessWallJump()`, follow these steps:

1. In the header file, declare `ProcessWallJump()` with a `bool` return type. The function takes the following arguments: ```cpp // Checks if a wall jump has been requested and, if so, applies the launch velocity and transitions to Falling bool ProcessWallJump(UMoverComponent* MoverComp, USceneComponent* UpdatedComponent, FMoverDefaultSyncState& OutputSyncState, const FVector& FoundWallNormal, const FVector& FoundWallLocation); ```
2. Declare the following `public` member variables: ```cpp // Velocity applied along the wall tangent when the character performs a wall jump UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) float WallJumpForwardVelocity = 1500.f; // Velocity applied away from the wall surface when the character performs a wall jump UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) float WallJumpHorizontalVelocity = 500.f; // Velocity applied upward when the character performs a wall jump UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) ``` <!-- truncated: 10 of 15 lines --> — see [source](mover-04-wall-running-movement-mode.md)
3. In the `.cpp` file, define `ProcessWallJump()`. Start with an `if` statement that checks that `WallRunComponent` has a value and `bShouldWallJump` is `true`. For this function, all code except for a return statement goes inside this `if` statement. ```cpp bool UWallRunMovementMode::ProcessWallJump(UMoverComponent* MoverComp, USceneComponent* UpdatedComponent, FMoverDefaultSyncState& OutputSyncState, const FVector& FoundWallNormal, const FVector& FoundWallLocation) { // Check if a wall jump has been requested if (WallRunComponent && WallRunComponent->bShouldWallJump) { } } ```
4. Inside the `if` statement, create a new `WallRunRotation` rotator from `WallTangentVector` and zero out its pitch and roll. ```cpp if (WallRunComponent && WallRunComponent->bShouldWallJump) { // --- New Code Start --- // Build rotation from wall tangent direction, keeping the character upright FRotator WallRunRotation = WallTangentVector.ToOrientationRotator(); WallRunRotation.Pitch = 0.f; WallRunRotation.Roll = 0.f; // --- New Code End --- } ```
5. Set the world location of `UpdatedComponent` to `LocationToPlaceActor`. > [!NOTE] > You already set the world location in `ApplyMovementAlongWall()`, but since you’ll update the `OutputSyncState` in this function, it’s best practice to ensure that `UpdatedComponent` and `OutputSyncState` stay in sync. ```cpp if (WallRunComponent && WallRunComponent->bShouldWallJump) { FRotator WallRunRotation = WallTangentVector.ToOrientationRotator(); WallRunRotation.Pitch = 0.f; WallRunRotation.Roll = 0.f; // --- New Code Start --- UpdatedComponent->SetWorldLocation(LocationToPlaceActor); // --- New Code End --- } ```
6. Set `ComponentVelocity` on `UpdatedComponent` to the combined wall jump velocity: forward along the wall tangent, horizontal away from the wall surface, and upward. ```cpp UpdatedComponent->ComponentVelocity = WallTangentVector * WallJumpForwardVelocity + FoundWallNormal * WallJumpHorizontalVelocity + (MoverComp->GetOwner()->GetActorUpVector() * WallJumpUpwardVelocity); ```
7. Set the world rotation of `UpdatedComponent` to `WallRunRotation`. ```cpp UpdatedComponent->SetWorldRotation(WallRunRotation); ```
8. Sync `OutputSyncState` with the same location, rotation, and velocity. ```cpp // Sync OutputSyncState with the same transforms to prevent Mover desync OutputSyncState.SetTransforms_WorldSpace(LocationToPlaceActor, WallRunRotation, WallTangentVector * WallJumpForwardVelocity + FoundWallNormal * WallJumpHorizontalVelocity + (MoverComp->GetOwner()->GetActorUpVector() * WallJumpUpwardVelocity), FVector::ZeroVector, nullptr); ```
9. Queue the `Falling` movement mode and return `true`. End the `if` statement. ```cpp // Check if a wall jump has been requested if (WallRunComponent && WallRunComponent->bShouldWallJump) { // Build rotation from wall tangent direction, keeping the character upright FRotator WallRunRotation = WallTangentVector.ToOrientationRotator(); WallRunRotation.Pitch = 0.f; WallRunRotation.Roll = 0.f; // Apply location, composite launch velocity, and rotation to UpdatedComponent UpdatedComponent->SetWorldLocation(LocationToPlaceActor); ``` <!-- truncated: 10 of 26 lines --> — see [source](mover-04-wall-running-movement-mode.md)
10. After the `if` statement, return `false` for the case where no wall jump was requested.

Your finished `ProcessWallJump()` function should look like this:

```cpp
bool UWallRunMovementMode::ProcessWallJump(UMoverComponent* MoverComp, USceneComponent* UpdatedComponent, FMoverDefaultSyncState& OutputSyncState, const FVector& FoundWallNormal, const FVector& FoundWallLocation)
{
	// Check if a wall jump has been requested
	if (WallRunComponent && WallRunComponent->bShouldWallJump)
	{
		// Build rotation from wall tangent direction, keeping the character upright
		FRotator WallRunRotation = WallTangentVector.ToOrientationRotator();
		WallRunRotation.Pitch = 0.f;
		WallRunRotation.Roll = 0.f;
```

<!-- truncated: 9 of 28 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define DetectSharpTurnBreak()

`DetectSharpTurnBreak()` runs each frame during a wall run to detect sudden direction changes along the wall's surface. If the difference in wall angle is too large, it queues the Falling Movement Mode to end the wall run.

To implement `DetectSharpTurnBreak()`, follow these steps:

1. In the header file, declare `DetectSharpTurnBreak()` in the protected section. The function takes the player’s Mover Component as an argument. ```cpp // Ends wall run if player encounters a sharp direction change along the wall bool DetectSharpTurnBreak(UMoverComponent* MoverComp); ```
2. In the `public` section, declare the following member variables: ```cpp // Maximum angle change between wall tangent directions across frames before the wall run is broken UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) float MaxAngleDifference = 50.f; // Wall tangent direction from the previous frame, used to detect sharp turns during a wall run FVector PreviousWallTangent = FVector::ZeroVector; ```
3. In the `.cpp` file, define `DetectSharpTurnBreak()`. Start with an `if` statement that skips the angle comparison on the first frame (when `PreviousWallTangent` is still zero). ```cpp bool UWallRunMovementMode::DetectSharpTurnBreak(UMoverComponent* MoverComp) { // Skip on the first frame. PreviousWallTangent is zero until at least one frame has run if (!PreviousWallTangent.IsNearlyZero()) { } } ``` > [!NOTE] > `PreviousWallTangent` starts as `FVector::ZeroVector` on the first frame. Without this guard, the dot product computes against a zero vector and returns an incorrect angle.
4. Inside the `if` statement, calculate the angle between `WallTangentVector` and `PreviousWallTangent`. Get the dot product (cosine) of the two vectors, pass the result to `FMath::Acos` to get the angle between them, and then use `FMath::RadiansToDegrees` to convert to degrees to compare with `MaxAngleDifference`. ```cpp bool UWallRunMovementMode::DetectSharpTurnBreak(UMoverComponent* MoverComp) { // Skip on the first frame. PreviousWallTangent is zero until at least one frame has run if (!PreviousWallTangent.IsNearlyZero()) { // --- New Code Start --- // Angle between last frame's wall tangent and the current one float AngleDegrees = FMath::RadiansToDegrees( FMath::Acos(FVector::DotProduct(WallTangentVector, PreviousWallTangent))); // --- New Code End --- ``` <!-- truncated: 10 of 12 lines --> — see [source](mover-04-wall-running-movement-mode.md)
5. If `AngleDegrees` exceeds `MaxAngleDifference`, call `QueueNextMode()` to transition to `Falling` and return `true`. ```cpp if (!PreviousWallTangent.IsNearlyZero()) { // Angle between last frame's wall tangent and the current one float AngleDegrees = FMath::RadiansToDegrees( FMath::Acos(FVector::DotProduct(WallTangentVector, PreviousWallTangent))); // --- New Code Start --- // Sharp turn detected — end the wall run if (AngleDegrees > MaxAngleDifference) { ``` <!-- truncated: 10 of 15 lines --> — see [source](mover-04-wall-running-movement-mode.md)
6. After the outer `if` statement, store `WallTangentVector` as `PreviousWallTangent` for the next frame, then return `false`. ```cpp // Skip on the first frame. PreviousWallTangent is zero until at least one frame has run if (!PreviousWallTangent.IsNearlyZero()) { // Angle between last frame's wall tangent and the current one float AngleDegrees = FMath::RadiansToDegrees( FMath::Acos(FVector::DotProduct(WallTangentVector, PreviousWallTangent))); // Sharp turn detected — end the wall run if (AngleDegrees > MaxAngleDifference) { ``` <!-- truncated: 10 of 20 lines --> — see [source](mover-04-wall-running-movement-mode.md)

Your finished `DetectSharpTurnBreak()` function should look like this:

```cpp
bool UWallRunMovementMode::DetectSharpTurnBreak(UMoverComponent* MoverComp)
{
	// Skip on the first frame. PreviousWallTangent is zero until at least one frame has run
	if (!PreviousWallTangent.IsNearlyZero())
	{
		// Angle between last frame's wall tangent and the current one
		float AngleDegrees = FMath::RadiansToDegrees(
			FMath::Acos(FVector::DotProduct(WallTangentVector, PreviousWallTangent))
		);
		
```

<!-- truncated: 10 of 21 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define UpdateCameraClamp()

`UpdateCameraClamp()` runs each frame during a wall run to keep the player's camera yaw within a defined offset of the wall run direction. Without this constraint, the player could freely rotate their camera away from the wall while wall running.

To implement `UpdateCameraClamp()`, follow these steps:

1. In the header file, declare `UpdateCameraClamp()` in the protected section. The function takes `DeltaSeconds` and the Mover Component as arguments. ```cpp // Restricts maximum camera yaw movements during a wall run void UpdateCameraClamp(float DeltaSeconds, UMoverComponent* MoverComp); ```
2. In the `public` section, declare the following member variables: ```cpp // Interpolation speed used to smoothly move the camera toward the clamped yaw target during a wall run UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) float WallRunCameraInterpolationSpeed = 4.f; // Maximum yaw offset allowed between the camera direction and the wall run direction UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = Mover) float MaxYawOffset = 15.f; ```
3. In the `.cpp` file, start `UpdateCameraClamp()`’s implementation with an if statement that retrieves the `APlayerController` from the owning Pawn. The rest of the function runs only if the cast succeeds. ```cpp void UWallRunMovementMode::UpdateCameraClamp(float DeltaSeconds, UMoverComponent* MoverComp) { // Only proceed if the owning Pawn has a player controller if (APlayerController* PlayerController = Cast<APlayerController>(Cast<APawn>(MoverComp->GetOwner())->GetController())) { } } ```
4. Inside the `if` statement, get the current control rotation from the player controller. ```cpp void UWallRunMovementMode::UpdateCameraClamp(float DeltaSeconds, UMoverComponent* MoverComp) { // Only proceed if the owning Pawn has a player controller if (APlayerController* PlayerController = Cast<APlayerController>(Cast<APawn>(MoverComp->GetOwner())->GetController())) { // --- New Code Start --- FRotator ControlRot = PlayerController->GetControlRotation(); // --- New Code End --- } } ```
5. Compute the wall run direction by taking the cross product of `WallNormal` and the world up vector, then normalize the result. ```cpp if (APlayerController* PlayerController = Cast<APlayerController>(Cast<APawn>(MoverComp->GetOwner())->GetController())) { FRotator ControlRot = PlayerController->GetControlRotation(); // --- New Code Start --- // Direction along the wall surface (perpendicular to the wall normal, in the horizontal plane) FVector WallRunDir = FVector::CrossProduct(WallNormal, FVector::UpVector); WallRunDir.Normalize(); // --- New Code End --- } ``` > [!TIP] > The cross product vector is perpendicular to the `WallNormal` and `UpVector` vectors.
6. If the dot product of `WallRunDir` with the Actor's forward vector is negative, flip `WallRunDir` so it always points in the direction the character is running. ```cpp if (APlayerController* PlayerController = Cast<APlayerController>(Cast<APawn>(MoverComp->GetOwner())->GetController())) { FRotator ControlRot = PlayerController->GetControlRotation(); // Direction along the wall surface (perpendicular to the wall normal, in the horizontal plane) FVector WallRunDir = FVector::CrossProduct(WallNormal, FVector::UpVector); WallRunDir.Normalize(); // --- New Code Start --- if (FVector::DotProduct(WallRunDir, MoverComp->GetOwner()->GetActorForwardVector()) < 0.f) ``` <!-- truncated: 10 of 15 lines --> — see [source](mover-04-wall-running-movement-mode.md) > [!NOTE] > The cross product gives a direction perpendicular to the wall, but it could point either forward or backward relative to the character. This check ensures `WallRunDir` always matches the character's travel direction.
7. After the dot product `if` statement, convert `WallRunDir` to a `FRotator`. ```cpp if (FVector::DotProduct(WallRunDir, MoverComp->GetOwner()->GetActorForwardVector()) < 0.f) { WallRunDir *= -1.f; } // --- New Code Start --- FRotator WallRunRot = WallRunDir.Rotation(); // --- New Code End --- ```
8. Calculate the normalized yaw difference between the current control rotation and the wall run direction. ```cpp // Yaw offset (in degrees) between the camera and the wall run direction, normalized to [-180, 180] float YawDelta = FRotator::NormalizeAxis(ControlRot.Yaw - WallRunRot.Yaw); ``` > [!TIP] > `FRotator::NormalizeAxis` wraps the angle into the range [-180, 180] so that yaw comparisons work correctly across the 0/360 degree boundary.
9. Clamp `YawDelta` to the range [`-MaxYawOffset`, `MaxYawOffset`] degrees: ```cpp // Clamp the offset to the allowed range float ClampedYawDelta = FMath::Clamp(YawDelta, -MaxYawOffset, MaxYawOffset); ```
10. Construct `TargetRotation` from the wall run direction's yaw plus the clamped offset. Preserve the camera's current pitch and roll. ```cpp // Build the target rotation: wall run yaw + clamped offset, preserving camera pitch and roll FRotator TargetRotation = WallRunRot; TargetRotation.Yaw += ClampedYawDelta; TargetRotation.Pitch = ControlRot.Pitch; TargetRotation.Roll = ControlRot.Roll; ```
11. At the end of the outer `if` statement, interpolate the control rotation toward `TargetRotation` and apply the rotation to the player controller. ```cpp // Smoothly move the camera toward the target rotation FRotator SmoothedRot = FMath::RInterpTo(ControlRot, TargetRotation, DeltaSeconds, WallRunCameraInterpolationSpeed); PlayerController->SetControlRotation(SmoothedRot); ``` > [!TIP] > `FMath::RInterpTo` interpolates between two rotators at a given speed per second. `DeltaSeconds` keeps the interpolation frame-rate independent.

Your finished `UpdateCameraClamp()` function should look like this:

```cpp
void UWallRunMovementMode::UpdateCameraClamp(float DeltaSeconds, UMoverComponent* MoverComp)
{
	// Only proceed if the owning Pawn has a player controller
	if (APlayerController* PlayerController = Cast<APlayerController>(Cast<APawn>(MoverComp->GetOwner())->GetController()))
	{
		FRotator ControlRot = PlayerController->GetControlRotation();
		
		// Direction along the wall surface (perpendicular to the wall normal, in the horizontal plane)
		FVector WallRunDir = FVector::CrossProduct(WallNormal, FVector::UpVector);
		WallRunDir.Normalize();
```

<!-- truncated: 10 of 32 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define SimulationTick\_Implementation

Now, you’ll pull all the code you’ve implemented together in `SimulationTick` and define how the Movement Mode works.

Each frame, `SimulationTick` will:

1. Run standard Mover setup to initialize movement components and state variables.
2. If not initialized, run the `InitializeWallRun()` function.
3. Call `ApplyMovementAlongWall` to move the player forward.
4. Call `ProcessWallJump` to check if it should wall jump.
5. Check if there is still a wall nearby and stop the wall run if no wall is found.
6. If the wall run movement can continue, update `HitLocation`, `WallNormal`, `WallTangentVector`, `StartLocation`, and reset `ElapsedTime`.
7. Use updated wall information to check for sharp turns.
8. Update the camera clamp.

#### Add Standard Setup Code

At the start of `SimulationTick_Implementation`, add the same movement setup code you added to the Grappling Hook Movement Mode:

```cpp
void UWallRunMovementMode::SimulationTick_Implementation(const FSimulationTickParams& Params, FMoverTickEndData& OutputState)
{
	/*
	// --- Standard Movement Mode Setup Code STARTS ---
	*/
UMoverComponent* MoverComp = GetMoverComponent();
	const FMoverTickStartData& StartState = Params.StartState;
	USceneComponent* UpdatedComponent = Params.MovingComps.UpdatedComponent.Get();
	UPrimitiveComponent* UpdatedPrimitive = Params.MovingComps.UpdatedPrimitive.Get();
	FProposedMove ProposedMove = Params.ProposedMove;
```

<!-- truncated: 10 of 65 lines --> — see [source](mover-04-wall-running-movement-mode.md)

#### Initialize Wall Running

Call `InitializeWallRun()` if the wall run movement hasn’t been initialized yet.

To check for a valid wall hit location and initialize a new wall run, follow these steps:

1. After the standard movement setup code, add an if statement that checks if `FindWall()` has run and set `HitLocation` to non-zero value. This prevents the wall run logic from executing before a wall has been detected. ```cpp // Only run wall run logic if a valid wall hit has been registered if (HitLocation != FVector(0, 0, 0)) { } ```
2. Inside the `if` statement, check that this is the first frame of the wall run (`bIsLocationInitialized` is false). If so, call `InitializeWallRun()` to set up the starting position and state. ```cpp // Only run wall run logic if a valid wall hit has been registered if (HitLocation != FVector(0, 0, 0)) { // --- New Code Start --- // First frame of wall run — set up starting position and state if (!bIsLocationInitialized) { InitializeWallRun(DeltaSeconds, MoverComp); } // --- New Code End --- ``` <!-- truncated: 10 of 12 lines --> — see [source](mover-04-wall-running-movement-mode.md)

#### Move Player Along the Wall

Move the player and then call `FindWall()` to get the wall location and normal at the player’s new location. You’ll use this updated wall information to perform checks to detect if the movement should end.

To move the player and update `FindWall()` data, follow these steps:

1. After the inner `if` statement, call `ApplyMovementAlongWall()` to move the character along the wall this frame. ```cpp // Only run wall run logic if a valid wall hit has been registered if (HitLocation != FVector(0, 0, 0)) { // First frame of wall run — set up starting position and state if (!bIsLocationInitialized) { InitializeWallRun(DeltaSeconds, MoverComp); } ``` <!-- truncated: 9 of 16 lines --> — see [source](mover-04-wall-running-movement-mode.md)
2. Before updating the `FindWall()` check from the player’s new location, check that `WallRunComponent` has a value.
3. In the `if` statement, declare two vectors for `FindWall` to save the new wall information to, then call `FindWall()`. ```cpp // Only run wall run logic if a valid wall hit has been registered if (HitLocation != FVector(0, 0, 0)) { // First frame of wall run — set up starting position and state if (!bIsLocationInitialized) { InitializeWallRun(DeltaSeconds, MoverComp); } // Move the character along the wall surface ``` <!-- truncated: 10 of 24 lines --> — see [source](mover-04-wall-running-movement-mode.md)

#### End the Wall Run

Use the wall information in the player’s new location to check for and process a wall jump, update the rest of the wall data, and detect sharp turns.

To check for conditions that end the wall run, follow these steps:

1. In the `if (WallRunComponent)` statement, call `ProcessWallJump()`. If it returns `true`, return out of `SimulationTick` early. A wall jump has been applied and the Movement Mode is transitioning to `Falling`. ```cpp // Refresh wall data and handle state transitions if (WallRunComponent) { FVector FoundWallLocation; FVector FoundWallNormal; bool bFoundWall = WallRunComponent->FindWall(FoundWallLocation, FoundWallNormal); // --- New Code Start --- // Apply wall jump if requested; transition to Falling and return if (ProcessWallJump(MoverComp, UpdatedComponent, OutputSyncState, FoundWallNormal, FoundWallLocation)) ``` <!-- truncated: 10 of 15 lines --> — see [source](mover-04-wall-running-movement-mode.md)
2. If `FindWall()` returned `false`, queue the `Falling` movement mode and `return`. ```cpp // Apply wall jump if requested; transition to Falling and return if (ProcessWallJump(MoverComp, UpdatedComponent, OutputSyncState, FoundWallNormal, FoundWallLocation)) { return; } // --- New Code Start --- // Wall lost — end the wall run if (!bFoundWall) { ``` <!-- truncated: 10 of 14 lines --> — see [source](mover-04-wall-running-movement-mode.md)
3. To check for sharp turns in the player’s new location, you need to update the rest of the wall data first. You’ll use the updated wall data for calculations during the next frame. If the wall is still present, update stored wall data for the next frame. ```cpp // Wall lost — end the wall run if (!bFoundWall) { MoverComp->QueueNextMode("Falling", false); return; } // --- New Code Start --- // Wall still present — update stored wall data for next frame if (bFoundWall) ``` <!-- truncated: 10 of 26 lines --> — see [source](mover-04-wall-running-movement-mode.md) > [!NOTE] > Setting `ElapsedTime` to `0` every frame keeps the lerp alpha in `ApplyMovementAlongWall` from accumulating.
4. After the `if (bFoundWall)` statement, call `DetectSharpTurnBreak()`. If it returns `true`, the wall run has ended and `DetectSharpTurnBreak()` queued the Falling Movement Mode. ```cpp // Wall still present — update stored wall data for next frame if (bFoundWall) { HitLocation = FoundWallLocation; WallNormal = FoundWallNormal; WallTangentVector = FVector::CrossProduct(FVector::UpVector, WallNormal); WallTangentVector.Normalize(); StartLocation = HitLocation + WallNormal * DistanceFromWall; // Reset each frame so Alpha in ApplyMovementAlongWall doesn't accumulate ElapsedTime = 0.f; ``` <!-- truncated: 10 of 25 lines --> — see [source](mover-04-wall-running-movement-mode.md)

#### Update the Player Camera

Near the end of `SimulationTick`, after the `if (DetectSharpTurnBreak(MoverComp))` statement, you know the player is continuing the wall run movement, so call `UpdateCameraClamp()` to constrain the camera yaw to the wall run direction.

```cpp
// Only run wall run logic if a valid wall hit has been registered
if (HitLocation != FVector(0, 0, 0))
{
	// First frame of wall run — set up starting position and state
	if (!bIsLocationInitialized)
	{
		InitializeWallRun(DeltaSeconds, MoverComp);
	}
	// Move the character along the wall surface
	ApplyMovementAlongWall(DeltaSeconds, MoverComp, UpdatedComponent, OutputSyncState);
```

<!-- truncated: 10 of 56 lines --> — see [source](mover-04-wall-running-movement-mode.md)

The full `SimulationTick` function should look like this:

```cpp
// Runs every tick to orchestrate wall run movement — calls all other functions in this module in sequence
void UWallRunMovementMode::SimulationTick_Implementation(const FSimulationTickParams& Params, FMoverTickEndData& OutputState)
{
	/*
	// --- Standard Movement Mode Setup Code STARTS ---
	*/
	UMoverComponent* MoverComp = GetMoverComponent();
	const FMoverTickStartData& StartState = Params.StartState;
	USceneComponent* UpdatedComponent = Params.MovingComps.UpdatedComponent.Get();
	UPrimitiveComponent* UpdatedPrimitive = Params.MovingComps.UpdatedPrimitive.Get();
```

<!-- truncated: 10 of 106 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define Deactivate()

`Deactivate()` runs when the player character switches out of the Wall Run Movement Mode. It resets `PreviousWallTangent`, the camera rotation, and the variables initialized in `InitializeWallRun`. It also starts a new cooldown timer with `SetCooldown()`.

```cpp
void UWallRunMovementMode::Deactivate(const FMoverEventContext& Context, FName NextModeName, const FMoverSimContext& SimContext)
{
	Super::Deactivate(Context, NextModeName, SimContext);

	HitLocation = FVector::ZeroVector;
	WallNormal = FVector::ZeroVector;
	WallTangentVector = FVector::ZeroVector;
	PreviousWallTangent = FVector::ZeroVector;
	ElapsedTime = 0.f;
	bIsLocationInitialized = false;
```

<!-- truncated: 10 of 20 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Define OnRegistered() and OnUnregistered()

Just like in your Grappling Hook Movement Mode, use `OnRegistered()` to set up references when the Movement Mode is connected to the Mover system and use `OnUnRegistered()` for unbinding events and clearing external references when the Movement Mode is removed from the system.

`OnRegistered()` initializes the `CommonLegacySettings`, the Mover Component reference, the `WallRunActorComponent` reference, and the player’s camera component reference.

```cpp
void UWallRunMovementMode::OnRegistered(const FName ModeName, const FMoverSimContext& SimContext)
{
	Super::OnRegistered(ModeName, SimContext);

	CommonLegacySettings = GetMoverComponent()->FindSharedSettings<UCommonLegacyMovementSettings>();
	ensureMsgf(CommonLegacySettings, TEXT("Failed to find instance of CommonLegacyMovementSettings on %s. Movement may not function properly."), *GetPathNameSafe(this));
	UMoverComponent* MoverComp = GetMoverComponent();
	WallRunComponent = MoverComp->GetOwner()->FindComponentByClass<UWallRunActorComponent>();
	Camera = MoverComp->GetOwner()->FindComponentByClass<UCameraComponent>();
}
```

`OnUnregistered()` resets the `CommonLegacySettings` to a null pointer and calls the parent function.

```cpp
void UWallRunMovementMode::OnUnregistered(const FMoverSimContext& SimContext)
{
	CommonLegacySettings = nullptr;
	Super::OnUnregistered(SimContext);
}
```

### Complete Code

The finished `WallRunMovementMode.h` file should look like this:

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.

#pragma once

#include "CoreMinimal.h"
#include "MovementMode.h"
#include "Camera/CameraComponent.h"
#include "WallRunActorComponent.h"
#include "WallRunMovementMode.generated.h"
```

<!-- truncated: 9 of 137 lines --> — see [source](mover-04-wall-running-movement-mode.md)

The finished `WallRunMovementMode.cpp` file should look like this:

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.

#include "WallRunMovementMode.h"
#include "GameFramework/Pawn.h"
#include "Camera/CameraComponent.h"
#include "MoveLibrary/MovementUtils.h"
#include "MoveLibrary/FloorQueryUtils.h" 
#include "MoverComponent.h"
#include "DefaultMovementSet/Settings/CommonLegacyMovementSettings.h"
#include "DefaultMovementSet/InstantMovementEffects/BasicInstantMovementEffects.h"
```

<!-- truncated: 10 of 334 lines --> — see [source](mover-04-wall-running-movement-mode.md)

## Add Wall Running to the Character Blueprint

Now that you’ve implemented the movement behavior, you can add the Movement Mode to BP\_ParkourPawn.

### Add the Component and Movement Mode

To add the Wall Run Movement Mode to the player character, follow these steps:

1. In Unreal Editor, open your Pawn Blueprint.
2. In the **Components** panel, add a **WallRunActor** component. ![Image](https://dev.epicgames.com/community/api/documentation/image/735b95e3-7d58-40c7-9751-21133df65871)
3. Select the **ExtendedCharacterMoverComponent**.
4. In the **Details** panel, in the **Mover** section, expand **Movement Modes**.
5. Add a new map element to the **Movement Modes** list and enter `WallRun` as the mode name. You’ll reference this name in Event Graph logic.
6. In the new map element’s dropdown list, select **Wall Run Movement Mode**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f8ab8de8-8ff6-4bb8-8a76-b78457a5298d)
7. Compile the Blueprint.

### Queue the Movement Mode

Unlike sprint and grapple, wall running requires environmental conditions, not an input, to queue the Movement Mode, so you’ll use Event Tick to check for and queue the Wall Run movement mode.

The logic here will check for these conditions:

- Is the player falling (i.e. just finished a jump, grapple, or similar movement)?
- Is there a wall in range?
- Is the player moving fast enough to wall run?

> [!TIP]
> When working in node graphs, ensure **Context Sensitive** is enabled in the node actions list as often as possible so Unreal Engine can automatically add appropriate targets to function nodes for you.

To queue the Movement Mode, follow these steps:

1. In the Pawn’s **EventGraph** tab, in the **My Blueprint** panel, expand the **EventGraph** list and double-click **Event Tick** to find it in the graph.
2. Drag off the **Parent: Tick** node and add a **Branch** node to test if the player is in the Falling Movement Mode. ![Image](https://dev.epicgames.com/community/api/documentation/image/6af6c0b4-e9c8-4593-96ed-d25cad0aa64c)
3. Add the falling condition: For the **Branch** node’s **Condition** pin, connect an **Is Falling (ExtendedCharacterMoverComponent)** node. > [!TIP] > To access this option, enable **Context Sensitive** in the node actions list. ![Image](https://dev.epicgames.com/community/api/documentation/image/7a3e1aba-b646-44ef-8138-b50ebd921f26)
4. Drag off the **Branch** node’s **True** pin and add a second **Branch** node. This **Branch** node will test if a wall is in range and the character is moving at an appropriate velocity to start wall running.
5. Add the Find Wall condition: Below the second **Branch** node, add a **Find Wall (WallRunActor)** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/7c1a116e-6de1-4c59-af22-c7fd4549d1dd)
6. Add the player speed condition: In the **Variables** list, create a new **float** variable named `WallRunSpeedThreshold`. Compile the Blueprint and enter `750` as its default value. > [!NOTE] > A speed threshold of 750 cm/s makes the wall run only work if the player is sprinting. Below the **FindWall** node, right-click to add a new node, search for `get velocity mover`, and add a **Get Velocity (ExtendedCharacterMoverComponent)** node. You only need the player’s horizontal speed, so isolate the X and Y values from the velocity result. In the **Get Velocity** node, right click the **Return Value** pin and select **Split Struct Pin**. Connect the **Return Value X** and **Return Value Y** pins to a new **Make Vector** node. Drag off the **Make Vector** node’s **Return Value** pin, add a **Vector Length** node, and then check if its **Return Value** is greater or equal to **WallRunSpeedThreshold**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ae671a57-801c-481e-a41d-fe0cfdd1ddd0) > [!TIP] > Getting the length of the flattened vector tells you how fast the player is moving horizontally.
7. Connect the **Find Wall** node’s **Return Value** and player speed condition with an **And** boolean node, and then connect the **And** node to the second **Branch** node’s **Condition** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/5590abbc-279d-4fa9-ae6f-efe258ae2c3d)
8. In the **Variables** list, create two new **Vector** variables: `OutWallLocation` `OutWallNormal` You’ll use these variables to store the vectors that `FindWall()` calculated and then pass these values to the WallRun Movement Mode when queueing it.
9. From the second **Branch** node’s **True** pin, connect a **Set OutWallLocation** node, then connect a **Set OutWallNormal** node. Connect the **Find Wall** function node’s outputs to the respective **Set** nodes to save these values for later. ![Image](https://dev.epicgames.com/community/api/documentation/image/3ee569c5-56f0-4c75-8a1e-1343bea47fb5)
10. After the second **Set** node, add a **Queue Next Movement Mode (ExtendedCharacterMoverComponent)**. Enter `WallRun` as the **Desired Mode Name**. ![Image](https://dev.epicgames.com/community/api/documentation/image/8430fe1a-6cd5-40a1-8600-5363fd0ca213)
11. Add a comment to group these nodes together.
12. Save and compile the Blueprint.

Your final EventTick logic should look like this:

_Blueprint graph snippet:_

```text
Begin Object Class=/Script/BlueprintGraph.K2Node_Event Name="K2Node_Event_2" ExportPath="/Script/BlueprintGraph.K2Node_Event'/Game/Parkour/Blueprints/BP_ParkourPawn.BP_ParkourPawn:EventGraph.K2Node_Event_2'"
   EventReference=(MemberParent="/Script/CoreUObject.Class'/Script/Engine.Actor'",MemberName="ReceiveTick")
   bOverrideFunction=True
   NodePosY=128
   bCommentBubblePinned=True
   NodeGuid=E50AC0C94441D68999A36E8638944ED1
   CustomProperties Pin (PinId=94F81A914EBEF3C74B640BBD3E86BB7E,PinName="OutputDelegate",Direction="EGPD_Output",PinType.PinCategory="delegate",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent="/Script/CoreUObject.Class'/Script/Engine.Actor'",MemberName="ReceiveTick"),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
   CustomProperties Pin (PinId=71498E6D4EE655068D98DDBF391D9B75,PinName="then",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallParentFunction_2 3196EF3A4CC9384F567CB4A1DA099550,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
   CustomProperties Pin (PinId=C6C0CD2E415C549BF419A7A63359EC90,PinName="DeltaSeconds",PinToolTip="Delta Seconds\nFloat (single-precision)",Direction="EGPD_Output",PinType.PinCategory="real",PinType.PinSubCategory="float",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultValue="0.0",AutogeneratedDefaultValue="0.0",LinkedTo=(K2Node_CallParentFunction_2 775A11C9427BC4342A34E097AD5F75D3,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
End Object
```

<!-- truncated: 10 of 200 lines --> — see [source](mover-04-wall-running-movement-mode.md)

### Check for Double Jump While Wall Running

Your character includes some Blueprint logic that handles jump actions. Every frame, the Blueprint checks for jump input and if the player has pressed jump while being on the ground, it triggers a Double Jump event that creates a multi-jump move. When you created the Wall Running Movement mode, you added the `Mover_IsOnGround` tag so the conditions for jumping will be true even when wall running. You’ll modify the existing jump-handling logic to check if the player is in the Wall Run Movement Mode and call `SetWallJump()` if they are.

> [!NOTE]
> You implemented `SetWallJump()` in the `WallRunActorComponent` class. This function sets `bShouldWallJump` to true, starts the wall jump cooldown, and queues `ResetWallJump()`. Then next tick, `ProcessWallJump()` in the Movement Mode checks `bShouldWallJump`.

To check for jump input during a wall run, follow these steps:

1. In the **My Blueprint** panel, double-click the **Double Jump** event to find it in the graph. This logic applies a multi jump to whatever the current Movement Mode is doing. Instead of always running the existing logic, you want to instead call `SetWallJump()` if the player is wall running.
2. Delete the wire coming from the **Event DoubleJump** node and add some space between the event node and the other nodes. ![Image](https://dev.epicgames.com/community/api/documentation/image/a20bf53f-894a-4548-8d68-d69d6e3dc7d0)
3. Drag off the event node pin and add a **Branch** node to check if the player is currently in the Wall Run Movement Mode.
4. Set up the **Branch** node’s **Condition** to check if the active Movement Mode is named **WallRun**: Below the **Branch** node, add a **Get Movement Mode Name (ExtendedCharacterMoverComponent)**. Drag off the **Return Value** pin, add an **Equal** operator node and enter `WallRun` in the second pin’s text box. Connect the **Equal** node’s return value pin to the **Condition** pin.
5. Connect the **Branch** node’s **False** pin to the existing **Queue Layered Movement Node**.
6. Drag off the **Branch** node’s **True** pin and add a **Set Wall Jump (WallRunActor)** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/37f871c4-028a-4e2e-83b5-cec93aeca2c6)
7. Save and compile the Blueprint.

### Add a Wall Run Option to OnMovementModeChanged Event

Just like you did with the Grappling Hook Movement Mode, you’ll need to initialize the Wall Run Movement Mode with some information when it becomes the active Movement Mode.

To set up the Wall Run Movement mode with the found wall location and normal from `FindWall()`, follow these steps:

1. In the **My Blueprint** panel, double-click **OnMovementModeChanged\_Event** to find it in the graph.
2. In the **Switch on Name** node, add a new pin, and use the **Details** panel to name it `WallRun`.
3. Similar to the Grappling Hook setup, drag off the **WallRun** pin, add a **Cast To WallRunMovementMode** node, and connect its **Object** pin to a **Find Movement Mode By Name (ExtendedCharacterMoverComponent)** node.
4. In the **Find Movement Mode** node, enter `WallRun` as the **Movement Mode Name**. ![Image](https://dev.epicgames.com/community/api/documentation/image/5566c4b6-53df-4d9f-b572-5769ae853809)
5. After the **Cast To** node, connect a **Set Hit Location** node and a **Set Wall Normal** node. > [!NOTE] > In the node actions list, you may need to turn off **Context Sensitive** to find nodes for these Wall Run Movement Mode variables.
6. Connect the **Cast To** node’s **As Wall Run Movement Mode** pin to the **Target** pin of both **Set** nodes.
7. In the **My Blueprint** panel, from the **Variables** list, drag **OutWallLocation** onto the **Hit Location** pin and drag **OutWallNormal** onto the **Wall Normal** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/b32980f7-9b67-4453-adc7-f0a9a8936d95)
8. Save and compile your Blueprint.

## Test the Wall Running Movement

Play your game, run toward a wall, and jump at the wall to try running along it. Try to jump while wall running both in a location where the wall run can continue and in a location where jumping ends the wall run. Experiment with building different angles of wall segments to see what angles continue or end a wall run.

> [!TIP]
> For jumping from wall to wall, try positioning parallel walls about three meters apart.

[Video: V_oVXIHq](https://dev.epicgames.com/community/api/cms/videos/V_oVXIHq/embed.html)

### Adjust Wall Running Behavior

To adjust wall running behavior, select your Pawn’s **ExtendedCharacterMoverComponent** and expand the **Movement Mode > WallRun**  properties. Adjust **Wall Run Speed** and the wall jump velocity values to speed up or slow down the wall run movement.

![Image](https://dev.epicgames.com/community/api/documentation/image/1ac96293-ad9a-4cce-9c11-8c9ca6189a74)

### Mark Walls as Runnable or Not Runnable

When you defined the `FindWall()` function in the Wall Run Actor Component class, you added this check for a `NoWallRun` Actor tag:

```cpp
// If Actor is tagged NoWallRun, skip it and continue to next loop iteration
if (HitActor->ActorHasTag(FName("NoWallRun")))
{
	continue;
}
```

To add this Actor tag to a wall Actor in your level and prevent the player from wall running on it, follow these steps:

1. In the level editor, select a wall or other surface in your level.
2. In the **Details** panel, search for `tags`. In the **Actor** section, next to the **Tags** list, click **+** to add a new Actor tag.
3. Enter `NoWallRun` as the tag’s name. ![Image](https://dev.epicgames.com/community/api/documentation/image/3fa1042a-6ac6-406b-89ea-0cf0dfd8d7b9)

However, it’s best to design this Actor tag check so that you have to add tags to as few Actors as possible. Depending on what portion of your level should be wall runnable, you can negate the if statement and change the tag name to make this Actor tag check more convenient for your project.

For example, to make Actors opt in to being wall runnable instead of opting out, change the Actor tag check in your code to this:

```cpp
// If Actor does not have "WallRunnable" tag, skip it and continue to next loop iteration
if (!HitActor->ActorHasTag(FName("WallRunnable")))
{
	continue;
}
```

In this case, you’d add the `WallRunnable` tag to valid walls in your level instead of restricting walls with the `NoWallRun` tag.

## Next Up

Your Pawn character now has all their movement behaviors! To round out your game, you’ll add checkpoints and a respawn mechanic, and then build your parkour obstacle course.

- [Track Progress With Checkpoints](parkour-05-course-progress-with-checkpoints.md) — Build a Checkpoint gameplay object in C++ and Blueprints to track a player’s progress through a platforming obstacle course and set where they respawn.
