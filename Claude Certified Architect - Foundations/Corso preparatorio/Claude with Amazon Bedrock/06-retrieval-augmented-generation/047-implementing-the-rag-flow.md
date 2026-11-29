# Implementing the RAG flow

[← Indice del corso](../README.md)

**Sezione:** Retrieval Augmented Generation · **Lezione 47 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276781) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

This walkthrough demonstrates the complete RAG (Retrieval-Augmented Generation) implementation using a practical example. We'll build a vector database from scratch and execute all five steps of the RAG workflow using a sample report document.

## Setting Up the Vector Database

The implementation uses a custom `VectorIndex` class that handles storing embeddings and performing similarity searches. This class provides the core functionality we need for our vector database operations.

## The Five-Step RAG Implementation

### Step 1: Chunk the Text by Section

First, we load and chunk our source document using the same section-based chunking approach from earlier:

```
with open("./report.md", "r") as f:
    text = f.read()

chunks = chunk_by_section(text)
```

This breaks our report into logical sections that can be processed independently.

### Step 2: Generate Embeddings for Each Chunk

Next, we create embeddings for every chunk using a list comprehension:

```
embeddings = [generate_embedding(chunk) for chunk in chunks]
```

This step involves multiple API calls, so it takes some time to complete. Each chunk gets converted into a numerical vector representation.

### Step 3: Store Embeddings in the Vector Database

Now we create our vector store and populate it with both embeddings and their associated text:

```
store = VectorIndex()

for embedding, chunk in zip(embeddings, chunks):
    store.add_vector(embedding, {"content": chunk})
```

The key insight here is that we store both the embedding and the original text. Just getting back a list of numbers isn't useful - we need the actual text content that corresponds to those embeddings. This metadata allows us to retrieve meaningful results later.

### Step 4: Generate User Query Embedding

When a user asks a question, we convert it to the same embedding format:

```
user_embedding = generate_embedding("What did the software engineering dept do last year?")
```

This creates a vector representation of the user's question that can be compared against our stored embeddings.

### Step 5: Search and Retrieve Relevant Chunks

Finally, we search our vector store to find the most similar content:

```
results = store.search(user_embedding, 2)

for doc, distance in results:
    print(distance, "\n", doc["content"][0:200], "\n")
```

This returns the two most relevant chunks along with their cosine distance scores. Lower distances indicate higher similarity.

![](../../_assets/image/f0f0af88f23e223a78a4.png)

## Understanding the Results

The search returns results ranked by relevance. In our example, the software engineering section had the lowest distance (0.71), making it the most relevant match. The methodology section came second with a distance of 0.72.

The distance metric helps you understand how confident the system is about the relevance of each result. Closer distances mean better matches to the user's query.

## Why Store Text with Embeddings

A crucial design decision is storing the original text alongside each embedding. Without this, you'd only get back arrays of numbers, which aren't useful for generating responses. By including the source text, you can immediately use the retrieved chunks to provide context for your language model.

This completes the core RAG workflow, though there are additional optimizations and improvements that can enhance performance in real-world scenarios.

#### Downloads

- [003_vectordb_completed.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276781)
- [003_vectordb.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276781)
- [report.md
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276781)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/8a7b6bb79864bd87600e.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — अब जब हम पूरे रैग फ्लो को समझ गए हैं, तो हम एक उदाहरण के माध्यम से चलेंगे एक और नोटबुक के अंदर जिसे 003 वेक्टर डीबी कहा जाता है। तो इस नोटबुक में, मैंने एक का नमूना कार्यान्वयन प्रदान किया है वेक्टर डेटाबेस, और मैंने इसे क्लास वेक्टर इंडेक्स कहा है यहीं पर। यदि आप चाहें, तो इसे देखने के लिए स्वतंत्र महसूस करें, लेकिन मैं चलूँगा हर चीज के माध्यम से जिसकी आपको इसके बारे में समझने की आवश्यकता है। अब, इस नोटबुक में, हम पूरे रैग के माध्यम से चलेंगे पांच अलग-अलग चरणों को लागू करके प्रवाह पांच समान चरण जिनके बारे में हमने अभी पिछले में बात की थी वीडियो। तो चलिए शुरू करते हैं। चरण संख्या एक, मैंने पहले ही फ़ाइल खोल दी है और टेक्स्ट पढ़ लिया है विशेष रूप से इससे

**00:35** — हमारी रिपोर्ट.एमडी फ़ाइल, जो इसी के समान निर्देशिका में होनी चाहिए नोटबुक। तो चरण एक में, हम टेक्स्ट को अनुभाग द्वारा विभाजित करने जा रहे हैं। मैंने पहले ही इसमें एक फ़ंक्शन जोड़ दिया है जो इसमें मदद करेगा। तो वही चंक बाय सेक्शन फंक्शन जो हमारे पास पहले था। तो अपनी चंकिंग प्रक्रिया करने के लिए, मैं कहूँगा कि चंक्स चंक बाय सेक्शन है और उस सभी टेक्स्ट को पास करें। और अब बस चीजों का परीक्षण करने के लिए और यह सुनिश्चित करने के लिए कि मेरे पास सब कुछ है सही ढंग से काम कर रहा है, मैं लगभग दो पर चंक्स को प्रिंट करने का प्रयास करें, और मुझे एक प्रिंटआउट देखना चाहिए विषय सूची। और फिर अगर मैं तीन पर जाता हूं, तो मुझे अगला सेक्शन नीचे देखना चाहिए और

**01:14** — फिर अगला सेक्शन और इसी तरह। अगला, आइए चरण दो का ध्यान रखें। तो चरण दो में, हम सभी अलग-अलग चंक्स के माध्यम से लूप करने जा रहे हैं जिसे हमने अभी बनाया है और प्रत्येक के लिए एक एम्बेडिंग उत्पन्न करें। तो उसके लिए, मैं कहूँगा कि एम्बेडिंग जेनरेट एम्बेडिंग है और मैं पास करूँगा चंक इन चंक्स के लिए चंक में। चंक्स। हमने थोड़ी देर पहले जेनरेट एम्बेडिंग फ़ंक्शन देखा था। वह सारा फ़ंक्शन बस थोड़ा सा टेक्स्ट लेगा और एम्बेडिंग उत्पन्न करें इसके लिए। तो अगर मैं इसे चलाता हूं, तो इसे वास्तव में निष्पादित करने में थोड़ा समय लगेगा क्योंकि हम बना रहे हैं

**01:49** — टेक्स्ट के प्रत्येक चंक के लिए एक एपीआई अनुरोध। और अगर मैं चाहता तो, मैं निश्चित रूप से एम्बेडिंग को भी प्रिंट कर सकता था यह सत्यापित करने के लिए शून्य कि हाँ, हमें वास्तव में एम्बेडिंग मिल गई। हाँ, वे वहीं हैं। अब चरण तीन में, हम अपना वेक्टर स्टोर बनाने जा रहे हैं और स्टोर करने जा रहे हैं ये सभी अलग-अलग इसके अंदर एम्बेडिंग। तो मैं वेक्टर इंडेक्स का एक उदाहरण बनाने जा रहा हूँ, जैसे। और वह मैं उन सभी एम्बेडिंग के माध्यम से लूप करने जा रहा हूं जिन्हें हमने अभी बनाया है और प्रत्येक को जोड़ें उन्हें एक-एक करके इस स्टोर में। तो हम कहेंगे कि एम्बेडिंग और चंक के लिए, और मैं एक साथ ज़िप करने जा रहा हूँ

**02:27** — एम्बेडिंग और चंक्स। और फिर उनमें से प्रत्येक के लिए, मैं एम्बेडिंग का एक वेक्टर जोड़ने जा रहा हूं और फिर एक शब्दकोश चंक की सामग्री के साथ। तो मुझे समझाएं कि मैं यह बिल्कुल क्यों कर रहा हूं। हम ज़िप ऑपरेशन क्यों कर रहे हैं, हम इस अतिरिक्त को क्यों शामिल कर रहे हैं यहाँ शब्दकोश? जैसा कि हमने अभी चर्चा की, अंततः किसी समय, हम जा रहे हैं हमारे वेक्टर तक पहुँचने के लिए डेटाबेस और सभी अलग-अलग संबंधित एम्बेडिंग की एक सूची वापस दें इनपुट के लिए। अब जब हमें यहाँ यह सूची वापस मिल जाती है, तो केवल संख्या प्राप्त करना अपने आप से, बस हो रहा है एम्बेडिंग वास्तव में हमारे लिए उपयोगी नहीं है क्योंकि एम्बेडिंग, यह

**03:03** — वास्तव में बहुत कुछ नहीं है आप और मेरे जैसे डेवलपर्स के लिए अर्थ। हम वास्तव में उस एम्बेडिंग से जुड़े टेक्स्ट की परवाह करते हैं। तो आमतौर पर जब भी आप इन अलग-अलग एम्बेडिंग को अंदर स्टोर करते हैं आपका वेक्टर डेटाबेस, आप उस चंक से टेक्स्ट भी शामिल करने जा रहे हैं जिससे एम्बेडिंग उत्पन्न हुई थी से, या कम से कम चंक की आईडी। कम से कम आपको मूल चंक टेक्स्ट पर वापस इंगित करने के लिए कुछ। तो इस मामले में, मैं मूल चंक टेक्स्ट को साथ में शामिल करने जा रहा हूँ प्रत्येक एम्बेडिंग के साथ। फिर से, बस इसलिए जब हम बाद में लुकअप करते हैं, और मुझे वापस मिल जाता है सबसे समान चंक्स, मुझे वह वास्तविक टेक्स्ट मिल गया है जिसकी मैं तलाश कर रहा हूं। ठीक है, मैं इसे चलाने जा रहा हूं और इसमें बस एक पल लगना चाहिए।

**03:43** — और अब चरण चार, तो यह कुछ समय बाद होगा, अंततः एक उपयोगकर्ता एक पूछने वाला है सवाल। तो अब हम इसके लिए एक एम्बेडिंग उत्पन्न करना चाहते हैं। तो हम कहेंगे कि उपयोगकर्ता एम्बेडिंग जेनरेट एम्बेडिंग होगी। और मेरा सवाल यहाँ, मैं एक सादे स्ट्रिंग के रूप में पास करने जा रहा हूँ। मैं कुछ ऐसा कहूँगा, सॉफ्टवेयर इंजीनियरिंग विभाग ने पिछले साल क्या किया था साल? तो एम्बेडिंग प्राप्त करें। और अब अंत में, यहाँ हम अपने प्रासंगिक दस्तावेज़ों को खोजने जाते हैं। तो मैं एम्बेडिंग के साथ स्टोर खोजना चाहता हूं। और मैं दो सबसे प्रासंगिक चंक्स ढूंढना चाहता हूं, न कि केवल सबसे अधिक

**04:20** — प्रासंगिक। मैं दो चंक्स प्राप्त करना चाहता हूं जो इस के लिए सबसे प्रासंगिक प्रतीत होते हैं यहाँ प्रश्न। तो उसके लिए, मैं एक परिणाम स्टोर डॉट सर्च करूँगा, मैं पास करने जा रहा हूँ उपयोगकर्ता एम्बेडिंग। और मैं यहाँ दो का एक और तर्क पास करने जा रहा हूँ, क्योंकि मैं चाहता हूँ दो खोजें सबसे प्रासंगिक चंक्स। और फिर मैं परिणामों में दस्तावेज़ और दूरी के लिए प्रिंट करूँगा, मैं जा रहा हूँ दूरी को प्रिंट करने के लिए, एक नई पंक्ति, और फिर दस्तावेज़ों की सामग्री, और क्योंकि प्रत्येक चंक

**04:55** — यहाँ वास्तव में, वास्तव में है बड़ा, मैं केवल पहले 200 अक्षरों को प्रिंट करने जा रहा हूं, और फिर एक और नई पंक्ति इस तरह। और मैं इसे चलाऊँगा, और यह हमारा परिणाम है। तो हमें अनुभाग दो अपना सर्वश्रेष्ठ परिणाम मिलता है। हम यहाँ कोसाइन दूरी भी देखते हैं। तो यह 0.71 है। और अगला सबसे करीबी चंक 0.72 पर है, और वह कार्यप्रणाली थी अनुभाग। तो ये वे दो चंक्स थे जो सबसे प्रासंगिक पाए गए उपयोगकर्ता क्वेरी जिसे हमने अभी प्रस्तुत किया। ठीक है, तो यह हमारी पूरी रैग वर्कफ़्लो है। अब यह सब काम करता है, लेकिन एक या दो परिदृश्य ऐसे हैं जहाँ सब कुछ ठीक से काम नहीं करता है

**05:32** — जैसा कि अपेक्षित था। तो अभी भी कुछ सुधार हैं जिन्हें हम इसमें जोड़ सकते हैं हमारी वर्कफ़्लो, और आइए बस एक पल में उन पर चर्चा करना शुरू करें।

[← Precedente](046-the-full-rag-flow.md) · [Successiva →](048-bm25-lexical-search.md)
