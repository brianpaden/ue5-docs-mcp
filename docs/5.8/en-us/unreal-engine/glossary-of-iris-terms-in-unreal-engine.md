# Glossary of Iris Terms

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/glossary-of-iris-terms-in-unreal-engine

> Application Version: 5.8

Iris introduces several new concepts to Unreal Engine's (UE) replication system. This page is a glossary of terms that are used frequently when referring to the organization and operation of the Iris replication system.

## Glossary

```json
{
  "type": "glossary",
  "tags": [
    "iris-glossary"
  ],
  "glossary_terms": [
    {
      "id": 3947669,
      "hash_id": "o3KX4v",
      "slug": "actor-replication-bridge",
      "title": "actor replication bridge",
      "seo_slug": "actor-replication-bridge",
      "blocks": [
        {
          "type": "paragraph",
          "content": "\n\nThe actor replication bridge implements the replication bridge interface. The actor replication bridge constructs replication protocols and replication instance protocols from actors and actor components. It also implements code to poll state data from properties and issue required legacy callbacks.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10324,
        "name": "actor-replication-bridge",
        "previous_names": [
          "actor-replication-bridge"
        ]
      }
    },
    {
      "id": 3947670,
      "hash_id": "26KPe5",
      "slug": "changemask",
      "title": "changemask",
      "seo_slug": "changemask",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A changemask is a bit array used to track dirtiness of replicated data. Iris uses changemasks in two ways:",
          "settings": {
            "is_hidden": false
          }
        },
        {
          "type": "enhanced_list",
          "style": "unordered",
          "items": [
            [
              {
                "type": "paragraph",
                "content": "All replication states have inlined storage used for local, cache-friendly tracking of changed members.",
                "settings": {
                  "is_hidden": false
                }
              }
            ],
            [
              {
                "type": "paragraph",
                "content": "The replication system maintains combined changemasks for all replication states in replication protocols.",
                "settings": {
                  "is_hidden": false
                }
              }
            ]
          ],
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10325,
        "name": "changemask",
        "previous_names": [
          "changemask"
        ]
      }
    },
    {
      "id": 3947671,
      "hash_id": "pPvqow",
      "slug": "data-stream",
      "title": "data stream",
      "seo_slug": "data-stream",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A data stream is the Iris equivalent of a data channel in the generic replication system. Data streams are responsible for serializing data. You can also use a data stream to implement specific data delivery guarantees for different types of data.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10339,
        "name": "data-stream",
        "previous_names": [
          "data-stream"
        ]
      }
    },
    {
      "id": 3947672,
      "hash_id": "yBOrPA",
      "slug": "fast-array-replication-fragment",
      "title": "fast array replication fragment",
      "seo_slug": "fast-array-replication-fragment",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A fast array replication fragment is the owning object for a fast array replication state. This is a specific implementation of a replication fragment for fast arrays.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10340,
        "name": "fast-array-replication-fragment",
        "previous_names": [
          "fast-array-replication-fragment"
        ]
      }
    },
    {
      "id": 3947673,
      "hash_id": "jM36JL",
      "slug": "net-bit-stream-reader",
      "title": "net bit stream reader",
      "seo_slug": "net-bit-stream-reader",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A net bit stream reader facilitates efficient deserialization of bits from a memory buffer.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10341,
        "name": "net-bit-stream-reader",
        "previous_names": [
          "net-bit-stream-reader"
        ]
      }
    },
    {
      "id": 3947674,
      "hash_id": "5l1eGr",
      "slug": "net-blob",
      "title": "net blob",
      "seo_slug": "net-blob",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Net blob is the base class for something that can be replicated with an object. There is currently nothing outside of Iris itself that makes use of it, but you can use them to send most types of data or events, for example, debug data or RPCs.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10354,
        "name": "net-blob",
        "previous_names": [
          "net-blob"
        ]
      }
    },
    {
      "id": 3947677,
      "hash_id": "8JPGm4",
      "slug": "net-object",
      "title": "net object",
      "seo_slug": "net-object",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A net object is the internal, networking representation of a replicated object instantiated in gameplay code. A net object is associated with a unique net ref handle and an internal index.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10357,
        "name": "net-object",
        "previous_names": [
          "net-object"
        ]
      }
    },
    {
      "id": 3947675,
      "hash_id": "Bx3XEj",
      "slug": "net-ref-handle",
      "title": "net ref handle",
      "seo_slug": "net-ref-handle",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A net ref handle is a unique identifier for an object on both the server and clients similar in concept to a NetGUID (Network Globally Unique Identifier). Net handles are used for object references to statically addressable objects and replicated objects.&nbsp;",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10355,
        "name": "net-ref-handle",
        "previous_names": [
          "net-ref-handle"
        ]
      }
    },
    {
      "id": 3947676,
      "hash_id": "D3peWE",
      "slug": "net-ref-handle-manager",
      "title": "net ref handle manager",
      "seo_slug": "net-ref-handle-manager",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The net ref handle manager assigns internal IDs and state storage for all net objects.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10356,
        "name": "net-ref-handle-manager",
        "previous_names": [
          "net-ref-handle-manager"
        ]
      }
    },
    {
      "id": 3947678,
      "hash_id": "akxnzJ",
      "slug": "net-rpc",
      "title": "net RPC",
      "seo_slug": "net-rpc",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A net blob implemented specifically to handle standard RPCs.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10358,
        "name": "net-rpc",
        "previous_names": [
          "net-rpc"
        ]
      }
    },
    {
      "id": 3947679,
      "hash_id": "ndvPoY",
      "slug": "net-rpc-handler",
      "title": "net RPC handler",
      "seo_slug": "net-rpc-handler",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The net RPC handler processes the logic involved in creating and handling received RPCs. For example, the net RPC handler determines whether an actor is still valid to call an RPC on.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10359,
        "name": "net-rpc-handler",
        "previous_names": [
          "net-rpc-handler"
        ]
      }
    },
    {
      "id": 3947680,
      "hash_id": "Leqxr0",
      "slug": "net-token",
      "title": "net token",
      "seo_slug": "net-token",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A net token is a network object for various types of data that are not necessarily directly related to networking, but you may still want to be able to communicate between server and client. Examples of what can be expressed as a new token include strings, data blobs and packages.",
          "settings": {
            "is_hidden": false
          }
        },
        {
          "type": "paragraph",
          "content": "You can communicate token data to clients either explicitly using a net token data stream, loaded at startup, or exported during serialization. You can query the net token manager for the status of all tokens on the remote end.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10360,
        "name": "net-token",
        "previous_names": [
          "net-token"
        ]
      }
    },
    {
      "id": 3947681,
      "hash_id": "dK4a6K",
      "slug": "net-token-data-stream",
      "title": "net token data stream",
      "seo_slug": "net-token-data-stream",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The net token data stream serializes net token data.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10361,
        "name": "net-token-data-stream",
        "previous_names": [
          "net-token-data-stream"
        ]
      }
    },
    {
      "id": 3947682,
      "hash_id": "OnzlNz",
      "slug": "object-reference-cache",
      "title": "object reference cache",
      "seo_slug": "object-reference-cache",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The object reference cache stores references to replicated and statically named <code class=\"inline-code\">UObject</code>s. This works in a similar way as the NetGUID cache and client package map.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10362,
        "name": "object-reference-cache",
        "previous_names": [
          "object-reference-cache"
        ]
      }
    },
    {
      "id": 3947683,
      "hash_id": "gwyEd1",
      "slug": "property-replication-fragment",
      "title": "property replication fragment",
      "seo_slug": "property-replication-fragment",
      "blocks": [
        {
          "type": "paragraph",
          "content": "\n\nA property replication fragment is the owning object for a property replication state.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10363,
        "name": "property-replication-fragment",
        "previous_names": [
          "property-replication-fragment"
        ]
      }
    },
    {
      "id": 3947684,
      "hash_id": "AXMP00",
      "slug": "property-replication-state",
      "title": "property replication state",
      "seo_slug": "property-replication-state",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A property replication state is a dynamic replication state used to interact with the current reflection system.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10364,
        "name": "property-replication-state",
        "previous_names": [
          "property-replication-state"
        ]
      }
    },
    {
      "id": 3947685,
      "hash_id": "kd8JWe",
      "slug": "replication-bridge",
      "title": "replication bridge",
      "seo_slug": "replication-bridge",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The replication bridge transfers data between gameplay code and networking code. The replication bridge provides the type specific interface for the game and has functionality to create replication protocols and replication instance protocols from the data. The replication bridge is also responsible for instantiating gameplay objects, such as actors and other supported types, upon request from the replication system.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10365,
        "name": "replication-bridge",
        "previous_names": [
          "replication-bridge"
        ]
      }
    },
    {
      "id": 3947686,
      "hash_id": "b8ra1m",
      "slug": "replication-data-stream",
      "title": "replication data stream",
      "seo_slug": "replication-data-stream",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The replication data stream is responsible for serializing and deserializing replication data.&nbsp;The implementation is split into two parts: replication reader and&nbsp;replication writer.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10366,
        "name": "replication-data-stream",
        "previous_names": [
          "replication-data-stream"
        ]
      }
    },
    {
      "id": 3947687,
      "hash_id": "q0ve5B",
      "slug": "replication-fragment",
      "title": "replication fragment",
      "seo_slug": "replication-fragment",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A replication fragment is an owning object for a replication state. To transfer data back and forth between the replication system and gameplay code, replication states must be bound to an owning object. Replication fragments serve as this owning object for replication states.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10367,
        "name": "replication-fragment",
        "previous_names": [
          "replication-fragment"
        ]
      }
    },
    {
      "id": 3947688,
      "hash_id": "E6M4NE",
      "slug": "replication-instance-protocol",
      "title": "replication instance protocol",
      "seo_slug": "replication-instance-protocol",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A replication instance protocol is created for each object instance. It is an array of all replication fragments for an instance and is used whenever state data is exchanged between gameplay code and the replication system.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10368,
        "name": "replication-instance-protocol",
        "previous_names": [
          "replication-instance-protocol"
        ]
      }
    },
    {
      "id": 3947689,
      "hash_id": "1X5KrQ",
      "slug": "replication-protocol",
      "title": "replication protocol",
      "seo_slug": "replication-protocol",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A replication protocol defines how to replicate data for an object. A replication protocol is an array of all replication states describing the data to be replicated.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10369,
        "name": "replication-protocol",
        "previous_names": [
          "replication-protocol"
        ]
      }
    },
    {
      "id": 3947690,
      "hash_id": "WdGxNb",
      "slug": "replication-reader",
      "title": "replication reader",
      "seo_slug": "replication-reader",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A replication reader is an internal system responsible for incoming data. It drives the deserialization and state application using the replication bridge.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10370,
        "name": "replication-reader",
        "previous_names": [
          "replication-reader"
        ]
      }
    },
    {
      "id": 3947691,
      "hash_id": "6WG45k",
      "slug": "replication-record",
      "title": "replication record",
      "seo_slug": "replication-record",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A replication record is a list of in-flight data from the replication writer. A key aspect of the replication writer is to track all in-flight data. This is done so that steps can be taken to act accordingly and efficiently if data is lost or delivered. The replication record maintains linked lists for all objects with data in-flight that is still pending delivery notification.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10371,
        "name": "replication-record",
        "previous_names": [
          "replication-record"
        ]
      }
    },
    {
      "id": 3947692,
      "hash_id": "JnXVmL",
      "slug": "replication-state",
      "title": "replication state",
      "seo_slug": "replication-state",
      "blocks": [
        {
          "type": "paragraph",
          "content": "\n\nA replication state is a struct containing data that should be replicated or transmitted over the network.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10372,
        "name": "replication-state",
        "previous_names": [
          "replication-state"
        ]
      }
    },
    {
      "id": 3947693,
      "hash_id": "YLeawA",
      "slug": "replication-state-descriptor",
      "title": "replication state descriptor",
      "seo_slug": "replication-state-descriptor",
      "blocks": [
        {
          "type": "paragraph",
          "content": "\n\nA replication state descriptor describes all aspects of a replication state including&nbsp;memory layout for internal and external representations, how to serialize each member of the state, and re representations.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10373,
        "name": "replication-state-descriptor",
        "previous_names": [
          "replication-state-descriptor"
        ]
      }
    },
    {
      "id": 3947694,
      "hash_id": "K3dxlz",
      "slug": "replication-state-descriptor-builder",
      "title": "replication state descriptor builder",
      "seo_slug": "replication-state-descriptor-builder",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A replication state descriptor builder builds replication state descriptors for all supported types based on reflection data.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10374,
        "name": "replication-state-descriptor-builder",
        "previous_names": [
          "replication-state-descriptor-builder"
        ]
      }
    },
    {
      "id": 3947695,
      "hash_id": "PwKzlz",
      "slug": "replication-system",
      "title": "replication system",
      "seo_slug": "replication-system",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The replication system is the primary interface for interacting with Iris in gameplay code.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10375,
        "name": "replication-system",
        "previous_names": [
          "replication-system"
        ]
      }
    },
    {
      "id": 3947696,
      "hash_id": "XAGa3r",
      "slug": "replication-system-internal",
      "title": "replication system internal",
      "seo_slug": "replication-system-internal",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The replication system internal is the internal interface for the replication system and is only exposed to internal Iris code.\n\n",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10376,
        "name": "replication-system-internal",
        "previous_names": [
          "replication-system-internal"
        ]
      }
    },
    {
      "id": 3947697,
      "hash_id": "3epX56",
      "slug": "replication-writer",
      "title": "replication writer",
      "seo_slug": "replication-writer",
      "blocks": [
        {
          "type": "paragraph",
          "content": "\n\nA replication writer is responsible for tracking and serializing the state of all replicated objects for all connections.&nbsp;This includes scheduling replication data based on priority, scheduling priority, and replication status of replicated objects; dependencies; subobjects; and serialization.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10377,
        "name": "replication-writer",
        "previous_names": [
          "replication-writer"
        ]
      }
    },
    {
      "id": 3947698,
      "hash_id": "eJkabp",
      "slug": "typed-replication-state",
      "title": "typed replication state",
      "seo_slug": "typed-replication-state",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A typed replication state is a replication state based on a struct with accessors for all members and internal members to store the ID of the owning net object along with a bit field that tracks the dirtiness for each member.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10378,
        "name": "typed-replication-state",
        "previous_names": [
          "typed-replication-state"
        ]
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```
