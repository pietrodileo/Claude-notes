# Tool functions

[← Indice del corso](../README.md)

**Sezione:** Tool use · **Lezione 31 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276757) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Building tools for Claude requires solving several challenges that aren't immediately obvious. When you want Claude to set reminders for future dates, you quickly discover that while Claude knows the current date, it doesn't always know the exact time, struggles with complex date arithmetic, and has no built-in way to actually set reminders.

![](../../_assets/image/faa58a5bb7c8cb97180b.png)

The solution is to create custom tools that handle these specific tasks. For a reminder system, you'll need three separate tools: one to get the current date and time, another to add durations to dates, and a third to actually set the reminder.

## Why This Is Challenging

Claude has some limitations when it comes to time-based tasks:

- Claude might know the current date, but not the exact time
- Claude doesn't always handle time-based addition well, especially when looking many days into the future
- Claude doesn't know how to set a reminder

![](../../_assets/image/9041ff0ee00ba70ea747.png)

## The Tools You Need

To solve these problems, you'll create three dedicated tools:

- **Get the current date time** - Claude needs to know the current date and time
- **Add duration to date time** - Claude isn't perfect with date time addition
- **Set a reminder** - Need a way to set a reminder

![](../../_assets/image/b6221de331fbeea3d452.png)

## How Tool Functions Work

The tool system follows a specific flow between your server and Claude. You write functions that Claude can call when it needs additional information, and Claude receives the results to help formulate its response.

![](../../_assets/image/8571747c0fd0119c524f.png)

The process involves several steps: writing the tool function, creating a JSON schema specification, calling Claude with that schema, running the tool when Claude requests it, and providing the results back to Claude.

![](../../_assets/image/b7ce0aece3c35afb187f.png)

## Writing Tool Functions

Tool functions are plain Python functions that get executed when Claude decides it needs additional information to help the user. Here's how to write them effectively:

### Best Practices

- Use well-named, descriptive arguments (this becomes important later)
- Validate the inputs, raising an error if they fail validation
- Return meaningful errors - Claude will try to call your function a second time if it gets an error

![](../../_assets/image/315488d4533e480d9089.png)

## Creating Your First Tool

Let's start with the simplest tool - getting the current date and time. This function takes a date format parameter and returns the current timestamp:

```
from datetime import datetime, timedelta

def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    return datetime.now().strftime(date_format)
```

This function is straightforward but follows the key principles: it has a descriptive name, takes a well-named parameter with a sensible default, and returns exactly what it promises.

## JSON Schema Specification

Once you have your function, you need to write a JSON Schema that describes it to Claude. This schema tells Claude what arguments the function requires and helps it understand when and how to use the tool.

![](../../_assets/image/54c889878338932fb2d4.png)

The JSON Schema serves two purposes: it helps Claude understand what arguments your function requires, and it's not just an LLM concept - JSON Schema is commonly used for data validation across many programming contexts. There are plenty of online tools to help you generate schemas.

### Schema Best Practices

- Explain what the tool does, when to use it, and what it returns
- Aim for 3 to 4 sentences in your descriptions
- Provide detailed descriptions for parameters

With your tool function written and schema defined, you're ready to integrate it with Claude and start building more sophisticated AI interactions that can handle real-world tasks like setting reminders.

#### Downloads

- [001_tools.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276757)
- [002_tools_complete.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276757)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/725c5a82f9221a4739e7.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — उपकरणों के बारे में अधिक जानने के लिए, हम अपने लिए एक छोटा सा लक्ष्य निर्धारित करने जा रहे हैं। यह एक छोटी सी परियोजना होने जा रही है जिसे हम एक जुप के अंदर लागू करते हैं यटर नोटबुक। हम क्लाउड को यह सिखाने की कोशिश करने जा रहे हैं कि रिमाइंडर कैसे सेट करें जो घटित होते हैं भविष्य में किसी समय पर। इसके लिए हमें कई अलग-अलग उपकरणों को लागू करने की आवश्यकता होगी। और अभी के लिए, हम एक समय में केवल एक उपकरण पर ध्यान केंद्रित करने जा रहे हैं, लेकिन बस इतना जान लें कि हमें अंततः इससे निपटना होगा कई उपकरण। तो मैं अंततः क्लाउड को एक संदेश भेजने में सक्षम होना चाहता हूं कुछ इस तरह "मेरे डॉक्टर की नियुक्ति के लिए एक रिमाइंडर सेट करें, यह एक सप्ताह बाद है गुरुवार।" और मैं चाहता हूं कि क्लाउड कुछ इस तरह प्रतिक्रिया दे, "ठीक है, मैं आपको उस समय पर याद दिलाऊंगा।"

**00:36** — जब आप पहली बार इस कार्य को देखते हैं, तो आपको लग सकता है कि यह वास्तव में लगता है आसान, लेकिन पता चला है कि वास्तव में कई अलग-अलग चुनौतियाँ हैं जिसे हमें हल करने की आवश्यकता होगी, और हम उन सभी को हल करने जा रहे हैं उपकरणों के उपयोग के माध्यम से। तो विशेष रूप से, क्लाउड को वर्तमान तिथि पता है। दूसरे शब्दों में, यदि आप अभी एक प्रॉम्प्ट खोलते हैं, तो आप उससे पूछ सकते हैं वर्तमान तिथि क्या है, और यह आपको बिल्कुल सही उत्तर देगा। हालाँकि, क्लाउड को हमेशा दिन का सही समय नहीं पता होता है। इसलिए यदि हम क्लाउड से कुछ ऐसा करने के लिए कहें, "अभी से 24 घंटे बाद के लिए एक रिमाइंडर सेट करें, यह उम्मीद करते हुए कि यह ठीक 24 होगा घंटे," क्लाउड को वास्तव में नहीं पता कि अभी से 24 घंटे बाद वास्तव में क्या है क्योंकि

**01:13** — इसे वर्तमान समय नहीं पता है। दूसरा, क्लाउड हमेशा समय-आधारित जोड़ को पूरी तरह से नहीं संभालता है . इसलिए यदि मैं इससे पूछूं, 13 जनवरी, 1973 से 379 दिन क्या हैं, क्लाउड अक्सर आपको सही उत्तर देगा, लेकिन कभी-कभी यह उस जोड़ को गलत कर देगा। और अंत में, क्लाउड को यह नहीं पता कि रिमाइंडर सेट करने का क्या मतलब है . इसे इसका कोई अंदाजा नहीं है। यह वैचारिक रूप से जानता है कि रिमाइंडर सेट करना क्या है, लेकिन क्लाउड के अंदर भविष्य में रिमाइंडर सेट करने के लिए कोई तंत्र नहीं है अनुस्मारक। इन प्रत्येक मुद्दों को हल करने के लिए, हम एक समर्पित उपकरण बनाने जा रहे हैं।

**01:49** — तो हमारे पास यहाँ तीन मुद्दे हैं। हम एक समय में तीन अलग-अलग उपकरण बनाने जा रहे हैं। यहाँ प्रत्येक उपकरण क्या करने जा रहा है। हमारे पास एक बहुत ही सरल उपकरण होने जा रहा है जिसे हम प्राप्त करने जा रहे हैं साथ शुरू किया। इसका एकमात्र काम वर्तमान तिथि समय प्राप्त करना है। तो इसका मतलब है वर्तमान तिथि और समय। दूसरा उपकरण जो हम बनाएंगे वह एक तिथि समय में एक अवधि जोड़ देगा। तो यह हमें कुछ ऐसा कहने की अनुमति देगा, वर्तमान तिथि लें और उसमें 20 दिन जोड़ें और परिणामी क्या होगा दिन हो। और फिर अंत में, हम एक रिमाइंडर सेटिंग टूल भी बनाएंगे। और फिर अंत में, हम एक रिमाइंडर सेटिंग टूल भी बनाएंगे। पहला उपकरण जिसे हम बनाने और परीक्षण करने जा रहे हैं वह है गेट

**02:26** — वर्तमान तिथि समय उपकरण। इनमें से एक को बनाने में कई अलग-अलग चरण शामिल हैं उपकरण और मैंने उन सभी को इस आरेख के शीर्ष पर सूचीबद्ध किया है। तो अभी चरण एक, एक उपकरण फ़ंक्शन लिखना। यदि हम वापस उस आरेख पर जाते हैं जिसे हमने पहले देखा था। हम वर्तमान में यहां इस चरण में हैं जहां हम लिखने जा रहे हैं एक समारोह जिसे अंततः किसी समय हमारे सर्वर पर कॉल किया जाएगा। तो इन टूल फ़ंक्शंस के लिए, हम एक सादा पायथन लिखने जा रहे हैं समारोह और इसे किसी समय स्वचालित रूप से कॉल किया जाएगा। इन कार्यों के आसपास कई सर्वोत्तम अभ्यास हैं जिसके बारे में हम बहुत जल्द जानेंगे।

**03:02** — लेकिन अभी के लिए, आइए अपनी जुपिटर नोटबुक पर चलते हैं और इस वर्तमान तिथि समय फ़ंक्शन को प्राप्त करना शुरू करें। और फिर से, इसे एक साथ रखना हमारे लिए वास्तव में आसान होने वाला है। ठीक है, तो वापस यहाँ। मैं एक नई नोटबुक के अंदर हूं और मैंने इसे 001 टूल्स कहा है। इसमें बहुत परिचित कोड है। मैं वास्तव में आपको इस प्रति को डाउनलोड करने या उस प्रकार की अनुशंसा करूंगा स्टार्टर संस्करण इस नोटबुक का ध्यान रखें क्योंकि मैंने एक लंबा जोड़ा है नीचे समारोह बस हमें बहुत सारा समय बचाने के लिए। इसे तिथि में अवधि जोड़ना कहा जाता है। यह बाद में हमारे महत्वपूर्ण कार्यों में से एक होने जा रहा है। लेकिन जैसा कि आप देख सकते हैं, इसके लिए बहुत सारा कोड है।

**03:39** — इसलिए मैं नहीं चाहता था कि आपको यह सब खुद लिखना पड़े। तो सुनिश्चित करें कि आप नोटबुक का यह प्रकार का स्टार्टर संस्करण डाउनलोड करें। नोटबुक। मैं एक नया सेल जोड़ने जा रहा हूं और हम तुरंत शुरू करने जा रहे हैं हमारे उपकरण फ़ंक्शन को लागू करने के लिए। तो यह एक फ़ंक्शन है जिसे किसी समय स्वचालित रूप से कॉल किया जाएगा समय में। मैं इसे वर्तमान तिथि समय प्राप्त करना कहने जा रहा हूं। मैं तिथि प्रारूप का एक तर्क लेने जा रहा हूं और मैं इसे प्रतिशत कैपिटल वाई प्रतिशत का डिफ़ॉल्ट मान दूंगा लोअरकेस एम प्रतिशत डी।

**04:14** — और फिर थोड़ा और प्रतिशत कैपिटल एच प्रतिशत कैपिटल एम प्रतिशत कैपिटल एस। फिर यहाँ अंदर, मैं दिनांक समय डॉट अब एसडीआरएफ समय वापस करने जा रहा हूँ। और मैं उस तिथि प्रारूप स्ट्रिंग में डालूंगा। फिर मैं इसे वर्तमान कॉल करके बहुत जल्दी परीक्षण करने जा रहा हूं तिथि समय। और निश्चित रूप से, वहाँ हम जाते हैं। वहाँ मेरा तिथि समय है। जब भी हम इन टूल फ़ंक्शंस को लिखते हैं, तो कुछ सर्वोत्तम अभ्यास। मैं वास्तव में आपको सबसे पहले और सबसे महत्वपूर्ण रूप से पालन करने की सलाह देता हूं . मैं वास्तव में आपको अच्छी तरह से नामित और वर्णनात्मक तर्कों का उपयोग करने की सलाह देता हूं।

**04:52** — आप बाद में देखेंगे कि यह कदम वास्तव में महत्वपूर्ण है। दूसरा, यदि संभव हो, तो फ़ंक्शन में पास किए गए इनपुट को मान्य करें समारोह और यदि वे सत्यापन में विफल होते हैं तो एक त्रुटि उत्पन्न करें। तो दाईं ओर इस मौसम प्राप्त करने के उदाहरण के मामले में, यदि हमें एक खाली स्थान मिलता है, तो बस एक खाली स्ट्रिंग, खैर, यह शायद एक गलती है। हम वास्तव में अज्ञात स्थान के लिए मौसम नहीं प्राप्त कर सकते हैं। तो हम तुरंत एक त्रुटि उत्पन्न करना चाह सकते हैं और बस कह सकते हैं, क्षमा करें, लेकिन हमारे विशेष मामले में स्थान खाली नहीं हो सकता वर्तमान तिथि समय फ़ंक्शन प्राप्त करने के साथ। हम यह सुनिश्चित करने के लिए बस तिथि प्रारूप इनपुट को मान्य कर सकते हैं कि यह है एक स्ट्रिंग। लेकिन उससे परे, तकनीकी रूप से हम यहां कोई भी स्ट्रिंग डाल सकते हैं

**05:29** — और सब कुछ ठीक हो जाएगा। और ऐसे परिदृश्य हैं जहां आप इस तरह की स्ट्रिंग की अनुमति देना चाहेंगे यह। इसलिए मैं इनपुट को सख्ती से मान्य करने की कोशिश करने में थोड़ा झिझक महसूस करूंगा इनपुट स्ट्रिंग इस विशेष मामले में। खैर, हमने अपना पहला टूल फ़ंक्शन एक साथ रखा है। आइए बस एक पल में वापस आएं और समझें कि कैसे लिखना है इस उपकरण फ़ंक्शन का वर्णन करने के लिए एक JSON स्कीमा स्पेक।

[← Precedente](030-introducing-tool-use.md) · [Successiva →](032-json-schema-for-tools.md)
