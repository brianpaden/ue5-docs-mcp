# Wall Running Movement Mode

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mover-04-wall-running-movement-mode

> Application Version: 5.8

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
4. Declare a `public` `bool` variable named `bShouldWallJump` and set its default value to `false`. No `UPROPERTY` macro is needed here.
5. Declare `protected` variables. Expose them to Blueprints with a `UPROPERTY` that contains `EditAnywhere` and `Category = "Wall Run"`. `float TraceDistance = 85.f;` `bool bIsOnCooldown = false;` `float ForwardAngleDegrees = 15.f;` `float WallRunCD = 0.8f;` `float WallJumpCD = 0.2f;` `float WallNormalTolerance = 0.35f;`
6. Also in the `protected` section, declare a `FTimerHandle` for the wall running cooldown and the jump cooldown.

The finished `WallRunActorComponent.h` file should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;Components/ActorComponent.h&quot;\n#include &quot;WallRunActorComponent.generated.h&quot;\n\n\nUCLASS( ClassGroup=(Custom), meta=(BlueprintSpawnableComponent) )\n",
  "lines_of_code": 80,
  "id": 198880,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg4ODAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--1d3fbe50ae7d84fd167d19e8b4f53c476accfe8063626be825d0696c85c0b014",
  "settings": {
    "is_hidden": false
  }
}
```

### Set up WallRunActorComponent.cpp

In `WallRunActorComponent.cpp`, add the following includes:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "#include &quot;WallRunActorComponent.h&quot;\n// --- New Code Start ---\n#include &quot;GameFramework/Actor.h&quot;\n#include &quot;Engine/World.h&quot;\n// --- New Code End ---\n",
  "lines_of_code": 5,
  "id": 198881,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg4ODEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--949b97eb32e525583148e8b047376c3a68338ea194f360303024cc57163d9aad",
  "settings": {
    "is_hidden": false
  }
}
```

### Disable Ticking in the Constructor

This Movement Mode uses cooldowns, jump actions, and wall detection to control movement behavior, so per-frame updates and checks aren’t needed. Disable ticking to avoid unnecessary overhead.

The component’s constructor should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UWallRunActorComponent::UWallRunActorComponent()\n{\n    PrimaryComponentTick.bCanEverTick = false;\n}\n",
  "lines_of_code": 4,
  "id": 198882,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg4ODIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--5ff467a9e6b15191c973b930473d7b754896748e538ad8da67d39b11292c4f6a",
  "settings": {
    "is_hidden": false
  }
}
```

### Define SetCooldown()

`SetCooldown()` starts the wall run cooldown timer.

This component class has functions that work with timers and line traces. These operations use the `UWorld`, which is the top-level runtime context for everything in your level. Always check that the `UWorld` is valid before calling functions or storing pointers that rely on it.

The `SetCooldown()` function does the following:

1. Sets `bIsOnCooldown` to true, indicating a wall run cooldown is active.
2. Gets the `UWorld` and checks that it’s valid.
3. Calls `SetTimer()` on the `UWorld`’s `FTimerManager` so `ResetCooldown()` runs on this component after the wall running cooldown expires. Pass `SetTimer()` the following arguments: `ResetCDTimerHandle`: The FTimerHandle identifier for the timer. `this`: The owning object. `&UWallRunActorComponent::ResetCooldown`: Pointer to a function to call after the timer has expired. `WallRunCD`: The number of seconds the timer should run. `false`: Whether the timer loops or not.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunActorComponent::SetCooldown()\n{\n\t// Activates wall run cooldown state, blocking wall run attempts\n\tbIsOnCooldown = true;\n\n\tif (UWorld* World = GetWorld())\n\t{\n\t\t// Schedules ResetCooldown() to run after WallRunCD seconds (one-shot timer) \n\t\tWorld-&gt;GetTimerManager().SetTimer(\n\t\t\tResetCDTimerHandle, this, &amp;UWallRunActorComponent::ResetCooldown, WallRunCD, false);\n",
  "lines_of_code": 12,
  "id": 198883,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg4ODMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--ba3ca9fea9523ab1c522c58523646c67e987260a55b7c277daef3ede2b843163",
  "settings": {
    "is_hidden": false
  }
}
```

### Define ResetCooldown()

`ResetCooldown()` sets `bIsOnCooldown` to false.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunActorComponent::ResetCooldown()\n{\n    bIsOnCooldown = false;\n}\n",
  "lines_of_code": 4,
  "id": 198884,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg4ODQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--6d6d761f17e1bfeb98fa664f05378ced5db901ecb1cc52c7c8c2bdef3f6b5216",
  "settings": {
    "is_hidden": false
  }
}
```

### Define SetWallJump()

`SetWallJump()` performs the same operations as `SetCooldown()` but for the wall jump cooldown.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunActorComponent::SetWallJump()\n{\n\t// Marks that a wall jump has been requested (consumed by Movement Mode)\n\tbShouldWallJump = true;\n\n\tif (UWorld* World = GetWorld())\n\t{\n\t\t// Schedules ResetWallJump() to clear the jump request after WallJumpCD seconds (one-shot timer)\n\t\tWorld-&gt;GetTimerManager().SetTimer(\n\t\t\tResetWallJumpTimerHandle, this, &amp;UWallRunActorComponent::ResetWallJump, WallJumpCD, false);\n",
  "lines_of_code": 12,
  "id": 198885,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg4ODUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--b1e92b2ebc1f096ab742bb6207f30987fc8473d567cdeadbf452cd096d9bd665",
  "settings": {
    "is_hidden": false
  }
}
```

### Define ResetWallJump()

`ResetWallJump()` sets `bShouldWallJump` to false.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunActorComponent::ResetWallJump()\n{\n    bShouldWallJump = false;\n}\n",
  "lines_of_code": 4,
  "id": 198886,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg4ODYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--2a3bfe200ba468f42071effcb489f25e21b62c24f10216666203ec3b13d72c57",
  "settings": {
    "is_hidden": false
  }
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

1. In the function, store the component’s owning player and return `false` if the player isn’t valid.
2. Return `false` if wall running is currently on cooldown.
3. Declare and get two new `FVectors`: `Start`: the player’s current location. `Right`: The player’s right vector.
4. Convert the player’s `Right` vector into a `FRotator`: Declare a `FRotator` named `RightRot`. An `FRotator` stores the pitch (up/down tilt), yaw (turn left/right), and roll (sideways tilt) around each axis. Use `FRotationMatrix::MakeFromX(Right)` to convert the player’s `Right` vector into a full 3D coordinate frame. This rotation matrix uses `Right` as the forward X axis and calculates Y and Z to maintain orthogonality. Call `.Rotator();` on the `FRotationMatrix` to convert it to a `FRotator` to store in `RightRot`.
5. Rotate the `RightRot`’s `Yaw` forward by `ForwardAngleDegrees` to bias the angle forward so a line trace will detect walls the player is moving towards, not directly beside.
6. Get the normalized vector of `RightRot` to use in the line trace.
7. Repeat the process for the left side, using the negated `Right` vector to build the rotation matrix. Because the left direction faces the opposite way, add `ForwardAngleDegrees` to the `Yaw` instead of subtracting it, so both traces angle toward the player's forward direction.
8. Declare an array with `LeftDir` and `RightDir` as elements.
9. To set up variables and collision query parameters to perform line traces and store hits, declare the following local variables: `FHitResult Hit` `FCollisionQueryParams Params;` Add `AddIgnoredActor(Owner);` to `Params` so line traces ignore the Pawn.

To perform the line trace and save a hit, follow these steps:

1. Add a `for` loop that repeats the line trace for each `FVector` (right and left) in the `Directions` array.
2. In the loop, calculate where the trace should end by starting at the player and moving `TraceDistance` units (cm) in the `Dir` vector’s direction.
3. Perform a line trace with `GetWorld()->LineTraceSingleByChannel()`, storing the boolean result in a new variable named `bHit`. Pass the line trace `Hit`, `Start`, `End`, the `ECC_Visibility` collision channel (used for line-of-sight camera checks), and `Params`. This simulates a line trace from `Start` to `End`, colliding with any visible objects that aren’t the player, and stores the hit result data in `Hit`. The line trace returns `true` if it hit something and `false` if it didn’t.

To process the hit result, follow these steps:

1. After the line trace and still within the `for` loop, add an `if` statement to check `bHit`.
2. If there’s a hit, get and save the Actor that was hit, and check that the Actor is valid.
3. Ignore the Actor if it has a `NoWallRun` tag.
4. Get and save the hit’s impact normal, and then calculate the cross product of the impact normal and a `FVector::UpVector`.
5. Add an `if` statement to compare the cross product with `WallNormalTolerance`.
6. If the hit surface passes the wall check: Get the impact point of the line trace hit and save it to `OutWallLocation`. Get the safe normal of the impact normal and save it to `OutWallNormal`. Return `true`.
7. After the `if (bHit)` statement, at the end of the function, return `false`.

The finished `WallRunActorComponent.cpp` file should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#include &quot;WallRunActorComponent.h&quot;\n#include &quot;GameFramework/Actor.h&quot;\n#include &quot;Engine/World.h&quot;\n\n// Sets default values for this component&#39;s properties\nUWallRunActorComponent::UWallRunActorComponent()\n{\n\tPrimaryComponentTick.bCanEverTick = false;\n",
  "lines_of_code": 131,
  "id": 198901,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5MDEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--65233f03815180e96b2d2a4531330536a33dc6ec07d2b9764ba53b436e446df6",
  "settings": {
    "is_hidden": false
  }
}
```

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
2. In the header file, add the following includes and forward declarations:
3. In the `UCLASS` macro, add `Blueprintable` and `BlueprintType` specifiers.
4. In the `public` section, declare the class constructor.
5. Declare overrides for the core functions and `CommonLegacySettings` (same as the Grappling Hook Movement Mode).
6. In the cpp file, include the following headers:

### Implement Core Functions

To set up the class constructor and `GenerateMove` functions, follow these steps:

1. Add a class constructor that registers shared settings and adds the `Mover_IsOnGround` gameplay tag.
2. Add the implementation for `GenerateMove`. This is the same setup used in the Grappling Hook Movement Mode.

### Define InitializeWallRun()

`InitializeWallRun()` runs once at the start of a wall run movement once a valid wall is detected. It does the following to set up the initial state needed for wall running:

- Positions the character at a consistent offset from the wall.
- Computes the tangent direction to move along the wall.
- Aligns that direction with the player’s forward movement.
- Applies an initial camera roll based on which side the wall is on.

To implement `InitializeWallRun()`, follow these steps:

1. In the header file, in the protected section, declare the function.The function takes the following arguments: `float DeltaSeconds`: time step for the current frame `UMoverComponent* MoverComp`: the player’s Mover Component
2. Declare the following `public` variables and references:
3. In the .cpp file, implement the function. First, calculate the `StartLocation` where the player should begin on the wall by offsetting `HitLocation`.
4. Calculate the cross product of the detected wall’s surface normal and an up vector and get the safe normal of the resulting vector. Save the result as the `WallTangentVector`, or the direction that runs along the wall’s surface. The wall tangent becomes the axis the player moves along during the wall run.
5. Get and save the player’s current forward vector to compare with the wall tangent vector.
6. The wall tangent can point in either direction along the wall. Add an `if` statement that checks if the dot product between the tangent and the player’s forward vector is less than 0. If it is, negate the wall tangent to align it with forward movement.
7. Add an `if` statement to check that the player’s camera is valid. If it is, you can set up the camera to roll slightly while wall running.
8. In the `if` statement, detect which side of the player the wall is on by measuring alignment between the wall normal and player’s right vector: Get and save the player’s right vector with `GetActorRightVector()`. Calculate the dot product of `WallNormal` and `PlayerRight` and save it in a new `float` named `WallSideSign`.
9. In the header file, you set a default `CameraTargetRoll` of `11` degrees, which is appropriate if the wall is on the right side of the player. If the wall is to the left, negate the default value to roll the other way. Declare a new float named `FinalRoll` and set it to the inverse of `CameraTargetRoll` if `WallSideSign` is less than 0.
10. Get the current relative rotation of the player camera, set the roll to `FinalRoll`, and then apply the new rotation settings back to the camera component.
11. After the `if` statement, set `bIsLocationInitialized` to `true` to avoid calling this function again in future frames.

Your finished `InitializeWallRun()` function should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunMovementMode::InitializeWallRun(float DeltaSeconds, UMoverComponent* MoverComp)\n{\n\t// Offset start position slightly away from the wall \n\tStartLocation = HitLocation + WallNormal * DistanceFromWall;\n\n\t// Compute a horizontal direction along the wall (perpendicular to wall normal)\n\tWallTangentVector = FVector::CrossProduct(FVector::UpVector, WallNormal).GetSafeNormal();\n\n\t// Ensure wall run direction aligns with player forward direction\n\tFVector ForwardVector = MoverComp-&gt;GetOwner()-&gt;GetActorForwardVector();\n",
  "lines_of_code": 31,
  "id": 198917,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5MTcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--fd48093bbf4d644363c11a0ca818bd26b02d5fab69e0a811f9f3c43d600f871e",
  "settings": {
    "is_hidden": false
  }
}
```

### Define ApplyMovementAlongWall()

`ApplyMovementAlongWall()` uses the setup from `InitializeWallRun()` to move the player continuously along the wall each frame of the wall run movement.

This function:

- Advances the character along the wall tangent (the direction computed during initialization).
- Orients the player to face down the wall tangent.
- Maintains a consistent offset from the wall surface and keeps movement aligned to the wall plane.

To implement `ApplyMovementAlongWall()`, follow these steps:

1. In the header file, in the protected section, declare the function with the following arguments: `float DeltaSeconds`: The time step for the current frame. `UMoverComponent* MoverComp`: The player's Mover Component. `USceneComponent* UpdatedComponent`: The scene component to move. `FMoverDefaultSyncState& OutputSyncState`: The Mover sync state to update.
2. Declare the following `public` variables:
3. In the `.cpp` file, define `ApplyMovementAlongWall()` and increment `ElapsedTime` by `DeltaSeconds`:
4. To move the player each frame, you’ll lerp them from their current location forward by `WallRunSpeed` cm/s. Declare a new `FVector` to calculate and store the lerp endpoint. Add `WallTangentVector` scaled by `WallRunSpeed` to `StartLocation`.
5. For the lerp’s alpha weight, calculate the ratio of `ElapsedTime` to `TotalTime`.
6. Lerp `LocationToPlaceActor` between `StartLocation` and `LerpEndLocation` using `Alpha`. Set the world location of `UpdatedComponent` to `LocationToPlaceActor`.
7. Apply the new location to `UpdatedComponent`.
8. Apply the correct movement direction and orientation to the Pawn while on the wall: Set `UpdatedComponent`’s velocity to `WallTangentVector * WallRunSpeed` to orient the character in the correct direction. To rotate the player and ensure they continue to face down the wall, you’ll need to pass a rotator yaw value to `UpdatedComponent`. Use `ToOrientationRotator()` to convert `WallTangentVector` to a `FRotator` and store the result in a new variable named `WallRunRotation`. Then, zero out the pitch and roll to keep the character upright. Apply the new rotation to `UpdatedComponent`.
9. Update the `OutputSyncState` to keep Mover in sync with the player’s state: Call `OutputSyncState.SetTransforms_WorldSpace()`, passing the same location, rotation, and world velocity you just applied to `UpdatedComponent`.
10. As long as there is a wall, the player should never reach the end of the lerp, but it’s best practice to add a safety check just in case this happens. At the end of the function, add an `if` statement to check if `Alpha` is approaching 1. In the `if` statement, reset `ElapsedTime` and set `StartLocation` to the character's current world location so the next call of this function can calculate a new lerp end target further in front of the player.

Your finished `ApplyMovementAlongWall()` function should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunMovementMode::ApplyMovementAlongWall(\n\tfloat DeltaSeconds, UMoverComponent* MoverComp,\n\tUSceneComponent* UpdatedComponent, FMoverDefaultSyncState&amp; OutputSyncState)\n{\n\t// Advance elapsed time for this frame\n\tElapsedTime += DeltaSeconds;\n\n\t// Calculate the lerp target: one WallRunSpeed unit along the wall from StartLocation\n\tFVector LerpEndLocation = StartLocation + WallTangentVector * WallRunSpeed;\n\n",
  "lines_of_code": 40,
  "id": 198930,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5MzAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--faa1e6f6aa8b5d9484ac496db0b4bc342fc2bc2acd82c64db2ec7b42984df846",
  "settings": {
    "is_hidden": false
  }
}
```

### Define ProcessWallJump()

`ProcessWallJump()` checks whether a wall jump has been requested and, if so, applies the appropriate launch velocity and transitions the character to Falling.

This function:

- Checks if a wall jump has been requested.
- Applies a launch velocity that carries the character off the wall and upward.
- Transitions to Falling Movement Mode.

To implement `ProcessWallJump()`, follow these steps:

1. In the header file, declare `ProcessWallJump()` with a `bool` return type. The function takes the following arguments:
2. Declare the following `public` member variables:
3. In the `.cpp` file, define `ProcessWallJump()`. Start with an `if` statement that checks that `WallRunComponent` has a value and `bShouldWallJump` is `true`. For this function, all code except for a return statement goes inside this `if` statement.
4. Inside the `if` statement, create a new `WallRunRotation` rotator from `WallTangentVector` and zero out its pitch and roll.
5. Set the world location of `UpdatedComponent` to `LocationToPlaceActor`.
6. Set `ComponentVelocity` on `UpdatedComponent` to the combined wall jump velocity: forward along the wall tangent, horizontal away from the wall surface, and upward.
7. Set the world rotation of `UpdatedComponent` to `WallRunRotation`.
8. Sync `OutputSyncState` with the same location, rotation, and velocity.
9. Queue the `Falling` movement mode and return `true`. End the `if` statement.
10. After the `if` statement, return `false` for the case where no wall jump was requested.

Your finished `ProcessWallJump()` function should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "bool UWallRunMovementMode::ProcessWallJump(UMoverComponent* MoverComp, USceneComponent* UpdatedComponent, FMoverDefaultSyncState&amp; OutputSyncState, const FVector&amp; FoundWallNormal, const FVector&amp; FoundWallLocation)\n{\n\t// Check if a wall jump has been requested\n\tif (WallRunComponent &amp;&amp; WallRunComponent-&gt;bShouldWallJump)\n\t{\n\t\t// Build rotation from wall tangent direction, keeping the character upright\n\t\tFRotator WallRunRotation = WallTangentVector.ToOrientationRotator();\n\t\tWallRunRotation.Pitch = 0.f;\n\t\tWallRunRotation.Roll = 0.f;\n\n",
  "lines_of_code": 28,
  "id": 198940,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NDAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--8b2cb313682334697c562131831185cab43072c8ae429e4071dfa2fe174e06d0",
  "settings": {
    "is_hidden": false
  }
}
```

### Define DetectSharpTurnBreak()

`DetectSharpTurnBreak()` runs each frame during a wall run to detect sudden direction changes along the wall's surface. If the difference in wall angle is too large, it queues the Falling Movement Mode to end the wall run.

To implement `DetectSharpTurnBreak()`, follow these steps:

1. In the header file, declare `DetectSharpTurnBreak()` in the protected section. The function takes the player’s Mover Component as an argument.
2. In the `public` section, declare the following member variables:
3. In the `.cpp` file, define `DetectSharpTurnBreak()`. Start with an `if` statement that skips the angle comparison on the first frame (when `PreviousWallTangent` is still zero).
4. Inside the `if` statement, calculate the angle between `WallTangentVector` and `PreviousWallTangent`. Get the dot product (cosine) of the two vectors, pass the result to `FMath::Acos` to get the angle between them, and then use `FMath::RadiansToDegrees` to convert to degrees to compare with `MaxAngleDifference`.
5. If `AngleDegrees` exceeds `MaxAngleDifference`, call `QueueNextMode()` to transition to `Falling` and return `true`.
6. After the outer `if` statement, store `WallTangentVector` as `PreviousWallTangent` for the next frame, then return `false`.

Your finished `DetectSharpTurnBreak()` function should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "bool UWallRunMovementMode::DetectSharpTurnBreak(UMoverComponent* MoverComp)\n{\n\t// Skip on the first frame. PreviousWallTangent is zero until at least one frame has run\n\tif (!PreviousWallTangent.IsNearlyZero())\n\t{\n\t\t// Angle between last frame&#39;s wall tangent and the current one\n\t\tfloat AngleDegrees = FMath::RadiansToDegrees(\n\t\t\tFMath::Acos(FVector::DotProduct(WallTangentVector, PreviousWallTangent))\n\t\t);\n\t\t\n",
  "lines_of_code": 21,
  "id": 198947,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NDcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--99f10764307b28357af8e3c0c79c743c7c2754f97c86de4f1197c5b07fc84807",
  "settings": {
    "is_hidden": false
  }
}
```

### Define UpdateCameraClamp()

`UpdateCameraClamp()` runs each frame during a wall run to keep the player's camera yaw within a defined offset of the wall run direction. Without this constraint, the player could freely rotate their camera away from the wall while wall running.

To implement `UpdateCameraClamp()`, follow these steps:

1. In the header file, declare `UpdateCameraClamp()` in the protected section. The function takes `DeltaSeconds` and the Mover Component as arguments.
2. In the `public` section, declare the following member variables:
3. In the `.cpp` file, start `UpdateCameraClamp()`’s implementation with an if statement that retrieves the `APlayerController` from the owning Pawn. The rest of the function runs only if the cast succeeds.
4. Inside the `if` statement, get the current control rotation from the player controller.
5. Compute the wall run direction by taking the cross product of `WallNormal` and the world up vector, then normalize the result.
6. If the dot product of `WallRunDir` with the Actor's forward vector is negative, flip `WallRunDir` so it always points in the direction the character is running.
7. After the dot product `if` statement, convert `WallRunDir` to a `FRotator`.
8. Calculate the normalized yaw difference between the current control rotation and the wall run direction.
9. Clamp `YawDelta` to the range [`-MaxYawOffset`, `MaxYawOffset`] degrees:
10. Construct `TargetRotation` from the wall run direction's yaw plus the clamped offset. Preserve the camera's current pitch and roll.
11. At the end of the outer `if` statement, interpolate the control rotation toward `TargetRotation` and apply the rotation to the player controller.

Your finished `UpdateCameraClamp()` function should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunMovementMode::UpdateCameraClamp(float DeltaSeconds, UMoverComponent* MoverComp)\n{\n\t// Only proceed if the owning Pawn has a player controller\n\tif (APlayerController* PlayerController = Cast&lt;APlayerController&gt;(Cast&lt;APawn&gt;(MoverComp-&gt;GetOwner())-&gt;GetController()))\n\t{\n\t\tFRotator ControlRot = PlayerController-&gt;GetControlRotation();\n\t\t\n\t\t// Direction along the wall surface (perpendicular to the wall normal, in the horizontal plane)\n\t\tFVector WallRunDir = FVector::CrossProduct(WallNormal, FVector::UpVector);\n\t\tWallRunDir.Normalize();\n",
  "lines_of_code": 32,
  "id": 198959,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NTksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--a87a0c0e119ca2592613ce073b4b5c88151d366536ffa7955e63d0bb56591ea0",
  "settings": {
    "is_hidden": false
  }
}
```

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

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunMovementMode::SimulationTick_Implementation(const FSimulationTickParams&amp; Params, FMoverTickEndData&amp; OutputState)\n{\n\t/*\n\t// --- Standard Movement Mode Setup Code STARTS ---\n\t*/\nUMoverComponent* MoverComp = GetMoverComponent();\n\tconst FMoverTickStartData&amp; StartState = Params.StartState;\n\tUSceneComponent* UpdatedComponent = Params.MovingComps.UpdatedComponent.Get();\n\tUPrimitiveComponent* UpdatedPrimitive = Params.MovingComps.UpdatedPrimitive.Get();\n\tFProposedMove ProposedMove = Params.ProposedMove;\n",
  "lines_of_code": 65,
  "id": 198960,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NjAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--8a3d80820d3408a923c0614960544ba529e6d87a5b399cbecf988b662e3d3709",
  "settings": {
    "is_hidden": false
  }
}
```

#### Initialize Wall Running

Call `InitializeWallRun()` if the wall run movement hasn’t been initialized yet.

To check for a valid wall hit location and initialize a new wall run, follow these steps:

1. After the standard movement setup code, add an if statement that checks if `FindWall()` has run and set `HitLocation` to non-zero value. This prevents the wall run logic from executing before a wall has been detected.
2. Inside the `if` statement, check that this is the first frame of the wall run (`bIsLocationInitialized` is false). If so, call `InitializeWallRun()` to set up the starting position and state.

#### Move Player Along the Wall

Move the player and then call `FindWall()` to get the wall location and normal at the player’s new location. You’ll use this updated wall information to perform checks to detect if the movement should end.

To move the player and update `FindWall()` data, follow these steps:

1. After the inner `if` statement, call `ApplyMovementAlongWall()` to move the character along the wall this frame.
2. Before updating the `FindWall()` check from the player’s new location, check that `WallRunComponent` has a value.
3. In the `if` statement, declare two vectors for `FindWall` to save the new wall information to, then call `FindWall()`.

#### End the Wall Run

Use the wall information in the player’s new location to check for and process a wall jump, update the rest of the wall data, and detect sharp turns.

To check for conditions that end the wall run, follow these steps:

1. In the `if (WallRunComponent)` statement, call `ProcessWallJump()`. If it returns `true`, return out of `SimulationTick` early. A wall jump has been applied and the Movement Mode is transitioning to `Falling`.
2. If `FindWall()` returned `false`, queue the `Falling` movement mode and `return`.
3. To check for sharp turns in the player’s new location, you need to update the rest of the wall data first. You’ll use the updated wall data for calculations during the next frame. If the wall is still present, update stored wall data for the next frame.
4. After the `if (bFoundWall)` statement, call `DetectSharpTurnBreak()`. If it returns `true`, the wall run has ended and `DetectSharpTurnBreak()` queued the Falling Movement Mode.

#### Update the Player Camera

Near the end of `SimulationTick`, after the `if (DetectSharpTurnBreak(MoverComp))` statement, you know the player is continuing the wall run movement, so call `UpdateCameraClamp()` to constrain the camera yaw to the wall run direction.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Only run wall run logic if a valid wall hit has been registered\nif (HitLocation != FVector(0, 0, 0))\n{\n\t// First frame of wall run — set up starting position and state\n\tif (!bIsLocationInitialized)\n\t{\n\t\tInitializeWallRun(DeltaSeconds, MoverComp);\n\t}\n\t// Move the character along the wall surface\n\tApplyMovementAlongWall(DeltaSeconds, MoverComp, UpdatedComponent, OutputSyncState);\n",
  "lines_of_code": 56,
  "id": 198969,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NjksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--2c68b8def09dafaea3e2998bca3928edc8ba1d27e93abf207c3c2589c15e7568",
  "settings": {
    "is_hidden": false
  }
}
```

The full `SimulationTick` function should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Runs every tick to orchestrate wall run movement — calls all other functions in this module in sequence\nvoid UWallRunMovementMode::SimulationTick_Implementation(const FSimulationTickParams&amp; Params, FMoverTickEndData&amp; OutputState)\n{\n\t/*\n\t// --- Standard Movement Mode Setup Code STARTS ---\n\t*/\n\tUMoverComponent* MoverComp = GetMoverComponent();\n\tconst FMoverTickStartData&amp; StartState = Params.StartState;\n\tUSceneComponent* UpdatedComponent = Params.MovingComps.UpdatedComponent.Get();\n\tUPrimitiveComponent* UpdatedPrimitive = Params.MovingComps.UpdatedPrimitive.Get();\n",
  "lines_of_code": 106,
  "id": 198970,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NzAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--f6453a45388d9b4c83007e1a85f598069d954db655e20fd46697db2b77a53e0c",
  "settings": {
    "is_hidden": false
  }
}
```

### Define Deactivate()

`Deactivate()` runs when the player character switches out of the Wall Run Movement Mode. It resets `PreviousWallTangent`, the camera rotation, and the variables initialized in `InitializeWallRun`. It also starts a new cooldown timer with `SetCooldown()`.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunMovementMode::Deactivate(const FMoverEventContext&amp; Context, FName NextModeName, const FMoverSimContext&amp; SimContext)\n{\n\tSuper::Deactivate(Context, NextModeName, SimContext);\n\n\tHitLocation = FVector::ZeroVector;\n\tWallNormal = FVector::ZeroVector;\n\tWallTangentVector = FVector::ZeroVector;\n\tPreviousWallTangent = FVector::ZeroVector;\n\tElapsedTime = 0.f;\n\tbIsLocationInitialized = false;\n",
  "lines_of_code": 20,
  "id": 198971,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NzEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--d7109c5a3fa21dfd574d3293f0725f1ff5b8d0f0cf0a03e26264da35c72ae53c",
  "settings": {
    "is_hidden": false
  }
}
```

### Define OnRegistered() and OnUnregistered()

Just like in your Grappling Hook Movement Mode, use `OnRegistered()` to set up references when the Movement Mode is connected to the Mover system and use `OnUnRegistered()` for unbinding events and clearing external references when the Movement Mode is removed from the system.

`OnRegistered()` initializes the `CommonLegacySettings`, the Mover Component reference, the `WallRunActorComponent` reference, and the player’s camera component reference.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunMovementMode::OnRegistered(const FName ModeName, const FMoverSimContext&amp; SimContext)\n{\n\tSuper::OnRegistered(ModeName, SimContext);\n\n\tCommonLegacySettings = GetMoverComponent()-&gt;FindSharedSettings&lt;UCommonLegacyMovementSettings&gt;();\n\tensureMsgf(CommonLegacySettings, TEXT(&quot;Failed to find instance of CommonLegacyMovementSettings on %s. Movement may not function properly.&quot;), *GetPathNameSafe(this));\n\tUMoverComponent* MoverComp = GetMoverComponent();\n\tWallRunComponent = MoverComp-&gt;GetOwner()-&gt;FindComponentByClass&lt;UWallRunActorComponent&gt;();\n\tCamera = MoverComp-&gt;GetOwner()-&gt;FindComponentByClass&lt;UCameraComponent&gt;();\n}\n",
  "lines_of_code": 10,
  "id": 198972,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NzIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--16134f158b73860e3b883e4934ef24434156c2afc7b0cb35554ea1509d1045de",
  "settings": {
    "is_hidden": false
  }
}
```

`OnUnregistered()` resets the `CommonLegacySettings` to a null pointer and calls the parent function.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void UWallRunMovementMode::OnUnregistered(const FMoverSimContext&amp; SimContext)\n{\n\tCommonLegacySettings = nullptr;\n\tSuper::OnUnregistered(SimContext);\n}\n",
  "lines_of_code": 5,
  "id": 198973,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NzMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--8049a8f40e7387e98e1d7a1d18b69716faa330f7061ffcd09187605b4a55566b",
  "settings": {
    "is_hidden": false
  }
}
```

### Complete Code

The finished `WallRunMovementMode.h` file should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;MovementMode.h&quot;\n#include &quot;Camera/CameraComponent.h&quot;\n#include &quot;WallRunActorComponent.h&quot;\n#include &quot;WallRunMovementMode.generated.h&quot;\n\n",
  "lines_of_code": 137,
  "id": 198974,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NzQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--95a732b38d7d22d10a64db6fa64c02afd4cd350370c4647978dc871f8123ca6e",
  "settings": {
    "is_hidden": false
  }
}
```

The finished `WallRunMovementMode.cpp` file should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#include &quot;WallRunMovementMode.h&quot;\n#include &quot;GameFramework/Pawn.h&quot;\n#include &quot;Camera/CameraComponent.h&quot;\n#include &quot;MoveLibrary/MovementUtils.h&quot;\n#include &quot;MoveLibrary/FloorQueryUtils.h&quot; \n#include &quot;MoverComponent.h&quot;\n#include &quot;DefaultMovementSet/Settings/CommonLegacyMovementSettings.h&quot;\n#include &quot;DefaultMovementSet/InstantMovementEffects/BasicInstantMovementEffects.h&quot;\n",
  "lines_of_code": 334,
  "id": 198975,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NzUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--aa540406e3ceec624f8029ba562cfbe38624c836c9c7164e19747357c8d2512c",
  "settings": {
    "is_hidden": false
  }
}
```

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

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When working in node graphs, ensure <b>Context Sensitive</b> is enabled in the node actions list as often as possible so Unreal Engine can automatically add appropriate targets to function nodes for you.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

To queue the Movement Mode, follow these steps:

1. In the Pawn’s **EventGraph** tab, in the **My Blueprint** panel, expand the **EventGraph** list and double-click **Event Tick** to find it in the graph.
2. Drag off the **Parent: Tick** node and add a **Branch** node to test if the player is in the Falling Movement Mode. ![Image](https://dev.epicgames.com/community/api/documentation/image/6af6c0b4-e9c8-4593-96ed-d25cad0aa64c)
3. Add the falling condition: For the **Branch** node’s **Condition** pin, connect an **Is Falling (ExtendedCharacterMoverComponent)** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/7a3e1aba-b646-44ef-8138-b50ebd921f26)
4. Drag off the **Branch** node’s **True** pin and add a second **Branch** node. This **Branch** node will test if a wall is in range and the character is moving at an appropriate velocity to start wall running.
5. Add the Find Wall condition: Below the second **Branch** node, add a **Find Wall (WallRunActor)** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/7c1a116e-6de1-4c59-af22-c7fd4549d1dd)
6. Add the player speed condition: In the **Variables** list, create a new **float** variable named `WallRunSpeedThreshold`. Compile the Blueprint and enter `750` as its default value. Below the **FindWall** node, right-click to add a new node, search for `get velocity mover`, and add a **Get Velocity (ExtendedCharacterMoverComponent)** node. You only need the player’s horizontal speed, so isolate the X and Y values from the velocity result. In the **Get Velocity** node, right click the **Return Value** pin and select **Split Struct Pin**. Connect the **Return Value X** and **Return Value Y** pins to a new **Make Vector** node. Drag off the **Make Vector** node’s **Return Value** pin, add a **Vector Length** node, and then check if its **Return Value** is greater or equal to **WallRunSpeedThreshold**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ae671a57-801c-481e-a41d-fe0cfdd1ddd0)
7. Connect the **Find Wall** node’s **Return Value** and player speed condition with an **And** boolean node, and then connect the **And** node to the second **Branch** node’s **Condition** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/5590abbc-279d-4fa9-ae6f-efe258ae2c3d)
8. In the **Variables** list, create two new **Vector** variables: `OutWallLocation` `OutWallNormal` You’ll use these variables to store the vectors that `FindWall()` calculated and then pass these values to the WallRun Movement Mode when queueing it.
9. From the second **Branch** node’s **True** pin, connect a **Set OutWallLocation** node, then connect a **Set OutWallNormal** node. Connect the **Find Wall** function node’s outputs to the respective **Set** nodes to save these values for later. ![Image](https://dev.epicgames.com/community/api/documentation/image/3ee569c5-56f0-4c75-8a1e-1343bea47fb5)
10. After the second **Set** node, add a **Queue Next Movement Mode (ExtendedCharacterMoverComponent)**. Enter `WallRun` as the **Desired Mode Name**. ![Image](https://dev.epicgames.com/community/api/documentation/image/8430fe1a-6cd5-40a1-8600-5363fd0ca213)
11. Add a comment to group these nodes together.
12. Save and compile the Blueprint.

Your final EventTick logic should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "blueprint",
  "title": "",
  "code_preview": "Begin Object Class=/Script/BlueprintGraph.K2Node_Event Name=&quot;K2Node_Event_2&quot; ExportPath=&quot;/Script/BlueprintGraph.K2Node_Event&#39;/Game/Parkour/Blueprints/BP_ParkourPawn.BP_ParkourPawn:EventGraph.K2Node_Event_2&#39;&quot;\n   EventReference=(MemberParent=&quot;/Script/CoreUObject.Class&#39;/Script/Engine.Actor&#39;&quot;,MemberName=&quot;ReceiveTick&quot;)\n   bOverrideFunction=True\n   NodePosY=128\n   bCommentBubblePinned=True\n   NodeGuid=E50AC0C94441D68999A36E8638944ED1\n   CustomProperties Pin (PinId=94F81A914EBEF3C74B640BBD3E86BB7E,PinName=&quot;OutputDelegate&quot;,Direction=&quot;EGPD_Output&quot;,PinType.PinCategory=&quot;delegate&quot;,PinType.PinSubCategory=&quot;&quot;,PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent=&quot;/Script/CoreUObject.Class&#39;/Script/Engine.Actor&#39;&quot;,MemberName=&quot;ReceiveTick&quot;),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)\n   CustomProperties Pin (PinId=71498E6D4EE655068D98DDBF391D9B75,PinName=&quot;then&quot;,Direction=&quot;EGPD_Output&quot;,PinType.PinCategory=&quot;exec&quot;,PinType.PinSubCategory=&quot;&quot;,PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallParentFunction_2 3196EF3A4CC9384F567CB4A1DA099550,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)\n   CustomProperties Pin (PinId=C6C0CD2E415C549BF419A7A63359EC90,PinName=&quot;DeltaSeconds&quot;,PinToolTip=&quot;Delta Seconds\\nFloat (single-precision)&quot;,Direction=&quot;EGPD_Output&quot;,PinType.PinCategory=&quot;real&quot;,PinType.PinSubCategory=&quot;float&quot;,PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultValue=&quot;0.0&quot;,AutogeneratedDefaultValue=&quot;0.0&quot;,LinkedTo=(K2Node_CallParentFunction_2 775A11C9427BC4342A34E097AD5F75D3,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)\nEnd Object\n",
  "lines_of_code": 200,
  "id": 199842,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTk4NDIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--889690209366b3635f6d7c2a3a83657c0b6075b7b65fcd48c4b625e006bca922",
  "settings": {
    "is_hidden": false
  }
}
```

### Check for Double Jump While Wall Running

Your character includes some Blueprint logic that handles jump actions. Every frame, the Blueprint checks for jump input and if the player has pressed jump while being on the ground, it triggers a Double Jump event that creates a multi-jump move. When you created the Wall Running Movement mode, you added the `Mover_IsOnGround` tag so the conditions for jumping will be true even when wall running. You’ll modify the existing jump-handling logic to check if the player is in the Wall Run Movement Mode and call `SetWallJump()` if they are.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You implemented <code class=\"inline-code\">SetWallJump()</code> in the <code class=\"inline-code\">WallRunActorComponent</code> class. This function sets <code class=\"inline-code\">bShouldWallJump</code> to true, starts the wall jump cooldown, and queues <code class=\"inline-code\">ResetWallJump()</code>. Then next tick, <code class=\"inline-code\">ProcessWallJump()</code> in the Movement Mode checks <code class=\"inline-code\">bShouldWallJump</code>. ",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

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
5. After the **Cast To** node, connect a **Set Hit Location** node and a **Set Wall Normal** node.
6. Connect the **Cast To** node’s **As Wall Run Movement Mode** pin to the **Target** pin of both **Set** nodes.
7. In the **My Blueprint** panel, from the **Variables** list, drag **OutWallLocation** onto the **Hit Location** pin and drag **OutWallNormal** onto the **Wall Normal** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/b32980f7-9b67-4453-adc7-f0a9a8936d95)
8. Save and compile your Blueprint.

## Test the Wall Running Movement

Play your game, run toward a wall, and jump at the wall to try running along it. Try to jump while wall running both in a location where the wall run can continue and in a location where jumping ends the wall run. Experiment with building different angles of wall segments to see what angles continue or end a wall run.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For jumping from wall to wall, try positioning parallel walls about three meters apart.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

[Video: V_oVXIHq](https://dev.epicgames.com/community/api/cms/videos/V_oVXIHq/embed.html)

### Adjust Wall Running Behavior

To adjust wall running behavior, select your Pawn’s **ExtendedCharacterMoverComponent** and expand the **Movement Mode > WallRun**  properties. Adjust **Wall Run Speed** and the wall jump velocity values to speed up or slow down the wall run movement.

![Image](https://dev.epicgames.com/community/api/documentation/image/1ac96293-ad9a-4cce-9c11-8c9ca6189a74)

### Mark Walls as Runnable or Not Runnable

When you defined the `FindWall()` function in the Wall Run Actor Component class, you added this check for a `NoWallRun` Actor tag:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// If Actor is tagged NoWallRun, skip it and continue to next loop iteration\nif (HitActor-&gt;ActorHasTag(FName(&quot;NoWallRun&quot;)))\n{\n\tcontinue;\n}\n",
  "lines_of_code": 5,
  "id": 198976,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NzYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--c79a8a5487a244749aa9675b4efe649ee964ce5e3a77b418e594bcb5affb8ead",
  "settings": {
    "is_hidden": false
  }
}
```

To add this Actor tag to a wall Actor in your level and prevent the player from wall running on it, follow these steps:

1. In the level editor, select a wall or other surface in your level.
2. In the **Details** panel, search for `tags`. In the **Actor** section, next to the **Tags** list, click **+** to add a new Actor tag.
3. Enter `NoWallRun` as the tag’s name. ![Image](https://dev.epicgames.com/community/api/documentation/image/3fa1042a-6ac6-406b-89ea-0cf0dfd8d7b9)

However, it’s best to design this Actor tag check so that you have to add tags to as few Actors as possible. Depending on what portion of your level should be wall runnable, you can negate the if statement and change the tag name to make this Actor tag check more convenient for your project.

For example, to make Actors opt in to being wall runnable instead of opting out, change the Actor tag check in your code to this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// If Actor does not have &quot;WallRunnable&quot; tag, skip it and continue to next loop iteration\nif (!HitActor-&gt;ActorHasTag(FName(&quot;WallRunnable&quot;)))\n{\n\tcontinue;\n}\n",
  "lines_of_code": 5,
  "id": 198977,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTg5NzcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOSswMDowMCJ9--958e8a969e37b6026c5a716290d27fa9317ff16fc7597ce6e872f8e02da7a1e9",
  "settings": {
    "is_hidden": false
  }
}
```

In this case, you’d add the `WallRunnable` tag to valid walls in your level instead of restricting walls with the `NoWallRun` tag.

## Next Up

Your Pawn character now has all their movement behaviors! To round out your game, you’ll add checkpoints and a respawn mechanic, and then build your parkour obstacle course.

- [Related Document](en-us/unreal-engine/parkour-05-course-progress-with-checkpoints.md)
