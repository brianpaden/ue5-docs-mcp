# Tour of Lyra

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/tour-of-lyra-in-unreal-engine

> Application Version: 5.8

Reference page of Lyra in Unreal Engine

## A Tour Of Lyra

When launching Lyra, you will be greeted with the main menu.

![main-menu](https://dev.epicgames.com/community/api/documentation/image/6a057c0d-a307-44ec-91be-6f01e00fb2b6)

| Main Menu Option | Description |
| --- | --- |
| **Play Game** | Launches the **Play Menu** of Lyra that contains the options to **Quickplay**, **Start a Game**, and **Browse**. |
| **Options** | For Game Languages, Video and Audio Settings, Key bindings and inputs, and Accessibility options. |
| **Credits** | Contains an example of a game Credits UI template. |
| **Quit Lyra** | Exits the game. |

## Lyra Main Play Menu

When you click Play Game from the initial main menu, the Main Play Menu is displayed.

![main-game-select](https://dev.epicgames.com/community/api/documentation/image/42a669ff-1373-4811-8144-4dca41c41b4d)

### QuickPlay

The **QuickPlay** menu joins an existing session of any game type or starts a new online game that others can join.

### Start a Game

**Start a Game** creates a new session of any type with other players or bots. Online or local is available.
When choosing to start a game, you will have the opportunity to select your game mode from the available options.

| Game Mode | Description |
| --- | --- |
| **Control** | Secure the control points along with your teammates to increase your score and win. |
| **Elimination** | Find and eliminate enough enemies to win in this classic head-to-head team match. |
| **Exploder** | Destroy blocks, collect power-ups, and avoid getting exploded in this top-down party game. |

![map-select](https://dev.epicgames.com/community/api/documentation/image/e022eaa5-f3b3-49ea-ac25-0d76fcb72dff)

### Browse

The **Browse** menu searches for an active game session online and on your local network.

![browse-menu](https://dev.epicgames.com/community/api/documentation/image/f50eb442-3778-42c1-917a-33c4ccd20f51)

## Options

The options menu contains settings for Game Languages, Video and Audio Settings, Key bindings and inputs, and Accessibility options.

### Menu Options

#### Display

![browse-menu](https://dev.epicgames.com/community/api/documentation/image/bd116380-462f-4da5-911d-90c6a1971412)

| **Window Mode** |   | Provides a template of modes or screen settings to display the game. [INCLUDE:#WindowOptions] |
| --- | --- | --- |
| **Resolution** |   | Controls the number of pixels that are displayed on the dimensions of your screen size. The supported Screen Dimensions include: [INCLUDE:#ResolutionOptions] Depending on your current Window Mode, this will have the following results:[INCLUDE:#ResolutionWindowOptions] |
| **Performance Stats** | Configures the display of performance statistics. |   |
|   | **Client FPS** | Displays the Client Frame Rate. The available display options are: [INCLUDE:#DisplayOptions] |
|   | **Server FPS** | Displays the Server Frame Rate. The available display options are: [INCLUDE:#DisplayOptions] |
|   | **Frame Time** | The total frame time. |
|   | **Idle Time** | The amount of time spent waiting idle for frame pacing. The available display options are: [INCLUDE:#DisplayOptions] |
|   | **CPU Game Time** | The amount of time spent on the main game thread. The available display options are: [INCLUDE:#DisplayOptions] |
|   | **CPU Render Time** | The amount of time spent on the rendering thread. The available display options are: [INCLUDE:#DisplayOptions] |
|   | **CPU RHI Time** | The amount of time spent on the Render Hardware interface thread. The available display options are: [INCLUDE:#DisplayOptions] |
|   | **GPU Render Time** | The amount of time spent on the GPU. The available display options are: [INCLUDE:#DisplayOptions] |
| **Network** |   |   |
|   | **Ping** | The round trip latency of your connection to the server. The available display options are:[INCLUDE:#DisplayOptions] |
|   | **Incoming Packet Loss** | The percentage of incoming packages lost. The available display options are:[INCLUDE:#DisplayOptions] |
|   | **Outgoing Packet Loss** | The percentage of outgoing packages lost. The available display options are:[INCLUDE:#DisplayOptions] |
|   | **Incoming Packet Rate** | Rate of Incoming packets(per second)The available display options are:[INCLUDE:#DisplayOptions] |
|   | **Outgoing Packet Rate** | Rate of outgoing packets(per second)The available display options are:[INCLUDE:#DisplayOptions] |
|   | **Incoming Packet Size** | The average size (in bytes) of packets received in the last second The available display options are: [INCLUDE:#DisplayOptions] |
|   | **Outgoing Packet Size** | The average size (in bytes) of packets sent in the last second The available display options are: [INCLUDE:#DisplayOptions] |

#### Graphics

![graphics-menu](https://dev.epicgames.com/community/api/documentation/image/9c1d1a11-4646-4ae5-ace5-3d48a3d1d444)

| **Color Blind Mode** | Toggles the display to render in Color Blind Mode from the following options: [INCLUDE:#ColorBlindOptions] Unreal Engine will display the following images to assist you in finding your preferred color correction. |
| --- | --- |
| **Color Blind Strength** | Uses the provided images to test out the varying strengths of color correction within a range between 0-10. |
| **Brightness** | Adjusts the brightness between a value of 0 and 100%. |

#### Graphics Quality

![graphics-quality](https://dev.epicgames.com/community/api/documentation/image/45654d79-a671-4cc8-8adc-596444fc4a28)

| **Auto-Set Quality** | Auto-Set Quality automatically configures the Graphics Quality options based on the benchmark of your hardware. |
| --- | --- |
| **Quality Presets** | Quality Presets provide you with the following adjustable video quality options: [INCLUDE:#QualityOptions] |
| **3D Resolution** | 3D Resolution determines the resolution of objects that are rendered in the game, this is controlled from a slider with a range between 0-100%. [REGION:note]3D Resolution will not affect the resolution of the Main Menu UI. [/REGION]. |
| **View Distance** | View Distance determines how far away objects are culled for performance. The following options are available: [INCLUDE:#QualityOptionsAlt1] |
| **Shadows** | Shadows determine the resolution and view distance of dynamic shadows. Shadows improve visual quality and depth perception, however, may decrease performance. The following options are available: [INCLUDE:#QualityOptionsAlt] |
| **Anti-Aliasing** | Anti-Aliasing reduces jagged artifacts along geometry edges. Increasing this setting will make edges look smoother, however, it may decrease performance. The following options are available: [INCLUDE:#QualityOptionsAlt] |
| **Textures** | Textures determine the resolution quality of textures in the game. Increasing this setting will make objects more detailed, however, it may reduce performance. The following options are available: [INCLUDE:#QualityOptions] |
| **Effects** | Effects determine the quality of visual effects and lighting in the game. Increasing this setting increases the quality of visual effects, however, it may reduce performance. The following options are available: [INCLUDE:#QualityOptions] |
| **Global Illumination** | Global Illumination controls the quality of dynamically calculated indirect lighting bounces, Sky Shadowing, and Ambient Occlusion. Setting this to High or above will use accurate ray-tracing methods to solve lighting, however, may result in a decrease in performance. The following options are available: [INCLUDE:#QualityOptions] |
| **Reflections** | Reflections determine the resolution and accuracy of reflections. Setting this too high or above will use accurate ray-tracing methods to solve reflections, however, may result in a decrease in performance. The following options are available: [INCLUDE:#QualityOptions] |
| **Post Processing** | Post Processing Includes Motion Blur, Depth of Field, and Bloom. Increasing this setting will improve the quality of post-process effects, however, may result in a decrease in performance. The following Post Processing menu options are available: [INCLUDE:#QualityOptions] |

#### Advanced Graphics

![advanced-graphics](https://dev.epicgames.com/community/api/documentation/image/4a59e206-94aa-4ddf-b6bf-ad3bdf94924d)

| **Vertical Sync** | Vertical Sync eliminates screen tearing by always rendering and presenting a full frame. Disabling vertical sync can give a higher frame rate and better input response, however, it may result in horizontal screen tearing. Vertical Sync is toggled by the following options: [INCLUDE:#OffOn] |
| --- | --- |
| **Frame Rate Limit**(**On Battery**) | Sets the Frame rate limit when running on battery. Set this lower for a more consistent frame rate or higher for the best experience on faster machines. You may need to disable VSync to reach high frame rates. [INCLUDE:#FPSOptions] |
| **Frame Rate Limit** (**Menu**) | Frame rate limit when in the menu. Set this lower for a more consistent frame rate or higher for the best experience on faster machines. You may need to disable VSync to reach high frame rates. [INCLUDE:#FPSOptions] |
| **Frame Rate Limit** (**Background**) | Frame rate limit when in the background. Set this lower for a more consistent frame rate or higher for the best experience on faster machines. You may need to disable Vsync to reach high frame rates. [INCLUDE:#FPSOptions] |
| **Frame Rate Limit** | Frame rate limit sets the highest frame rate that is allowed. Set this lower for a more consistent frame rate or higher for the best experience on faster machines. You may need to disable Vsync to reach high frame rates. [INCLUDE:#FPSOptions] |

#### Volume

![volume](https://dev.epicgames.com/community/api/documentation/image/430f8039-f18b-4721-ba75-aea8d7f74739)

| **Overall** | Adjusts the overall volume of **Music**, **Sound Effects**, **Dialogue**, and **Voice chat**. This is controlled from a slider with a range between 0-100%. |
| --- | --- |
| **Music** | Adjusts the volume of Music. This is controlled from a slider with a range between 0-100%. |
| **Sound Effects** | Adjusts the volume of Sound Effects. This is controlled from a slider with a range between 0-100%. |
| **Dialogue** | Adjusts the volume of dialogue for game characters and voice-overs. This is controlled from a slider with a range between 0-100%. |
| **Voice Chat** | Adjusts the volume of voice chat. This is controlled from a slider with a range between 0-100%. |

#### Sound

![sound](https://dev.epicgames.com/community/api/documentation/image/6de9035a-3285-4661-8170-87cd49eee57e)

| **Subtitles** | Configures the visual appearance of Subtitles.You can access a full list of sub-settings by clicking **Options**. | Toggles Subtitles **ON** or **OFF**. |
| --- | --- | --- |
|   | **Performance Stats** | Configures the display of performance statistics. |
|   | **Text Size** | Adjusts the size of the subtitle text through the following options: [INCLUDE:#SizeOptions] |
|   | **Text Color** | Choose different colors for the subtitle text. [INCLUDE:#TextColorOptions] |
|   | **Text Border** | Choose different borders for the text. [INCLUDE:#TextBorderOptions] |
|   | **Background Opacity** | Choose a different background or letterboxing for subtitles Clear [INCLUDE:#BackgroundOpacity] |
| **Audio Output Device** | Changes the audio output device for the game audio. The options below will display the audio output devices currently available to your Operating System. \* Default [REGION:note]Changing this setting will not affect voice chat[/REGION] |   |
| **Background Audio** | Turns the game audio on/off when the game is in the background. When on, the game audio will continue to play when the game is minimized, or another window is focused. Available options include: [INCLUDE:#BackgroundAudioOptions] |   |
| **3D Headphones** | Enable binaural audio. Provides 3D audio spatialization, so you can hear the location of sounds more precisely including above, below, and behind you. Recommended for use with stereo headphones only. Available options include: [INCLUDE:#OffOn] |   |
| **High Dynamic Range Audio** | Enables high dynamic range audio. Changes the runtime processing chain to increase the dynamic range of the audio mixdown. Appropriate for theater or more cinematic experiences.Available options include: [INCLUDE:#OffOn] |   |

#### Sensitivity

![sensitivity](https://dev.epicgames.com/community/api/documentation/image/d7250485-3683-454f-aedd-e7292ef2fc86)

| **X-Axis Sensitivity** | Sets the sensitivity of the mouse's **Horizontal**(**x**) axis. With higher settings the camera will move faster when looking left and right with the mouse. |
| --- | --- |
| **Y-Axis Sensitivity** | Sets the sensitivity of the mouse's **Vertical**(**y**) axis. With higher settings the camera will move faster when looking up and down with the mouse. |
| **Targeting Sensitivity** | Sets the modifier for reducing mouse sensitivity when targeting. 100% will have no slow down when targeting.Lower settings will have more slow down when targeting. |
| **Invert Vertical Axis** | Enable the Inversion of the Vertical look axis. Options to toggle are: [INCLUDE:#OffOn] |
| **Invert Horizontal Axis** | Enable the Inversion of the Horizontal look axis. Options to toggle are: [INCLUDE:#OffOn] |

#### Default Keyboard & Mouse

![default-keyboard-mouse](https://dev.epicgames.com/community/api/documentation/image/ba4a5670-76da-4ad6-a212-eb6faeabc47a)

| **Move Forward** | Key Bindings for Move Forward. |
| --- | --- |
| **Move Backwards** | Key Bindings for Move Backward. |
| **Move Left** | Key Bindings for Move Left. |
| **Move Right** | Key Bindings for Move Right. |
| **Fire Weapon** | Key Bindings for Fire Weapon. |
| **Jump** | Key Bindings for Jump. |
| **Crouch** | Key Bindings for Crouch. |
| **Reload Weapon** | Key Bindings for Reload Weapon. |
| **Dash** | Key Bindings for Dash. |
| **Auto-Run** | Key Bindings for Auto-Run |
| **Fire Weapon**(**Auto**) | Key Bindings for Fire Weapon(Auto) |

#### Shooter Keyboard & Mouse

![shooter-keyboard-mouse](https://dev.epicgames.com/community/api/documentation/image/18f6860d-f67a-4163-8418-fcd39ff420ad)

| **Show Scoreboard** | Key Bindings for Show Scoreboard. |
| --- | --- |
| **Aim Down Sight** | Key Bindings for Aim Down Sight. |
| **Throw Grenade** | Key Bindings for Throw Grenade. |
| **Emote** | Key Bindings for Emote. |
| **Quick Slot 1** | Key Bindings for Quick Slot 1. |
| **Quick Slot 2** | Key Bindings for Quick Slot 2. |
| **Quick Slot 3** | Key Bindings for Quick Slot 3. |
| **Melee** | Key Bindings for Melee. |
| **Quickslot Cycle Backward** | Key Bindings for Quickslot Cycle Backward. |
| **Quickslot Cycle Forward** | Key Bindings for Quickslot Cycle Forward |

#### Gamepad

![gamepad-sensitivity](https://dev.epicgames.com/community/api/documentation/image/bfc514fb-467a-48fd-aca0-f5671220e188)

| **Controller Hardware** | Toggles the type of controller you're using. Options to choose include: [INCLUDE:#ControllerOptions] |
| --- | --- |
| **Vibration** | Turns controller vibration on or off. [INCLUDE:#OffOn] |
| **Invert Vertical Axis** | Enables the inversion of the Vertical look axis. [INCLUDE:#OffOn] |
| **Invert Horizontal Axis** | Enables the inversion of the Horizontal look axis. [INCLUDE:#OffOn] |

#### Sensitivity

![sensitivity](https://dev.epicgames.com/community/api/documentation/image/33db2034-e088-422e-b5ee-40c7bc4d0aaa)

| **Look Sensitivity** | How Quickly your view rotates.[INCLUDE:#SensitivityOptions] |
| --- | --- |
| **Aim Sensitivity**(**ADS**) | How quickly your view rotates while aiming down sight(ADS). [INCLUDE:#SensitivityOptions] |

#### Controller Deadzone

![controller-deadzone](https://dev.epicgames.com/community/api/documentation/image/72fcb061-7029-42b7-8a6a-ff54672aa8b1)

| **Left Stick DeadZone** | Increase or decrease the area surrounding the Left stick that we ignore input from. Setting this value too low may result in the character continuing to move even after removing your finger from the stick. |
| --- | --- |
| **Right Stick DeadZone** | Increase or decrease the area surrounding the Right stick that we ignore input from. Setting this value too low may result in the character continuing to move even after removing your finger from the stick. |
