# Logging in Unreal

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/logging-in-unreal-engine

> Application Version: 5.8

When debugging, logs are an invaluable tool that provide detailed information on what logic your code is executing. You can inspect data values passed between functions, and report potential issues.

- Logging in Unreal provides several ways to keep an ordered record of events, function calls, and values of variables at any particular moment during runtime.
- You can observe your logs in the Unreal Editor by navigating to **Window** > **Output Log**. ![Output log window](https://dev.epicgames.com/community/api/documentation/image/41cffe20-6fbc-4f7f-8390-3d9f907bf7f8)

- Logs are saved in a `.txt` file in your project's `Saved/Logs` directory

## UE\_LOG

**UE\_LOG** is a macro that logs a formatted message into the log file.

For example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UE_LOG(LogTemp, Warning, TEXT(&quot;Hello World&quot;));",
  "lines_of_code": 1,
  "id": 167910,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjc5MTAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNTowNSswMDowMCJ9--b97aa93cf1b41ea4afa516b7e080c125eb1b0779a3092b16324673fcac9c48a2",
  "settings": {
    "is_hidden": false
  }
}
```

- The first input parameter `LogTemp` is the Category Name as provided to the `DEFINE_LOG_CATEGORY` macro. You can find these categories in the engine located in `CoreGlobals.h`. To create your own custom logging categories, see the [Define your own log category](https://dev.epicgames.com/documentation/unreal-engine/logging-in-unreal-engine?application_version=5.8#define-your-own-log-category) section.
- The second input parameter `Warning` is a Verbosity level that is used to print a warning to the console and the log file. You can set varying verbosity levels to allow line breaks in a given log or set the log text color. See the [Log Verbosity](https://dev.epicgames.com/documentation/unreal-engine/logging-in-unreal-engine?application_version=5.8#log-verbosity) section for additional details.
- The third input parameter `Text` is the format of the string literal in the style of the C language library function printf.

### Log Verbosity

**ELogVerbosity** is an enum that defines the verbosity levels of the logging system. It defines additional non-verbosity levels that allow breaking on a given log line or setting the color of the log text.

| Enum | Description |
| --- | --- |
| Fatal | Always prints a fatal error to the console and log file, then crashes even if logging is disabled. |
| Error | Prints an error to the console and log file. Commandlets and the editor collect and report errors. Error messages result in a commandlet failure. |
| Warning | Prints a warning to the console and log file. Commandlets and the editor collect and report warnings. |
| Display | Prints a message to the console and log file. |
| Log | Prints a message to the log file, however, it does not print to the console. |
| Verbose | Prints a verbose message to a log file if Verbose logging is enabled for the given category. This is usually used for detailed logging. |
| VeryVerbose | Prints a verbose message to a log file. If VeryVerbose logging is enabled, then this is used for detailed logging that would otherwise spam output. Below are some sample Log masks and special Enum values: |

### Command Line Argument

It's possible to change the verbosity of different log categories from the command line using `-LogCmds=`

For example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "-LogCmds=&quot;LogDerivedDataCache Verbose&quot;",
  "lines_of_code": 1,
  "id": 167912,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjc5MTIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNTowNSswMDowMCJ9--a2ab39d3777281fba7d1e6b9fa8fda70420ad484ea118084f0d0156bfe72af7a",
  "settings": {
    "is_hidden": false
  }
}
```

This command lets you specify multiple categories, including an "all" category that toggles every log category to a specific verbosity level.

### Console Command

You can also change the verbosity using a console command, using the following syntax.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "console_output",
  "title": "",
  "code_preview": "log LogDerivedDataCache verbose",
  "lines_of_code": 1,
  "id": 167925,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjc5MjUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNTowNSswMDowMCJ9--12a1b45cc16d14a7a7aaea7e048ad28f532dac48d975b068565e45f274a5fcb4",
  "settings": {
    "is_hidden": false
  }
}
```

### Logging Fundamental Data Types

The table below provides some syntax formatting examples on how to log a particular data type.

| Data Type | Example |
| --- | --- |
| `FString` |   |
| `Bool` |   |
| `Integer` |   |
| `Float` |   |
| `FVector` |   |
| `Multiple Specifiers` |   |

### Define Your Own Log Category

You can define your own log category and use it in your C++ code example. This might be beneficial if your examples include multiple files or frameworks that require distinct categorization.
In the relevant header file, add the following just below the include directives:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "DECLARE_LOG_CATEGORY_EXTERN(&lt;LOG_CATEGORY&gt;, &lt;VERBOSITY_LEVEL&gt;, All);",
  "lines_of_code": 1,
  "id": 167919,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjc5MTksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNTowNSswMDowMCJ9--e36f7cd937b53d9c77c3eefb2c4b8c05b822aa5711af1d6df4263d683a3631d4",
  "settings": {
    "is_hidden": false
  }
}
```

where `<LOG_CATEGORY>` is your custom log category string and <VERSBOSITY\_LEVEL> is one of the following table values:

**Log verbosity levels**

| Verbosity Level | Printed in Console | Printed in Editor Log | Text Color | Additional Information |
| --- | --- | --- | --- | --- |
| Fatal | Y | NA | NA | Crashes session. |
| Error | Y | Y | Red | NA |
| Warning | Y | Y | Yellow | NA |
| Display | Y | Y | Grey | NA |
| Log | N | Y | Grey | NA |
| Verbose | N | N | NA | NA |
| VeryVerbose | N | N | NA | Can use Log masks and special Enum values to set the text color. |

In the relevant C++ file, add the following just below the include directives:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "DEFINE_LOG_CATEGORY(&lt;LOG_CATEGORY&gt;);",
  "lines_of_code": 1,
  "id": 167920,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjc5MjAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNTowNSswMDowMCJ9--bef7fc12979b1902de881323ba7a949995b7b8505136ca52392f7e1a474a0d6f",
  "settings": {
    "is_hidden": false
  }
}
```

Now you can use this category in your C++ file code as:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UE_LOG(&lt;LOG_CATEGORY&gt;, &lt;VERBOSITY_LEVEL&gt;, TEXT(&quot;My log string.&quot;));",
  "lines_of_code": 1,
  "id": 167921,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjc5MjEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNTowNSswMDowMCJ9--df8c5cddf1850feea0fca4a56bd33b6b05ea1a1e3de9db017d6b61904395058d",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can implement your own output by deriving from <code>FOutputDevice</code>.",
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

## UE\_LOGFMT

**UE\_LOGFMT** records a structured log event that supports **Positional** or **Named** parameters but can not mix both styles. To use this macro you, need to include the `Logging/StructuredLog.h` library declaration.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <code>UE_LOGFMT</code> macro was introduced in Unreal Engine 5.2. Check that your current Engine version is up to date.",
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

| Parameter Name | Description |
| --- | --- |
| Positional | When using positional parameters, the field values must exactly match the field referenced by format. For example: |
| Named | When using Named parameters, the field values must contain every field reference by format. The order is irrelevant and extra fields are permitted. For example: Field names must match the "[A-Za-z0-9\_]+" format and must be unique within this log event. Field values are serialized using SerializeForLog or the operator `<<(FCbWriter&, FieldType)`. **CategoryName**: Name of a log category declared by DECLARE\_LOG\_CATEGORY\_\*. **Verbosity**: Name of a log verbosity level from `ELogVerbosity`. **Format**: Formats the string in the style of `FLogTemplate`. **Fields[0-16]**: Zero to sixteen fields or field values. |

### On-screen debug messages

Another useful method of communicating information is through on-screen debug messages. You can add an on-screen debug message with the following code:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "if (GEngine)\n{\n    GEngine-&gt;AddOnScreenDebugMessage(-1, 5.f, FColor::White, TEXT(&quot;This is an Example on-screen debug message.&quot;));\n}",
  "lines_of_code": 4,
  "id": 167924,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNjc5MjQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNTowNSswMDowMCJ9--dcb2fb00a15b05683cfd5f1fdaa0aec2c531bbd4b0af14e86192ff0477685530",
  "settings": {
    "is_hidden": false
  }
}
```

- The first input parameter *key* takes a unique integer key to prevent the same message from being added multiple times.
- The second input parameter *TimeToDisplay* takes a float for how many seconds to display the message before it fades away.
- The third input parameter *DisplayColor* takes a color to display the text in.
- The fourth input parameter *DebugMessage* is the message to display. You can use format specifiers and variables in on-screen debug messages similar to logs.

![print-screen-message](https://dev.epicgames.com/community/api/documentation/image/a68dd696-3b6c-4995-8a56-6f31f9f90170)
