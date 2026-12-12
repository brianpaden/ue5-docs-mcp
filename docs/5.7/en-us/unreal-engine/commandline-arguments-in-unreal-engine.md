# Command-Line Arguments

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/commandline-arguments-in-unreal-engine

> Application Version: 5.8

In Unreal Engine, **Command-line Arguments**, also called **Additional Launch Parameters**, customize how the engine runs on startup. Similar to [console commands](https://dev.epicgames.com/documentation/unreal-engine/console-variables-cplusplus-in-unreal-engine?application_version=5.8), command-line arguments can be an invaluable tool for testing and optimizing your project. These settings range from high-level operations, such as forcing the **Unreal Editor** to run in game mode instead of full-editor mode, to more detailed options, such as choosing a specific map to run within your game at a particular resolution and framerate.

## Pass Command-Line Arguments

There are three common methods to pass command-line arguments to your Unreal Engine project or executable. These methods correspond to different ways of running your project:

- [From the command-line](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8).
- [From the Unreal Editor](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8).
- [From an executable shortcut](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8).

### From the Command-Line

The general syntax for adding command-line arguments to an executable run from the command-line is:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "&lt;EXECUTABLE&gt; [URL_PARAMETERS] [ARGUMENTS]",
  "lines_of_code": 1,
  "id": 235437,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0MzcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--2308811946b3295196ce038208293e6b63bc5e325110c8f21f722c3cd2cc6245",
  "settings": {
    "is_hidden": false
  }
}
```

where:

- `EXECUTABLE` is the name of your executable file. Examples: `UnrealEditor.exe`, `MyGame.exe`
- `URL_PARAMETERS` are any optional [URL parameters](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8). Examples: `MyMap`, `/Game/Maps/BonusMaps/BonusMap.umap?game=MyGameMode`
- `ARGUMENTS` include additional, optional command-line [flags](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8#flags) or [key-value pairs](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8). Examples: `-log`, `-game`, `-windowed`, `-ResX=400 -ResY=620`

For example, the following input runs the `MyGame` project on the `BonusMap` in the `MyGameMode` game mode fullscreen on Windows:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UnrealEditor.exe MyGame.uproject /Game/Maps/BonusMaps/BonusMap.umap?game=MyGameMode -game -fullscreen",
  "lines_of_code": 1,
  "id": 235438,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0MzgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--b6f7f21f22d6c6593579dbdeb3e80a6abffb82b42b91815b7128caaa75c2c939",
  "settings": {
    "is_hidden": false
  }
}
```

### From the Editor

The Unreal Editor supports customizing standalone games with command-line arguments. In the Unreal Editor, command-line arguments are referred to as *additional launch parameters*. Additional launch parameters are only supported for the **Play in Standalone Game** mode. The Unreal Editor also supports command-line arguments passed specifically to a separate, dedicated server for testing multiplayer games. Command-line arguments for a separate server are passed in three different places within the Unreal Editor:

- Server Map Name Override: this is where you can pass map name as a URL parameter.
- Additional Server Game Options: this is where you can pass additional URL parameters.
- Additional Server Launch Parameters: this is where you can pass any other additional command-line flags or key-value pairs.

![Additional Launch Parameters](https://dev.epicgames.com/community/api/documentation/image/c77a99a5-cf3a-4198-9449-bd78c5b1ee8a)

*Customize additional launch parameters within the Unreal Editor in the Editor Preferences.*

#### Game Arguments

To pass command-line arguments to a standalone game launched from within the Unreal Editor, follow these steps:

1. Navigate to **Edit > Editor Preferences**. A new window pops up with a tab titled **Editor Preferences**.
2. On the left-hand side, select **Level Editor > Play**.
3. On the right-hand side, find the section titled **Play in Standalone Game**.
4. In this section, there is a textbox for **Additional Launch Parameters**. Paste your command-line arguments here. These additional parameters are then passed to the standalone game as command-line arguments.

#### Server Arguments

If you have checked **Launch Separate Server** and disabled **Run Under One Process**, you can specify the **Server Map Name Override**, **Additional Server Game Options**, and **Additional Server Launch Parameters**. To pass command-line arguments to a server launched from within the Unreal Editor, follow these steps:

1. Navigate to **Edit > Editor Preferences**. A new window pops up with a tab titled **Editor Preferences**.
2. On the left-hand side, select **Level Editor > Play**.
3. On the right-hand side, find the section titled **Multiplayer Options**.
4. If you have not already done so, do the following from within this section: Enable **Launch Separate Server**. Disable **Run Under One Process**.
5. Navigate to **Multiplayer Options > Server**.
6. In this section, there are three text boxes where you can specify different types of command-line arguments for your dedicated server: **Server Map Name Override**, **Additional Server Game Options**, and **Additional Server Launch Parameters**. Use the **Server Map Name Override** textbox to pass a [map name](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8) as a [URL parameter](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8). Use the **Additional Server Game Options** textbox to pass [additional URL parameters](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8). Use the **Additional Server Launch Parameters** textbox to pass any additional command-line arguments.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Additional server launch parameters are only available if you choose to <strong>Launch Separate Server</strong> and disable <strong>Run Under One Process</strong>. When Run Under One Process is disabled, your clients run slower because each client spawns a separate instance of the Unreal Editor.",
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

### From an Executable Shortcut

To pass command-line arguments to an executable shortcut, follow these steps:

1. Create a shortcut to your executable.
2. Right-click on the shortcut and select **Properties**.
3. Under the **Shortcut** section, add your command-line arguments to the end of the **Target** field.
4. When you run this shortcut, the command-line arguments are passed to the original executable that the shortcut points to.

## Command-Line Arguments on Non-Desktop Platforms

To pass command-line arguments to non-desktop platforms such as consoles, mobile, and extended reality (XR); you can set the command-line by creating or editing a file titled `UECommandLine.txt`. UE automatically reads in command-line arguments from `UECommandLine.txt` upon launch. If this file does not already exist, create the file in your project's root directory and add your command-line arguments.

## Create Your Own Command-Line Arguments

Unreal Engine provides some helpful C++ functions for parsing the command-line. You can create your own command-line arguments by passing your desired flag or key-value pair to the command-line as you would any other command-line argument. To use command-line arguments that you have passed, you need to read them from the command-line within your code. If your project code does not read your custom command-line arguments and parse them, the arguments are ignored.

### Flags

Flags are switches that turn a setting on or off by their presence on the command-line. For example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UnrealEditor.exe MyGame.uproject -game",
  "lines_of_code": 1,
  "id": 235439,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0MzksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--4b4a6684f136d1a296aa5fac53ceb534b9a9482d96d3644e8b226758c1af88ea",
  "settings": {
    "is_hidden": false
  }
}
```

In this example, the `-game` argument is a flag because its presence on the command-line tells the Unreal Editor executable that you want to run `MyGame` in the game mode.

#### Parse Flags

To parse a flag from the command-line, use the `FParse::Param` function.

For example, suppose that you want to pass a boolean flag, `-myflag`, to your executable through the command-line as:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UnrealEditor.exe MyGame.uproject -myflag",
  "lines_of_code": 1,
  "id": 235440,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--aafcae8daa245570577b3d3cf1b0c56f462c3fa5029b7f07b302192272d92dc7",
  "settings": {
    "is_hidden": false
  }
}
```

You can check whether this flag is present with the following code in your project:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "bool bMyFlag = false;\nif (FParse::Param(FCommandLine::Get(), TEXT(&quot;myflag&quot;)))\n{\n\tbMyFlag = true;\n}",
  "lines_of_code": 5,
  "id": 235441,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--b81e471a8379d9700c5ea9abb68e51afcd5dda0979a1f9d8adf3f6e51fe66b59",
  "settings": {
    "is_hidden": false
  }
}
```

If `-myflag` is present on the command-line, the value of `bMyFlag` is `true`. If `-myflag` is not present on the command-line, the value of `bMyFlag` is `false`.

### Key-Value Pairs

Key-value pairs are settings switches that specify a particular value for a switch. In addition to the presence of the switch, a setting must be provided for the switch. For example, in the following example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UnrealEditor.exe MyGame.uproject -game -windowed -ResX=1080 -ResY=1920",
  "lines_of_code": 1,
  "id": 235442,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--8d818212c77b6ede34b4c8388a50505d0a1b3cc65379b8dc69c5396d95626258",
  "settings": {
    "is_hidden": false
  }
}
```

The `-ResX=1080` and `-ResY=1920` arguments are key-value pairs because each switch must be accompanied by a setting. In particular, these key-value pairs instruct the Unreal Editor executable to run at a particular resolution.

#### Parse Key-Value Pairs

To parse a key-value pair, use the `FParse::Value` function.

For example, suppose that you want to pass a key-value pair `-mykey=42`to your executable through the command-line:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UnrealEditor.exe MyGame.uproject -mykey=42",
  "lines_of_code": 1,
  "id": 235443,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--bb6c8907e6e1d6003ab34c92291eab2b3cc0b39c0d64a868fbecf92bc52b4c66",
  "settings": {
    "is_hidden": false
  }
}
```

You can parse this key-value pair with the following code:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 myKeyValue;\nif (FParse::Value(FCommandLine::Get(), TEXT(&quot;mykey=&quot;), myKeyValue))\n{\n\t// if the program enters this &quot;if&quot; statement, mykey was present on the command-line\n\t// myKeyValue now contains the value passed through the command-line\n}",
  "lines_of_code": 6,
  "id": 235444,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--a40307f79d8197d8fd34105ecaacb8e174ba55c6c9d625c9887e389bcad62a57",
  "settings": {
    "is_hidden": false
  }
}
```

If `-mykey=42` is present on the command-line, the value of `myKeyValue` is `42`. If `-mykey=42` is not present on the command-line, the value of `myKeyValue` is not set.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can find more information about what functions are available to interact with the command-line in <code>CommandLine.h</code> located in <code>Engine\\Source\\Runtime\\Core\\Public\\Misc</code>.",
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

## Customize Engine Configuration from the Command-Line

Engine configuration is normally set in engine configuration `.ini` files. You can also customize engine configuration from the command-line. See the [Configuration Files](https://dev.epicgames.com/documentation/unreal-engine/configuration-files-in-unreal-engine?application_version=5.8) documentation for more information.

## Customize Console Commands from the Command-Line

Console commands are normally executed from the console in the Unreal Editor. You can also customize console commands from the command-line. See the [Console Variables](https://dev.epicgames.com/documentation/unreal-engine/console-variables-cplusplus-in-unreal-engine?application_version=5.8) documentation for more information.

## Command-Line Arguments Reference

### URL Parameters

URL parameters force your game to load a specific map upon startup. URL parameters are optional, but if you do provide them, they must immediately follow the executable name or any mode flag if one is present.

URL parameters consist of two parts:

- A [map name](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8) or [server IP address](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8).
- A series of optional [additional parameters](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8).

#### Map Name

A map name can refer to any map located within the Maps directory. You can optionally include the `.umap` file extension. To load a map not found in the Maps directory, you must use an absolute path or a path relative to the maps directory. In this case, the `.umap` file extension is required.

#### Server IP Address

You can use a server IP address as a URL parameter to connect a game client to a dedicated server.

#### Additional Parameters

You can specify additional parameter options by appending them to the map name or the server IP address. Each option is prefaced by a ? (question mark) and set with = (equality or assignment). Prepending an option with - (dash) removes that option from the cached URL options.

#### Examples

##### Open Game with Map Located in Maps Directory

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MyGame.exe MyMap",
  "lines_of_code": 1,
  "id": 235445,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--e4e16fac56373301764e7d6325f62f03c09509a34ac967313f1c8d041aa79044",
  "settings": {
    "is_hidden": false
  }
}
```

##### Open Game with Map Located Outside Maps Directory

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MyGame.exe /Game/Maps/BonusMaps/BonusMap.umap",
  "lines_of_code": 1,
  "id": 235446,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--d2ed2e48de43585e69defc6c435161a7f4780894ad3d26db41ab7b2e7b0c0ff4",
  "settings": {
    "is_hidden": false
  }
}
```

##### Open Game in Unreal Editor with Map Located Outside Maps Directory

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UnrealEditor.exe MyGame.uproject /Game/Maps/BonusMaps/BonusMap.umap?game=MyGameMode -game",
  "lines_of_code": 1,
  "id": 235447,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--28bd2253aae1ab1f18f628da864d7921ba5c89b79492417f09e7429b5c235b90",
  "settings": {
    "is_hidden": false
  }
}
```

##### Connect a Game Client to a Dedicated Server

Supposing that you have a project, `MyGame`, that you want to run a server with the map `BonusMap.umap` located in `/Game/Maps/BonusMaps/`

You can run your dedicated server and connect your client locally as:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UnrealEditor.exe MyGame.uproject /Game/Maps/BonusMaps/BonusMap.umap -server -port=7777 -log\nUnrealEditor.exe MyGame.uproject 127.0.0.1:7777 -game -log",
  "lines_of_code": 2,
  "id": 235448,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--21ee225ccbae4a37719db532c828348c7933297e1fce4d5621b9dadf4429607a",
  "settings": {
    "is_hidden": false
  }
}
```

The arguments in this example are:

- Server `MyGame.uproject`: Run the `MyGame` project. `/Game/Maps/BonusMaps/BonusMap.umap`: Open the `BonusMap` in your game. This is a [URL parameter](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8). `-server`: Run the editor as a dedicated server. `-port=7777`: Use port `7777` to listen for client connections. This is the default port for servers in Unreal Engine. `-log`: Display the server log so that you can monitor server activity.
- Game Client `MyGame.uproject`: Run the `MyGame` project. `127.0.0.1:7777`: Connect to IP address `127.0.0.1` on port `7777`. This is a [server IP address](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8). `-game`: Run the editor as a game client. `-log`: Display the game client log so that you can monitor client activity.

### Flags and Key-Value Pairs

This section provides a reference of useful command-line arguments available to use when running Unreal Engine using any of the methods outlined in the section about how to [pass command-line arguments](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8).

#### Read Command-Line Arguments from a File

You might need to use a very large number of command-line arguments or need to reuse the same set of arguments often. You can store your command-line arguments in a text file and pass this file in the command-line for convenience. This is also useful if you find yourself hitting the Windows command-line length limit during testing.

The syntax for passing a text file containing command-line arguments is:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "&lt;EXECUTABLE&gt; -CmdLineFile=ABSOLUTE\\PATH\\TO\\FILE.txt",
  "lines_of_code": 1,
  "id": 235449,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NDksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--ddca2f57206690136cc1c04010912bb3bebb26130b41fcbc0be3ab5fb943a705",
  "settings": {
    "is_hidden": false
  }
}
```

##### Example

If you have a file named `MyCmdLineArgs.txt` saved in the directory `D:\UnrealEngine` and you want to pass it to the `UnrealEditor.exe`, you can do so with the following command:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UnrealEditor.exe -CmdLineFile=D:\\UnrealEngine\\MyCmdLineArgs.txt",
  "lines_of_code": 1,
  "id": 235450,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzU0NTAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--8f6107e75474e140c50e31fed54505544484e5605a2e63f06acdb00655cacc29",
  "settings": {
    "is_hidden": false
  }
}
```

### List of Available Command-Line Arguments

For a list of all available command-line arguments, see the [Command-Line Arguments Reference](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-command-line-arguments-reference?application_version=5.8).

%programming-and-scripting/unreal-architecture/CommandLineArguments/reference:topic%
