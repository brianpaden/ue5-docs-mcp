# Simplified Mass Processor/Query API (Query Executor)

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/simplified-mass-processor

> Application Version: 5.8

Learn how to use the simplified Mass Processor in Unreal Engine.

## Overview

The simplified **Mass Processor/Query API** aims to reduce boilerplate for creating Mass processor logic, and to increase code readability and type safety. This is an optional API and the current style will continue to be supported.

### Creating a Mass Processor with the QueryExecutor

Create a struct in your .cpp inheriting UE::Mass::FQueryExecutor following this example:

```cpp
struct FExampleExecutor : public UE::Mass::FQueryExecutor
{
  UE::Mass::FQueryDefinition<
    UE::Mass::FMutableFragmentAccess<FExampleFragmentA>,
    UE::Mass::FConstSubsystemAccess<UExampleSubsystem>,
    UE::Mass::FMassTagRequired<FExampleTag>
  > Accessors{ *this };


  virtual void Execute(FMassExecutionContext& Context)
```

<!-- truncated: 10 of 17 lines --> — see [source](simplified-mass-processor.md)

Currently QueryExecutors need to be owned by a regular UMassProcessor. This requirement will be removed in a future update.

To create a wrapper UMassProcessor:

1. Create a class that inherits from UMassProcessor.
2. Do not override the ConfigureQuery or Execute functions.
3. Create the QueryExecutor in the constructor for that processor as follows: ```cpp UE::Mass::FQueryExecutor::CreateQuery<QueryType>(...) ```

## Limitations

Currently a UMassProcessor is still needed to interface with the Mass Phase Executor. This will be remedied in a future update.

The declaration of the FQueryDefinition template requires full definitions of the query types and as such, doing so in a header file should be limited to predefined query definitions (not part of larger interface headers). General best practice is to declare them privately in the .cpp file where they are used.
