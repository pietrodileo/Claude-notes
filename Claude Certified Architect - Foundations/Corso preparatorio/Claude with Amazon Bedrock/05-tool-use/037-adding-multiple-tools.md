# Adding multiple tools

[← Indice del corso](../README.md)

**Sezione:** Tool use · **Lezione 37 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276761) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Now that we have one tool working, it's time to add the remaining two tools to complete our project: `add_duration_to_datetime` and `set_reminder`. The good news is that once you have the foundation in place, adding new tools is straightforward.

![](../../_assets/image/e9fd8c347273547ee422.jpg)

## Pre-built Functions and Schemas

To save time, the implementations for both additional functions are already provided, along with their JSON schema specifications. You can find these in the earlier code cells:

- **add_duration_to_datetime** - Handles date arithmetic for various time units
- **set_reminder** - Creates reminders (currently just prints output, but could be extended to integrate with actual reminder systems)

![](../../_assets/image/89e9113953aea9469de6.jpg)

Each function comes with a corresponding JSON schema that defines the expected parameters and their types.

## Adding Tools to the Conversation

The first step is to include the new tool schemas in your conversation function. In the `run_conversation` function, add the additional schemas to the tools array:

```
tools=[
    get_current_datetime_schema,
    add_duration_to_datetime_schema,
    set_reminder_schema
]
```

![](../../_assets/image/0c144558f22a5eff2df8.jpg)

## Wiring Up the Tool Functions

Next, you need to update the `run_tool` function to handle the new tool names. Add two additional conditional branches:

```
def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    elif tool_name == "set_reminder":
        return set_reminder(**tool_input)
    elif tool_name == "add_duration_to_datetime":
        return add_duration_to_datetime(**tool_input)
    else:
        raise Exception(f"Unknown tool name: {tool_name}")
```

![](../../_assets/image/4c9d318a6081611a731f.jpg)

## Testing the Complete System

With all tools connected, you can now test complex workflows that require multiple tool calls. For example, asking Claude to "Set a reminder to go to the doctor. The appointment is in 100 days" will trigger a sequence of operations:

1. Get today's date using `get_current_datetime`
2. Add 100 days to that date using `add_duration_to_datetime`
3. Create the reminder using `set_reminder`

![](../../_assets/image/2f6e3d2cd5d47a113f04.jpg)

Claude automatically breaks down the request into logical steps and explains its plan before executing each tool call. The output shows the complete workflow, including the calculated future date and confirmation of the reminder being set.

## Key Takeaway

Once you have the foundational tool use infrastructure in place, adding new tools requires just two simple steps: including the schema in your tools array and adding a case to handle the tool name in your routing function. The initial setup might feel complex, but scaling to multiple tools becomes very manageable.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/9c37758c711d5c723241.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — आपको याद होगा कि इस परियोजना का मूल लक्ष्य इसमें जोड़ना था तीन अलग-अलग उपकरण, और अभी हमने केवल एक ही किया है, बस वर्तमान तिथि और समय प्राप्त करें। तो अब इस वीडियो में, हम उन दो शेष उपकरणों को जोड़ने जा रहे हैं, तिथि में अवधि जोड़ें समय और एक अनुस्मारक सेट करें। अब मैंने पहले ही इन अन्य दो के कार्यान्वयन प्रदान कर दिए हैं आपके लिए कार्य, JSON स्कीमा स्पेक्स के साथ, बस हमें बहुत समय बचाने के लिए बहुत टाइपिंग जो हम करेंगे जरूरत है। तो आइए एक नज़र डालते हैं कि हम इन अतिरिक्त को कैसे जोड़ेंगे उनके साथ कार्य JSON स्कीमा स्पेक्स। अब एक अनुस्मारक के रूप में, मुझे पहले से ही मिल गया है इनके अंदर कार्यान्वित पहले के कोड सेल में से एक। तो यहाँ तिथि में अवधि जोड़ना है

**00:36** — समय। और फिर अगर आप स्क्रॉल करते हैं थोड़ा नीचे, एक सेट रिमाइंडर है। यह बस प्रिंट करता है टाइमस्टैम्प और कुछ सामग्री। तो यहाँ कोई वास्तविक अनुस्मारक प्रणाली नहीं है, लेकिन आप इस तरह से कर सकते हैं कुछ अलग कल्पना करो तरीके जिनमें हम इसे लागू कर सकते हैं। और फिर उसके नीचे, मौजूदा स्कीमा, यहाँ तिथि समय स्कीमा में अवधि जोड़ना है। और फिर अंत में, सेट रिमाइंडर स्कीमा। तो फिर से, हमें वास्तव में बस कुछ स्थानों को छूना है इन स्कीमा में और हमारे रन टूल्स फ़ंक्शन के लिए वास्तविक टूल फ़ंक्शन को वायर करें। तो चलो शुरू करते हैं। चरण एक, मैं रन वार्तालाप फ़ंक्शन खोजने जा रहा हूँ। यहाँ यह है

**01:14** — यहीं, और मैं उन दो अतिरिक्त स्कीमा को जोड़ने जा रहा हूँ जो हमने अभी देखे हैं। तो मेरे पास अवधि जोड़ें तिथि समय स्कीमा और सेट रिमाइंडर स्कीमा के लिए। फिर इसके ठीक ऊपर वाले सेल में, जहाँ हमारे पास सभी उपकरण हैं कोड चल रहा है, मुझे रन टूल फ़ंक्शन मिलेगा। और हमें दो जोड़ने की जरूरत है इस यदि कथन में अतिरिक्त मामले उस स्थिति को संभालने के लिए जहाँ क्लाउड ने उन दो अतिरिक्त का उपयोग करने के लिए कहा कार्य जो हम अभी कर रहे थे देख रहे हैं। तो एक होगा एल अगर टूल का नाम सेट रिमाइंडर है। और अगर

**01:55** — ऐसा है, तो मैं सेट रिमाइंडर को कॉल करने के लिए एक रिटर्न करने जा रहा हूँ। और फिर एल अगर टूल नाम, तिथि में अवधि जोड़ें समय। और अगर ऐसा है, तो हम उपयुक्त फ़ंक्शन को कॉल करेंगे। और बस इतना ही होना चाहिए। तो अब मैं यह सुनिश्चित करने जा रहा हूँ कि मैं सेल को फिर से चलाऊँ . मैं नीचे स्क्रॉल करूँगा। मैं यह सुनिश्चित करूँगा कि मैं रन वार्तालाप चलाऊँ। और अब हमें सक्षम होना चाहिए पूरी प्रक्रिया का परीक्षण करें एक अनुस्मारक सेट करने का। तो मैं कहने जा रहा हूँ कि जाने के लिए एक अनुस्मारक सेट करें

**02:31** — डॉक्टर। नियुक्ति 100 दिनों में है। और इसे चलाओ। अब मैं यहाँ एक दर सीमा में आ सकता हूँ बल्कि जल्दी, क्योंकि वर्तमान में, मेरे पास काफी कम सेवा कोटा है। लेकिन मुझे चाहिए कम से कम एक देखने में सक्षम हो यहाँ कुछ कदम। ध्यान दें कि क्लाउड हमें कैसे दे रहा है इसे क्या करने की आवश्यकता है इसकी एक शानदार योजना। तो यह आज की तारीख प्राप्त करने का प्रयास करने जा रहा है। और वह तरह का इन दोनों के बीच होता है संदेश। हम इसे मुद्रित नहीं देखते हैं, लेकिन ऐसा होता है। फिर क्लाउड कहता है, मुझे 100 दिन जोड़ने की जरूरत है। तो यह तिथि समय में अवधि जोड़ें का उपयोग करने जा रहा है। और फिर अंत में, यह सेट रिमाइंडर को कॉल करता है

**03:08** — फ़ंक्शन भी। और इसलिए हम सही ढंग से यहाँ देखते हैं, सेटिंग मेरी वर्तमान तिथि से 100 दिनों के लिए निम्नलिखित अनुस्मारक । डॉक्टर की नियुक्ति पर जाएं। और बस इतना ही। तो जैसा कि आप देख सकते हैं, एक बार जब हम लिख लेते हैं उपकरण उपयोग को लागू करने के लिए उस तरह का आधार कोड, जोड़ना अतिरिक्त उपकरण वास्तव में हैं, वास्तव में आसान और सीधा। यह सिर्फ इतना है कि पहला छोटा सा है थोड़ा चुनौतीपूर्ण। और मुझे उम्मीद है कि आपने इस अंदर पहले अपना धैर्य नहीं खोया मॉड्यूल जब हमें जाना था उन सभी अलग-अलग संदेशों और भाग हैंडलिंग सामान पर।

[← Precedente](036-multi-turn-conversations-with-tools.md) · [Successiva →](038-batch-tool-use.md)
