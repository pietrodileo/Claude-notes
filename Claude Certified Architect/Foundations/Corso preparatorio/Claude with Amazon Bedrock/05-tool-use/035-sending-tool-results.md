# Sending tool results

[← Indice del corso](../README.md)

**Sezione:** Tool use · **Lezione 35 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276760) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Now we're at the final step of the tool use workflow. After running our tools and getting the results, we need to send everything back to Claude so it can provide a complete response to the user.

![](../../_assets/image/6c84a2c0a56259122ee0.png)

The process is straightforward: take all the tool result parts we generated, package them into a user message, and send the entire conversation history back to Claude along with the original tool schemas.

## Adding the Assistant Message

First, we need to make sure our conversation history is complete. After Claude's initial response with the tool use request, we need to add that response to our message history using `add_assistant_message()`.

![](../../_assets/image/9746cf6dc4be14a4535f.png)

This ensures we have the complete conversation flow: user question → assistant tool request → tool results → final assistant response.

## Running Tools and Creating Tool Results

The `run_tools()` function processes all the tool use requests from Claude's response and creates properly formatted tool result parts. Each tool result includes:

- The tool use ID (matching the original request)
- The actual output from running the tool
- A status indicating success or error

![](../../_assets/image/1fc5ca3f87f5b5ea1832.png)

The function handles both successful tool executions and errors gracefully, wrapping everything in the correct JSON structure that Claude expects.

## Adding Tool Results to the Conversation

Once we have our tool results, we add them to the conversation using `add_user_message()`:

```
add_user_message(messages, run_tools(parts))
```

This creates a user message containing all the tool result parts. The conversation now has the complete back-and-forth needed for Claude to provide a final response.

![](../../_assets/image/d2b26b1a5277d5b2ab5a.png)

## Final Call to Claude

The last step is sending everything back to Claude. This requires two important elements:

- The complete message history (user → assistant → user)
- The original tool schemas

```
text, parts = chat(messages, tools=[get_current_datetime_schema])
```

Including the tool schemas is crucial. Without them, Claude would be confused about the tool references in the conversation history and wouldn't understand what `get_current_datetime` actually does.

![](../../_assets/image/eb728d5da8d0e298a476.png)

## Success

When everything works correctly, Claude receives the tool results and can provide a complete, informed response. In our example, Claude successfully retrieved the current time and formatted it in a natural response: "The current date and time is 2025-04-03, 12:54:00."

This demonstrates that our tool integration is working properly. While Claude knows the current date, it doesn't have access to real-time information like the exact current time - which is exactly what our tool provided.

The complete tool use cycle is now working: Claude requests a tool, we execute it, return the results, and Claude incorporates that information into its final response to the user.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/05311e13b0a9da3f5f2f.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — अब बिल्कुल आखिरी चरण पर चलते हैं। हम टूल परिणाम भागों की उस सूची को लेने जा रहे हैं जिसे हमने अभी-अभी बनाया है, उन सभी को एक उपयोगकर्ता संदेश में जोड़ेंगे, और फिर पूरे वार्तालाप इतिहास को लेंगे और उसे क्लाउड को भेज देंगे। तो चलिए वापस अपनी नोटबुक्स पर चलते हैं और इसे बहुत जल्दी से टेस्ट करते हैं। सबसे पहले, मैं ऊपर की ओर ठीक ऊपर वाले सेल तक स्क्रॉल करने जा रहा हूँ। अब ठीक ऊपर, हमने चैट को कॉल किया, और हमें भागों की अपनी सूची मिल गई, लेकिन हमने वास्तव में उन्हें अपने संदेश इतिहास में नहीं जोड़ा। तो दूसरे शब्दों में, अभी, हमारे पास वार्तालाप का यह हिस्सा नहीं है संदेशों की हमारी सूची के अंदर। तो मैं इसे बहुत जल्दी ठीक करने जा रहा हूँ। मैं एक सहायक संदेश जोड़ूंगा

**00:36** — और भागों की बड़ी सूची में डालूंगा। फिर मैं उस सेल को फिर से चलाऊंगा। ठीक है, अगला, मैं नीचे जाने जा रहा हूँ। जिस सेल में हम अभी एक पल पहले काम कर रहे थे, हमारे पास रन टूल्स का कॉल था। अब इसे वहां छोड़ना बिल्कुल ठीक है, लेकिन मेरे पास यह केवल डिबग उद्देश्यों के लिए है। तो मैं उस कॉल को हटाने जा रहा हूँ यहाँ अपने कोड को साफ करने के लिए। और फिर नीचे, मैं संदेशों पर एक नज़र डालने जा रहा हूँ और बस यह सत्यापित करने के लिए कि वास्तव में, मेरे पास मूल उपयोगकर्ता संदेश है अनुवर्ती सहायक के साथ जिसमें टूल उपयोग अनुरोध है।

**01:13** — और यह ठीक वहीं है। तो यह निश्चित रूप से अच्छा दिखता है। अगला, मैं एक नया कोड सेल जोड़ने जा रहा हूँ और उपयोगकर्ता संदेश जोड़ें को कॉल करूंगा। और संदेशों की मेरी सूची में, मैं रन टूल्स पास करने जा रहा हूँ हमारे प्रारंभिक प्रतिक्रिया से प्राप्त सभी भागों के साथ। तो यह वह जगह है जहाँ हम जा रहे हैं उन सभी व्यक्तिगत उपकरणों को चलाने के लिए। और यह टूल परिणाम भागों की हमारी सूची उत्पन्न करने जा रहा है। और हम उन सभी को उपयोगकर्ता संदेश के अंदर अपने वार्तालाप इतिहास में जोड़ने जा रहे हैं। तो एक बार फिर, मैं सेल चलाने जा रहा हूँ और संदेशों को प्रिंट करने जा रहा हूँ। तो अब मुझे देखना चाहिए कि मेरे पास मेरा उपयोगकर्ता है, सहायक और उपयोगकर्ता। और सहायक के अंदर,

**01:48** — मेरे पास मेरे टूल उपयोग अनुरोध हैं। और उपयोगकर्ता संदेश के अंदर, मेरे पास मेरे टूल परिणाम प्रतिक्रियाएँ हैं। तो अब हमें जो आखिरी काम करना है वह है बस संदेशों की इस सूची को लें और उन सभी को क्लाउड को भेज दें। तो मैं यहाँ एक और सेल जोड़ने जा रहा हूँ। और मुझे संदेशों के साथ चैट को कॉल करने से टेक्स्ट और भाग मिलेंगे। और जब हम यह अनुवर्ती कार्रवाई करते हैं, तो हमें सभी मूल टूल स्कीमा को भी शामिल करना होगा। यदि हम उन टूल स्कीमा को शामिल नहीं करते हैं, तो क्लाउड वास्तव में भ्रमित हो जाएगा और कहेगा, अरे, एक मिनट रुको, मैंने getCurrentDateTime नामक कुछ टूल को कॉल करने की कोशिश की,

**02:24** — लेकिन उसके लिए वास्तविक परिभाषा कहाँ है? तो हमें यह सुनिश्चित करने की आवश्यकता है कि हम शामिल करें स्कीमा की वही सूची। तो दूसरे शब्दों में, यह ठीक यहीं है। मैं इसे कॉपी करने जा रहा हूँ और बस यह सुनिश्चित करें कि मैंने इसे जोड़ा है। और फिर अंत में, मैं टेक्स्ट प्रिंट करूंगा और इसे चलाऊंगा और हम देखेंगे कि हमें क्या मिलता है। और अरे, यह काम कर गया। तो मैं वर्तमान तिथि और समय प्रिंट करने में सक्षम था। अब, जैसा कि हमने वीडियो की श्रृंखला की शुरुआत में कहा था, खैर, क्लाउड को पहले से ही वर्तमान तिथि पता है, लेकिन उसे समय नहीं पता है। और इसलिए यह इस बात का प्रमाण है कि हमारा टूल काम कर रहा है

**03:00** — बिल्कुल सही ढंग से। हमें 100% वहां अपना समय मिल रहा है।

[← Precedente](034-running-tool-functions.md) · [Successiva →](036-multi-turn-conversations-with-tools.md)
