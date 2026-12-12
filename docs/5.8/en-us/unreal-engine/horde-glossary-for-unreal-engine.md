# Horde Glossary

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-glossary-for-unreal-engine

> Application Version: 5.8

```json
{
  "type": "glossary",
  "tags": [
    "horde-glossary"
  ],
  "glossary_terms": [
    {
      "id": 3947534,
      "hash_id": "akxn8g",
      "slug": "acl",
      "title": "access control list (ACL)",
      "seo_slug": "acl",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Abbreviation for&nbsp;access control list. An ACL in Horde defines rules that grant entitlements to users (that is, the ability to perform certain actions) based on claims that their user has.&nbsp;&nbsp;",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10243,
        "name": "acl",
        "previous_names": [
          "acl"
        ]
      }
    },
    {
      "id": 3947535,
      "hash_id": "ndvPGy",
      "slug": "acl-action",
      "title": "ACL action",
      "seo_slug": "acl-action",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The ability to perform a certain operation on an entity in Horde, such as&nbsp;<code>ViewJob</code>&nbsp;or&nbsp;<code>DownloadTool</code>. See&nbsp;<a href=\"https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-schema-for-unreal-engine?application_version=5.5#aclactions\">Config &gt; Schema &gt; AclActions</a>&nbsp;for a full list.&nbsp;&nbsp;",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10244,
        "name": "acl-action",
        "previous_names": [
          "acl-action"
        ]
      }
    },
    {
      "id": 3947537,
      "hash_id": "dK4azY",
      "slug": "acl-profile",
      "title": "ACL profile",
      "seo_slug": "acl-profile",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A list of actions that can be given to a user, without having to list each individual action each time. Similar to a macro.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10246,
        "name": "acl-profile",
        "previous_names": [
          "acl-profile"
        ]
      }
    },
    {
      "id": 3947536,
      "hash_id": "Leqx0v",
      "slug": "acl-scope",
      "title": "ACL scope",
      "seo_slug": "acl-scope",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Used to refer to a layer within Horde's hierarchical permissions system. Jobs are an ACL scope within a stream, which are an ACL scope within a project, which is an ACL scope within the global permissions scope. Entitlements to perform actions are typically inherited from parent to child scopes, unless explicitly forbidden by setting the&nbsp;<code>inherit</code>&nbsp;property in an&nbsp;<a href=\"https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-schema-for-unreal-engine?application_version=5.5#aclconfig\">AclConfig</a>&nbsp;to false.&nbsp;&nbsp;",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10245,
        "name": "acl-scope",
        "previous_names": [
          "acl-scope"
        ]
      }
    },
    {
      "id": 3947529,
      "hash_id": "jM36bY",
      "slug": "agent",
      "title": "agent",
      "seo_slug": "agent",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An agent can represent either a player or a non-player character (NPC). ",
          "settings": {
            "is_hidden": false
          }
        },
        {
          "type": "paragraph",
          "content": "In Horde, a service on a remote machine that connects to the Horde server and can be sent work to execute.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10238,
        "name": "agent",
        "previous_names": [
          "agent"
        ]
      }
    },
    {
      "id": 3947548,
      "hash_id": "JnXVng",
      "slug": "aggregate",
      "title": "aggregate",
      "seo_slug": "aggregate",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A name given to a set of nodes within a graph as a shorthand.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10256,
        "name": "aggregate",
        "previous_names": [
          "aggregate"
        ]
      }
    },
    {
      "id": 3947531,
      "hash_id": "Bx3Xpa",
      "slug": "analytics",
      "title": "analytics",
      "seo_slug": "analytics",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Umbrella term for data gathering and analysis.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10240,
        "name": "analytics",
        "previous_names": [
          "analytics"
        ]
      }
    },
    {
      "id": 3947542,
      "hash_id": "b8ra42",
      "slug": "backend",
      "title": "backend",
      "seo_slug": "backend",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The underlying storage provider for a particular namespace. Horde supports many types backends, from local disks to cloud object stores.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10250,
        "name": "backend",
        "previous_names": [
          "backend"
        ]
      }
    },
    {
      "id": 3947543,
      "hash_id": "q0vegd",
      "slug": "blob",
      "title": "blob",
      "seo_slug": "blob",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An opaque byte stream and set of outward references to other blobs.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10251,
        "name": "blob",
        "previous_names": [
          "blob"
        ]
      }
    },
    {
      "id": 3947546,
      "hash_id": "WdGxJL",
      "slug": "buildgraph-glossary",
      "title": "BuildGraph Glossary",
      "seo_slug": "buildgraph-glossary",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Epic Games' scripting language for large-scale build pipelines (for example, compiling, cooking, and packaging a game to run on multiple platforms). Describes a parameterized dependency graph between nodes that produce artifacts. Epic uses BuildGraph internally to make Unreal Engine and Fortnite builds, and run all the automation around them. Horde executes BuildGraph scripts in jobs, which are created from templates.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10254,
        "name": "buildgraph-glossary",
        "previous_names": [
          "buildgraph",
          "buildgraph-glossary"
        ]
      }
    },
    {
      "id": 3947545,
      "hash_id": "1X5KWJ",
      "slug": "bundle",
      "title": "bundle",
      "seo_slug": "bundle",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A container for a set of blobs that is written to the underlying storage system. Bundles support compression and reduce the overhead of storing small objects.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10253,
        "name": "bundle",
        "previous_names": [
          "bundle"
        ]
      }
    },
    {
      "id": 3947538,
      "hash_id": "OnzlJo",
      "slug": "claims",
      "title": "claims",
      "seo_slug": "claims",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A key/value string pair that makes a statement about that user. Claims are part of the OAuth2 standard, and identity providers maintain a list of unique claims for a user. To prevent collisions between different applications, keys typically use a URI with an owned domain name to ensure global uniqueness, though the URI does not identify an actual web resource. Horde's internally issued claims all begin with&nbsp;<code>http://epicgames.com/ue/horde</code>.&nbsp;&nbsp;",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10247,
        "name": "claims",
        "previous_names": [
          "claims"
        ]
      }
    },
    {
      "id": 3947551,
      "hash_id": "PwKzwk",
      "slug": "continuous-delivery-cd",
      "title": "continuous delivery (CD)",
      "seo_slug": "continuous-delivery-cd",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Continuous delivery, or CD, is the process of continually producing new builds of a product through build automation.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10259,
        "name": "continuous-delivery-cd",
        "previous_names": [
          "continuous-delivery-cd"
        ]
      }
    },
    {
      "id": 3947550,
      "hash_id": "K3dx3d",
      "slug": "continuous-integration-ci",
      "title": "continuous integration (CI)",
      "seo_slug": "continuous-integration-ci",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The process of continually validating a stream of changes submitted to a codebase through build automation.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10258,
        "name": "continuous-integration-ci",
        "previous_names": [
          "continuous-integration-ci"
        ]
      }
    },
    {
      "id": 3947539,
      "hash_id": "gwyEKY",
      "slug": "entitlement",
      "title": "entitlement",
      "seo_slug": "entitlement",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The ability of a user to perform a certain action.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10248,
        "name": "entitlement",
        "previous_names": [
          "entitlement"
        ]
      }
    },
    {
      "id": 3947554,
      "hash_id": "eJkaJx",
      "slug": "job",
      "title": "job",
      "seo_slug": "job",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An instance of a template run on a particular changelist with certain parameters.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10261,
        "name": "job",
        "previous_names": [
          "job"
        ]
      }
    },
    {
      "id": 3947555,
      "hash_id": "45E35W",
      "slug": "job-batch",
      "title": "job batch",
      "seo_slug": "job-batch",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A set of steps within a job that are run sequentially on a single machine (in a lease) using a synced workspace. Steps within the batch may or may not have dependencies on each other.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10262,
        "name": "job-batch",
        "previous_names": [
          "job-batch"
        ]
      }
    },
    {
      "id": 3947556,
      "hash_id": "Mpnxpr",
      "slug": "job-step",
      "title": "job step",
      "seo_slug": "job-step",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A unit of work that can pass or fail, tracking the execution of a node.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10263,
        "name": "job-step",
        "previous_names": [
          "job-step"
        ]
      }
    },
    {
      "id": 3947557,
      "hash_id": "GVOqVL",
      "slug": "label",
      "title": "label",
      "seo_slug": "label",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Annotates a set of nodes whose outcomes can be monitored as a single unit. Labels are displayed prominently on the Horde dashboard, showing information on which parts of a build have succeeded or failed.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10264,
        "name": "label",
        "previous_names": [
          "label"
        ]
      }
    },
    {
      "id": 3947530,
      "hash_id": "5l1eKm",
      "slug": "lease",
      "title": "lease",
      "seo_slug": "lease",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A unit of work that an agent is given to execute.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10239,
        "name": "lease",
        "previous_names": [
          "lease"
        ]
      }
    },
    {
      "id": 3947532,
      "hash_id": "D3pe4J",
      "slug": "metrics",
      "title": "metrics",
      "seo_slug": "metrics",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Aggregated data computed from telemetry events matching a set of configured criteria for a particular time interval.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10241,
        "name": "metrics",
        "previous_names": [
          "metrics"
        ]
      }
    },
    {
      "id": 3947541,
      "hash_id": "kd8JYE",
      "slug": "namespace",
      "title": "namespace",
      "seo_slug": "namespace",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A logical partition of the storage system that can have custom permissions, behaviors, and garbage collection policies.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10249,
        "name": "namespace",
        "previous_names": [
          "namespace"
        ]
      }
    },
    {
      "id": 3943774,
      "hash_id": "5l1dGM",
      "slug": "node",
      "title": "node",
      "seo_slug": "node",
      "blocks": [
        {
          "type": "paragraph",
          "content": "In <b>UEFN</b>, a node is a fundamental unit within a graph-based system that represents a specific function, operation, or data point. In the context of node graphs, a node is an individual component that processes or routes audio signals, such as a sound source, effect (like reverb or delay), mixer, or output.&nbsp;&nbsp;",
          "settings": {
            "is_hidden": false
          }
        },
        {
          "type": "paragraph",
          "content": "For <b>Verse</b>, see&nbsp;<a data-anchor-id=\"3984\" data-document-id=\"692\" href=\"https://dev.epicgames.com/documentation/fortnite/verse-glossary#linked-list-node\">linked list node</a>.",
          "settings": {
            "is_hidden": false
          }
        },
        {
          "type": "paragraph",
          "content": "In <b>UE</b>, a unit of work within a BuildGraph script. Each node could have dependencies on any other nodes or build outputs, and executes a sequence of operations to produce its outputs. A node is executed as a job step.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 4026,
        "name": "node",
        "previous_names": [
          "deprecate-this-node",
          "node"
        ]
      }
    },
    {
      "id": 3947558,
      "hash_id": "wYorYw",
      "slug": "preflight",
      "title": "preflight",
      "seo_slug": "preflight",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A build run to test the contents of changes before submitting via a Perforce shelf.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10265,
        "name": "preflight",
        "previous_names": [
          "preflight"
        ]
      }
    },
    {
      "id": 3947559,
      "hash_id": "mJPKJ3",
      "slug": "presubmit",
      "title": "presubmit",
      "seo_slug": "presubmit",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A suite of tests designed to run before users submit changes.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10266,
        "name": "presubmit",
        "previous_names": [
          "presubmit"
        ]
      }
    },
    {
      "id": 3947544,
      "hash_id": "E6M4p1",
      "slug": "ref",
      "title": "ref",
      "seo_slug": "ref",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A named reference to a blob. Refs are typically the entry point into the storage system for client applications. Blobs that are not directly or indirectly referenced through a ref are garbage collected.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10252,
        "name": "ref",
        "previous_names": [
          "ref"
        ]
      }
    },
    {
      "id": 3947549,
      "hash_id": "YLeaLL",
      "slug": "target",
      "title": "target",
      "seo_slug": "target",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Specifies the nodes and aggregates within a BuildGraph script a user wishes to execute.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10257,
        "name": "target",
        "previous_names": [
          "target"
        ]
      }
    },
    {
      "id": 3947533,
      "hash_id": "8JPGOB",
      "slug": "telemetry",
      "title": "telemetry",
      "seo_slug": "telemetry",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Individual events sent by an application to the Horde server. Horde processes telemetry events as schema-less JSON objects.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10242,
        "name": "telemetry",
        "previous_names": [
          "telemetry"
        ]
      }
    },
    {
      "id": 3947553,
      "hash_id": "3epXeW",
      "slug": "template",
      "title": "template",
      "seo_slug": "template",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Describes the options for running a particular BuildGraph script and specifies parameters for how to execute it.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10260,
        "name": "template",
        "previous_names": [
          "template"
        ]
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```
