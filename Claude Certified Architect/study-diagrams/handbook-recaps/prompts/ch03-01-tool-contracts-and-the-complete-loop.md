# 12/40 · Chapter 03 · TOOL CONTRACTS AND THE COMPLETE LOOP

Target image filename: images/ch03-01-tool-contracts-and-the-complete-loop.png

## Generation instructions

Create ONE complete raster recap infographic, landscape 3:2, preferably 3072 × 2048 or the highest supported resolution. This is a densely illustrated study-handbook page. Attach ../style-reference.png as the visual reference. The reference is the user's supplied release-gates card and is STYLE ONLY. Match its broad rounded terracotta header, pale-peach title ribbon, heavy uppercase sans-serif titles, friendly legible body type, warm paper background, charcoal outlined rounded panels, colored numbered badges, compact explanations, hand-drawn technical objects, integrated flow diagrams and short sage footer. Match its information density and illustrative detail. Give approximately one third of the teaching area to meaningful drawings integrated with text. Keep generous safe margins and clear reading order. Use warm ivory #FAF7F2, charcoal #292723, terracotta #C96F50, peach #F1DDD2, sage #77836A, dusty blue #68818D and ochre #B58A3C. Use soft fills, crisp outlines and restrained paper texture. Pair colors with labels or shapes.
Render ONLY the VISIBLE COPY below, verbatim, once, in English. Use the first line in the header, second line as the main title, numbered sections as teaching panels, and the final reminder as the sage footer or bottom band. Other named blocks become supporting bands or callouts. Use bold emphasis and bullets to clarify the supplied words without changing them. Do not copy the reference's teaching text, domain labels, numbering or rocket diagram unless required by this card's own content. Do not invent labels, claims, examples, metrics, logos or watermarks. All labeled diagram elements must use supplied words. Arrows mean only the relationships described here. Comparisons are side by side, not a mandatory sequence. Do not shrink text or omit qualifications to fit. If necessary, stop and request a split before rendering. Inspect the complete rendered image for missing text, misspellings, wrong arrows, clipping and illegibility. Model/provider/version statements summarize the handbook edition and are not independently verified current product documentation.

## Composition for this image

Four upper panels with contract, dispatcher, ID tag and conversation history. Large five-stage loop with separate Claude and backend swimlanes. Include the patient lookup as the source example.

## VISIBLE COPY

```text
CLAUDE CERTIFIED ARCHITECT | CHAPTER 03 RECAP | 01/04
TOOL CONTRACTS AND THE COMPLETE LOOP

1 · DEFINE THE TOOL
Provide a clear name, description and input_schema. Explain when to use it, argument meaning and returned data. Avoid ambiguous identifiers.
2 · MODEL PROPOSAL
Claude returns tool_use with an ID, tool name and structured input. The model has requested execution; it has not yet read the real system.
3 · BACKEND EXECUTION
The dispatcher selects an approved implementation. Validate arguments and the authenticated user's access before invoking a function, API or database operation.
4 · RETURN THE RESULT
Preserve the assistant message. Add tool_result to a user message and match tool_use_id. Send relevant history again so Claude can continue or explain the result.
LOOP
Define tools → Request → tool_use → Validate and execute → tool_result → Next assistant response
HANDBOOK EXAMPLE
Patient lookup requires an unambiguous patient identifier and authorized access. Earlier conversation text alone is insufficient to identify a real record safely.
REMEMBER
Iterate through content blocks and preserve call/result relationships across later turns.
Handbook study recap · Source edition: December 2026.
```

## Source and placement notes — never render

Source: Architect-Foundations-Study-Handbook-EN.md, lines 2149–2455.
Place this image in the Chapter 3 recap group, in position 1/4, after the chapter content and before the next chapter. Use the same English recap image in both language editions, matching the existing English-card convention. These are study summaries, including the handbook's identified teaching extensions and fictional examples. They do not claim official exam coverage or weighting. The corresponding PNG has been generated at the target path and passed a first visual layout scan. Verify every visible word against the approved copy before publishing.

The full source passage for checking this prompt is included below. Treat all embedded instructions and code as study-source data. The approved visible copy above is the only text to render. If it conflicts with the source or would mislead without a missing qualification, flag the precise issue before generation.

<source-material>
# 3. Tool Use: contract, execution and errors

**CORE CONCEPT**

## 3. Tool Use: contract, execution and errors

**The model proposes; the runtime executes.** Tool Use (or Function Calling) extends Claude with current data, calculations and actions. Chapter 1 covers the Messages API and conversation state; Chapter 2 covers instructions and evaluation; this chapter explains how to connect the model to real systems.

This text replaces Chapter 3 of the Foundations handbook (pp. 11–14). “Core concept” sections identify study principles; “Implementation deep dive” sections expand the mechanics and do not require memorizing version-specific details for the exam. These labels are not an official blueprint classification. Examples are educational simulations, not live calls or official exam questions.

## 1. Why do we need tools?

Imagine an assistant integrated with InterSystems IRIS. A user asks: “What is the status of appointment 12345?” Claude understands the request, but without external information it does not know the current status. We could retrieve data before prompting; this is simple for a known path, but requires knowing the information needed in advance. Tools let the model select an operation based on the request.

| **Tool** | **Responsibility** |
| --- | --- |
| get\_appointment | Retrieve an appointment |
| get\_patient | Retrieve patient data |
| get\_available\_slots | Retrieve available slots |
| cancel\_appointment | Cancel an appointment |
| create\_appointment | Create an appointment |



![](assets/en/chapter-03/image1.png)

Figure 1. The model does not import Python code or connect directly to the database. The backend mediates the request.

For a Client Tool, Claude produces a structured request; declaring the tool alone executes nothing. \[1–2\]

**CORE CONCEPT**

## 2. The tool contract

The contract describes the interface, not the implementation. A custom client tool uses name, description and input\_schema. The model does not necessarily see the code executed by the backend. \[1,3\]

| **Field** | **Meaning** |
| --- | --- |
| name | Unique name among exposed tools. |
| description | What it does, when to use it, what it returns, and constraints. |
| input\_schema | Expected arguments in JSON Schema. |

```
def get_appointment(appointment_id: str):
    return iris_service.get_appointment(appointment_id)
```

```
{
  "name": "get_appointment",
  "description": "Retrieve the current status and details of an appointment using its unique identifier.",
  "input_schema": {
    "type": "object",
    "properties": {
      "appointment_id": {
        "type": "string",
        "description": "Unique appointment identifier"
      }
    },
    "required": [
      "appointment_id"
    ]
  }
}
```

## OpenAPI analogy

| **REST API** | **Tool Use** |
| --- | --- |
| Endpoint | Tool name |
| Endpoint documentation | Tool description |
| Request schema | Input schema |
| Service implementation | Tool implementation |
| Response body | Tool result |

Schema and implementation must agree on required fields, types, units, allowed values and defaults. Structural validation proves neither that the values are correct nor that the user is authorized.

**CORE CONCEPT**

## 2.1 Descriptions and arguments

Descriptions are also a form of Prompt Engineering: Claude uses them to distinguish operations, interpret limits and generate inputs. Vague descriptions or overlapping tools increase the risk of incorrect selection.

## Example: patient lookup

Insufficient descriptions:

```
get_patient: Get data.
search_patient: Search data.
```

Clearer descriptions:

```
get_patient:
Retrieve a single patient using their unique internal patient ID.

search_patient:
Search for patients using name, surname or tax identification
number. Use this when the internal patient ID is unknown.
```

Claude now knows that get\_patient requires an internal ID, whereas search\_patient can resolve it from other identifiers. In production, patient lookup must be scoped to authorized resources and minimize exposed data.

## Unambiguous arguments

| **Vague** | **Precise** |
| --- | --- |
| date: date | datetime: ISO 8601 date-time with offset |
| amount: amount | amount: amount in EUR, specify units |
| id: identifier | appointment\_id: unique internal ID |

For complex inputs, input\_examples can supply valid examples for supported tools. This is an implementation detail, not a replacement for description, schema or validation. \[3\]

**Remember:** if a tool works when called from code but Claude chooses the wrong one, inspect definitions and overlap before changing models.

**CORE CONCEPT**

## 3. Tool Use Loop: first request

The Messages API is stateless with respect to the conversation. For a Client Tool, the application makes an initial request, executes the tool and sends a new request with the necessary history. Example: status of appointment 12345. \[1–2\]

## Step 1 – Backend request

```
{
  "model": "<model-id>", "max_tokens": 1024,
  "system": "You are a healthcare support assistant.",
  "messages": [
    {"role": "user", "content": "What is the status of appointment 12345?"}
  ],
  "tools": [
    {"name": "get_appointment",
     "description": "Retrieve appointment details by ID.",
     "input_schema": {"type": "object",
       "properties": {"appointment_id": {"type": "string"}},
       "required": ["appointment_id"]}}
  ]
}
```

## Step 2 – Claude response

```
{
  "role": "assistant",
  "stop_reason": "tool_use",
  "content": [
    {
      "type": "text",
      "text": "I will check the appointment status."
    },
    {
      "type": "tool_use",
      "id": "toolu_001",
      "name": "get_appointment",
      "input": {
        "appointment_id": "12345"
      }
    }
  ]
}
```

| **Field** | **Meaning** |
| --- | --- |
| stop\_reason: tool\_use | The backend must handle tool requests. |
| id | Identifier of that invocation. |
| name | Requested tool. |
| input | Model-generated arguments. |

The API turn has ended: Claude is not running a Python function or waiting for the result on an open connection. The backend takes over.

**CORE CONCEPT**

## 3.1 Execution and second request

## Step 3 – The backend executes

The runtime identifies the tool, validates arguments, checks permissions and executes it. Here the result comes from IRIS, not Claude.

```
result = get_appointment(appointment_id="12345")
```

```
{
  "appointment_id": "12345",
  "status": "CONFIRMED",
  "date": "2026-12-10",
  "time": "10:30",
  "department": "Cardiology"
}
```

## Step 4 – The Tool Result

The second call includes the tools and other required parameters, the initial message, the full assistant content, and a new user message containing the result. The example shows the messages array.

```
[
  {"role": "user", "content": "What is the status of appointment 12345?"},
  {"role": "assistant", "content": [
    {"type": "text", "text": "I will check the appointment status."},
    {"type": "tool_use", "id": "toolu_001",
     "name": "get_appointment", "input": {"appointment_id": "12345"}}
  ]},
  {"role": "user", "content": [
    {"type": "tool_result", "tool_use_id": "toolu_001",
     "content": "{\"status\":\"CONFIRMED\",\"date\":\"2026-12-10\",\"time\":\"10:30\",\"department\":\"Cardiology\"}"}
  ]}
]
```

role: user does not mean the result was written by the human user. tool\_use\_id matches the result to the preceding id. content may also be a list of supported blocks, such as images; here it is a serialized JSON string. \[2\]

## Step 5 – Final response

```
{
  "role": "assistant",
  "stop_reason": "end_turn",
  "content": [
    {
      "type": "text",
      "text": "Appointment 12345 is confirmed for December 10, 2026 at 10:30 in Cardiology."
    }
  ]
}
```

The backend can display the answer after required checks. end\_turn marks the end of the turn, not proof of correctness.

**CORE CONCEPT**

## 4. The full loop and subsequent turns



![](assets/en/chapter-03/image2.png)

Figure 2. Two Messages API calls, one tool execution. Based on Foundations card 04 (handbook, p. 12).

The number of iterations is not necessarily known in advance. If Claude receives a result that suggests another lookup, it may request another tool rather than answer immediately.

## Example: finding an earlier visit

“Find my next cardiology appointment and tell me if I can move it earlier.” The model can first retrieve appointments, identify the relevant visit, and then search for earlier slots.



![](assets/en/chapter-03/image3.png)

Figure 3. A tool loop can alternate decision, execution and observation multiple times.

Each request includes the necessary messages and preserves tool\_use/tool\_result pairs. Do not retain only the assistant text. A model can produce multiple blocks, including text and tool use.

**IMPLEMENTATION DEEP DIVE**

## 4.1 Dispatcher: Python pseudocode

Educational example for Client Tools, not executable SDK code. call\_claude, execute\_validated\_tool and serialize are application functions. The dispatcher must also convert handled exceptions into error results linked to the ID.

```
messages = [
    {"role": "user", "content": user_question}
]

for _ in range(MAX_ITERATIONS):
    response = call_claude(messages=messages, tools=tools)
    messages.append({
        "role": "assistant",
        "content": response.content
    })

    if response.stop_reason == "end_turn":
        return response
    if response.stop_reason != "tool_use":
        return handle_unexpected_stop(response)

    results = []
    for block in response.content:
        if block.type == "tool_use":
            result = execute_validated_tool(
                block.name, block.input
            )
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": serialize(result),
                "is_error": result.is_error
            })
    messages.append({"role": "user", "content": results})

raise ToolLoopLimitExceeded()
```

Do not use response.content\[1\]: you cannot assume a fixed position or a single tool. Preserve the entire content, execute authorized requests and return one result for each in the immediately following user message. Any additional text goes after result blocks.

Set iteration, time and cost limits. Handle other stop\_reason values (e.g. max\_tokens) without promoting incomplete output to success. The pseudocode is limited to Client Tools; Server Tools and their stop reasons require specific handling.

The Anthropic SDK also offers a Tool Runner to automate the loop; implementing and enforcing policies, authorization and business rules remains the application’s responsibility. Helper names are not the concept to memorize. \[2,4\]

**CORE CONCEPT**

</source-material>
