# The full RAG flow

[← Indice del corso](../README.md)

**Sezione:** Retrieval Augmented Generation · **Lezione 46 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276774) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Now that we've covered the basics of RAG, text chunking, and embeddings, let's walk through the complete RAG pipeline step by step. This detailed example will show you exactly how all the pieces fit together in a real implementation.

## Step 1: Chunk Your Source Text

First, we take our source document and break it into manageable chunks. For this example, we'll use two simple text sections:

- Section 1: Medical Research - "This year saw significant strides in our understanding of XDR-47, a 'bug' we have not seen before."
- Section 2: Software Engineering - "This division dedicated significant effort to studying various infection vectors in our distributed systems"

## Step 2: Generate Embeddings

Next, we convert each text chunk into numerical embeddings. To make this concept clear, let's imagine we have a perfect embedding model that always returns exactly two numbers, and we know what each number represents:

![](../../_assets/image/0c82851ceae207750cd5.png)

In our imaginary model:

- First number: How much the text talks about the medical field
- Second number: How much the text talks about software engineering

So our medical research section gets an embedding of `[0.97, 0.34]` - very medical, somewhat software-related due to the word "bug". The software engineering section gets `[0.30, 0.97]` - very software-focused, but "infection vectors" has medical connotations.

## Normalization

Before storing these embeddings, they go through a normalization process that scales each vector to have a magnitude of 1.0. This is typically handled automatically by your embedding API, but it's important to understand that it happens.

![](../../_assets/image/7815fc334b40cb042d6c.png)

After normalization, our embeddings become `[0.944, 0.331]` and `[0.295, 0.955]`. We can visualize these on a unit circle where each point lies exactly on the circle's edge.

![](../../_assets/image/6c5d5d1d00351fa35507.png)

## Step 3: Store in Vector Database

The normalized embeddings get stored in a vector database - a specialized database optimized for storing, comparing, and searching through long lists of numbers like our embeddings.

![](../../_assets/image/9799027e469f0731f89a.png)

At this point, we pause. All the work so far has been preprocessing that happens ahead of time. Now we wait for a user to submit a query.

## Step 4: Process User Query

When a user asks a question like "I'm curious about the company. In particular, what did the software engineering dept do this year?", we run their query through the same embedding model.

![](../../_assets/image/3ea1ca9fbd99735ec84f.png)

This query gets embedded as `[0.1, 0.89]` - low medical score, high software engineering score. After normalization, it becomes `[0.112, 0.993]`.

## Step 5: Find Similar Embeddings

Now we ask the vector database: "Find the stored embedding that's closest to this user query embedding." The database returns the software engineering section because it's the most similar.

![](../../_assets/image/ae370d44077effdf4007.png)

## How Similarity Works: Cosine Similarity

The vector database uses cosine similarity to determine which embeddings are most similar. This measures the cosine of the angle between two vectors.

![](../../_assets/image/a819d7a78497af4a205a.png)

Key points about cosine similarity:

- Results range from -1 to 1
- Values close to 1 mean very similar
- Values close to 0 mean perpendicular (unrelated)
- Values close to -1 mean completely opposite

The calculation uses the dot product formula: `cos(a) = (A · B) / (||A|| · ||B||)`

![](../../_assets/image/85422ca41eb458b0c154.png)

In our example, the user query has a cosine similarity of 0.983 with the software engineering chunk and only 0.398 with the medical research chunk. The software engineering chunk is clearly the better match.

## Cosine Distance

You'll often see "cosine distance" in vector database documentation. This is simply `1 - cosine similarity`, which gives us an easier-to-interpret number where:

- Values close to 0 mean high similarity
- Larger values mean less similarity

## Step 6: Build the Final Prompt

Finally, we take the user's question and the most relevant text chunk we found, then combine them into a prompt for Claude:

![](../../_assets/image/57d48d30867162d38a02.png)

The prompt includes both the user's question and the relevant context from our document, allowing Claude to provide an informed answer based on the specific information in our knowledge base.

## The Complete Flow

That's the entire RAG pipeline from start to finish:

1. Chunk source documents
2. Generate embeddings for each chunk
3. Store embeddings in a vector database
4. When a user asks a question, embed their query
5. Find the most similar stored embeddings using cosine similarity
6. Add the relevant chunks to a prompt with the user's question
7. Send the enhanced prompt to Claude for a response

Understanding this process and the math behind it will help you work effectively with vector databases and debug issues when your RAG system isn't returning the results you expect.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/ebe6a8bf059f7d9cf7ed.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — इस मॉड्यूल में इस बिंदु पर, मैंने आपको एक उच्च-स्तरीय अवलोकन दिया है कि वह रैग पाइपलाइन कैसे काम करती है। हमने टेक्स्ट चंकिंग के बारे में थोड़ी बात की है और हमें बस एक टेक्स्ट एम्बेडिंग का स्वाद मिला है। तो अब हम इन तीन अलग-अलग विषयों को लेने जा रहे हैं, रैग प्रक्रिया का हमारा उच्च स्तरीय अवलोकन, टेक्स्ट एम्बेडिंग और टेक्स्ट चंकिंग, और हम उन सभी को मर्ज करने जा रहे हैं और वास्तव में समझने जा रहे हैं पूरी रैग पाइपलाइन। तो हम एक पूरी रैग से गुजरने जा रहे हैं उदाहरण और एक के माध्यम से जाना बहुत विस्तार से और वास्तव में सब कुछ कदम से कदम समझें। तो चलो इस पर आते हैं। चरण संख्या एक, पहले की तरह, हम कुछ स्रोत दस्तावेज़ लेंगे और इसे अलग-अलग टुकड़ों में विभाजित करेंगे पाठ का। तो इस उदाहरण के लिए, मैं मान लूंगा कि मेरे पास सिर्फ दो टुकड़े हैं

**00:37** — यहाँ पाठ का, बस अनुभाग एक, चिकित्सा अनुसंधान और अनुभाग दो, सॉफ्टवेयर इंजीनियरिंग। चरण दो , हम उत्पन्न करने जा रहे हैं पाठ के इन विभिन्न टुकड़ों में से प्रत्येक के लिए एम्बेडिंग। अब इसमें उदाहरण, हम नाटक करने जा रहे हैं कि हमारे पास यह काल्पनिक सुपर परफेक्ट एम्बेडिंग मॉडल है। और यह एम्बेडिंग मॉडल में दो बहुत महत्वपूर्ण विशेषताएं हैं। सबसे पहले, हम मान लेंगे कि यह हमेशा लंबाई के एम्बेडिंग लौटाता है दो, तो बस दो अलग-अलग संख्याएँ। और हम यह भी मान लेंगे कि हम वास्तव में जानते हैं कि प्रत्येक संख्या वास्तव में स्रोत पाठ के बारे में स्कोरिंग कर रही है। याद रखें, वास्तव में, ऐसा नहीं है। लेकिन इस परिदृश्य में, हम कल्पना करने जा रहे हैं कि हम वास्तव में जानते हैं कि प्रत्येक संख्या वास्तव में किसके बारे में बात कर रही है।

**01:13** — तो हम कहने जा रहे हैं कि पहली संख्या यह है कि पाठ कितना है चिकित्सा के बारे में बात कर रहे हैं क्षेत्र। और दूसरा यह है कि पाठ सॉफ्टवेयर के बारे में कितना बात कर रहा है इंजीनियरिंग। तो के लिए पाठ का पहला भाग, जब हम इसे एम्बेड करते हैं, तो यह चीज़ निश्चित रूप से चिकित्सा अनुसंधान के बारे में बात कर रहे हैं। तो मैं इसे शायद 0.97 का स्कोर दूंगा यह कहने के लिए, हाँ, बिल्कुल, यह बहुत कुछ के बारे में बात कर रहा है चिकित्सा क्षेत्र। और फिर यह बग शब्द का भी उपयोग करता है, जिसका एक मामूली सॉफ्टवेयर इंजीनियरिंग अर्थ। इसके अलावा, चिकित्सा अपने आप में सॉफ्टवेयर पर काफी भारी है इंजीनियरिंग। तो मैं जा रहा हूँ इसे तीन, चार, चार सॉफ्टवेयर इंजीनियरिंग का स्कोर दें। फिर के लिए यहाँ पाठ का दूसरा भाग,

**01:49** — ठीक है, यह निश्चित रूप से सॉफ्टवेयर इंजीनियरिंग के बारे में बात कर रहा है। तो मैं इसके लिए 0.97 का स्कोर देने जा रहा हूँ। और फिर यह संक्रमण वैक्टर का भी उल्लेख करता है, जिसमें वह विपक्ष है दवा का अर्थ। तो मैं इसे दूंगा 0.3 का थोड़ा अधिक दवा स्कोर भी। अब हमारे पास है इन एम्बेडिंग को उत्पन्न किया, हम यहाँ गणित का एक अतिरिक्त छोटा सा चरण करने जा रहे हैं, कुछ ऐसा जिसे कहा जाता है सामान्यीकरण। अब आपको वास्तव में सामान्यीकरण को समझने की आवश्यकता नहीं है इतना। यह है पहले से ही आपके लिए अधिकांश मामलों में किया जाएगा एम्बेडिंग एपीआई जिसका आप उपयोग कर रहे हैं। यह सामान्यीकरण चरण के परिमाण को स्केल करने जा रहा है इनमें से प्रत्येक जोड़े का

**02:25** — वेक्टर 1.0 तक। और यदि आप उस शब्दावली को नहीं समझते हैं, तो पूरी तरह से ठीक है। इस पर ज्यादा पसीना मत बहाओ। बस समझें कि हम इसमें थोड़ा सा समायोजन करने जा रहे हैं प्रत्येक के वास्तविक परिमाण संख्या। एक बार जब हम इन एम्बेडिंग को उत्पन्न और सामान्यीकृत कर लेते हैं, हम उन्हें एक तरह से कल्पना कर सकते हैं इस तरह के प्लॉट पर। तो इस प्लॉट पर, मैंने एक इकाई वृत्त खींचा है और प्रतिनिधित्व करने वाले हमारे प्रत्येक बिंदु दोनों एम्बेडिंग बिल्कुल वृत्त पर स्थित होंगे क्योंकि हमारे पास है उनकी लंबाई को सामान्यीकृत किया ठीक 1 तक। तो हमें यहाँ सॉफ्टवेयर इंजीनियरिंग अनुभाग मिल गया है, और यहाँ चिकित्सा अनुसंधान है यहाँ। तो अब जब हमारे पास ये एम्बेडिंग हैं, तो हम आगे बढ़ने जा रहे हैं अगला कदम। इस चरण में,

**03:00** — हम इन एम्बेडिंग को लेने जा रहे हैं और उन्हें अंदर संग्रहीत करने जा रहे हैं वेक्टर डेटाबेस नामक कुछ। यह एक डेटाबेस है जिसे संग्रहीत करने, तुलना करने के लिए अनुकूलित किया गया है, और लंबी सूचियों को देखना संख्याएँ बिल्कुल वैसी ही हैं जैसी हमारी एम्बेडिंग हैं। अब इस बिंदु पर समय, हम एक तरह से रुक जाते हैं, हम एक लेते हैं ब्रेक क्योंकि यह सब प्री-प्रोसेसिंग का काम है जो हमने आगे किया था समय का। तो इस बिंदु पर, हम एक तरह से बस बैठे रहते हैं और एक उपयोगकर्ता के वास्तव में सबमिट करने का इंतजार करते हैं हमारे आवेदन के लिए एक प्रश्न। तो हम कल्पना करेंगे कि किसी समय, अंततः, एक उपयोगकर्ता हमारे ऐप पर आएं और शायद चैटबॉट या कुछ और में टाइप करें, या तो एक प्रश्न या उनकी क्वेरी। शायद इस मामले में,

**03:35** — उनका प्रश्न कुछ इस तरह होने वाला है, मैं इसके बारे में उत्सुक हूं कंपनी, विशेष रूप से, सॉफ्टवेयर इंजीनियरिंग विभाग ने इस साल क्या किया? अब पर समय का यह बिंदु, हम उस उपयोगकर्ता के प्रश्न को लेने जा रहे हैं और हम इसे चलाने जा रहे हैं ठीक उसी के माध्यम से काल्पनिक एम्बेडिंग मॉडल। इस परिदृश्य में, क्योंकि उपयोगकर्ता का प्रश्न विशेष रूप से पूछ रहा है सॉफ्टवेयर इंजीनियरिंग के बारे में, मैं इसे 0.89 का स्कोर दूंगा। और फिर क्योंकि यह भी बात कर रहा है कंपनी और फिर से, सॉफ्टवेयर इंजीनियरिंग एक तरह से में बंधा हुआ है चिकित्सा क्षेत्र, मैं इसे एक दूंगा 0.1 का बहुत मामूली चिकित्सा स्कोर भी। अब हमारे पास यह एम्बेड है डिंग, हम जाने वाले हैं और जाने वाले हैं फिर से उस सामान्यीकरण चरण के माध्यम से जाएं। और फिर अंत में, हम जा रहे हैं

**04:14** — हमारे वेक्टर का उपयोग करने के लिए डेटाबेस। हम उपयोगकर्ता की क्वेरी लेने जा रहे हैं, हम फ़ीड करने जा रहे हैं इसे वेक्टर डेटाबेस में और कहें, कृपया हमारे अंदर संग्रहीत सभी वेक्टरों को खोजें आप में से और हमें वेक्टर दें जो इस एक के स्वभाव में सबसे करीब है। तो हमारे मामले में, मैं एक तरह का वापस पाने की उम्मीद है अनुभाग सॉफ्टवेयर इंजीनियरिंग के लिए, क्योंकि उपयोगकर्ता ने यही पूछा था यहाँ के बारे में। लेकिन मैं आपको बताता हूं कि वेक्टर के अंदर वास्तव में क्या हो रहा है डेटाबेस जो करने में सक्षम है हमें यह बहुत निकट से संबंधित परिणाम दें। ठीक है, तो थोड़ा सा यहाँ गणित, चिंता मत करो, बहुत ज्यादा नहीं होगा। तो जब हम उपयोगकर्ता की क्वेरी लेते हैं और उसे जोड़ते हैं

**04:51** — इस चार्ट पर, हम देख सकते हैं तुरंत कि उपयोगकर्ता की क्वेरी केवल वास्तव में करीब है सॉफ्टवेयर इंजीनियरिंग। तो आप और मैं मनुष्यों के रूप में, हम इस चार्ट को देख सकते हैं और कह सकते हैं, ओह हाँ, स्पष्ट रूप से ये दो चीजें बहुत करीब हैं। उपयोगकर्ता की क्वेरी सॉफ्टवेयर के समान है इंजीनियरिंग। तो जाहिर है, अगर हम चाहते हैं वेक्टर डेटाबेस के अंदर कुछ चंक्स खोजें जो उपयोगकर्ता से संबंधित हैं क्वेरी, यह वह होगा जो हम चाहते हैं। लेकिन निश्चित रूप से, हम यहाँ कंप्यूटर का उपयोग कर रहे हैं। और हमारा कंप्यूटर वास्तव में सिर्फ नहीं करता है इस तरह का चार्ट बनाएं और फिर इसे देखें, कुछ वास्तविक है पर्दे के पीछे गणना चल रही है। तो आइए जांच करें कि वास्तव में वह गणना क्या है। और यह एक तरह का है आपके लिए यह जानना महत्वपूर्ण है क्योंकि अंततः जब आप वेक्टर डेटाबेस का उपयोग करना शुरू करते हैं,

**05:29** — वे बहुत सारे उपयोग करने जा रहे हैं शब्दावली जो इस तरह के गणित से संबंधित है जो पीछे चल रहा है दृश्य। और वास्तव में इंटरफेस करने के लिए वेक्टर डेटाबेस के साथ अच्छी तरह से, आपको कम से कम एक होना चाहिए की बहुत बुनियादी समझ गणित। इसलिए मैं चाहता हूं कि आप इसे समझें। ठीक है, यहाँ एक है मानचित्र पर उच्च स्तरीय नज़र जो आपके वेक्टर डेटाबेस के अंदर किया जा रहा है। खोजने के लिए कौन सा एम्बेडिंग उपयोगकर्ता के समान सबसे अधिक हैं क्वेरी, हम कोसाइन नामक कुछ की गणना करना चाहते हैं समानता। यह कोसाइन है उपयोगकर्ता की क्वेरी और प्रत्येक अन्य एम्बेडिंग के बीच का कोण संग्रहीत है डेटाबेस में। तो हम करेंगे यहाँ कोण A ज्ञात कीजिए और उसका कोसाइन लीजिए और

**06:05** — यहाँ कोण B और ले लो इसका कोसाइन। इसके लिए गणित दाईं ओर दिखाया गया है। इस गणना का परिणाम ऋणात्मक एक और एक के बीच की संख्या होगी। अगर हमें कोई परिणाम मिलता है एक के करीब, जैसा कि हमने अभी किया यहाँ, तो इसका मतलब है कि हमें एक एम्बेडिंग बहुत समान मिली है उपयोगकर्ता की क्वेरी। ऋणात्मक एक के करीब परिणाम का मतलब है कि हमें एक एम्बेडिंग मिली है जो उपयोगकर्ता के समान बिल्कुल नहीं हैं क्वेरी। हमारे मामले में, हमारे उपयोगकर्ता के बीच कोसाइन समानता क्वेरी और सॉफ्टवेयर इंजीनियरिंग चंक 0.983 है, जिसका अर्थ है कि ये दो एम्बेडिंग बहुत समान हैं। तो यह हमारे लिए एक संकेत है कि हम सॉफ्टवेयर इंजीनियरिंग टेक्स्ट चंक लेना और शामिल करना चाहेंगे

**06:42** — इसे हमारे संकेत में उपयोगकर्ता का प्रश्न। अब, इससे पहले कि हम आगे बढ़ें, एक और त्वरित चीज़ जो है थोड़ा भ्रमित करने वाला होने वाला है अभी, लेकिन बाद में जानना बहुत, बहुत मददगार होने वाला है जब आप वेक्टर के साथ काम करना शुरू करते हैं डेटाबेस। बहुत सारे वेक्टर डेटाबेस दस्तावेज़ों में, आप जा रहे हैं कुछ ऐसा देखें जिसे कहा जाता है एक कोसाइन दूरी। यह कोसाइन समानता से अलग है। यह एक माइनस के रूप में गणना की जाती है कोसाइन समानता के रूप में समायोजन अक्सर हमें एक देने के लिए किया जाता है संख्या की व्याख्या करना आसान है। कोसाइन दूरी के साथ, शून्य के करीब मान का मतलब है कि आपके पास एक बड़ा समानता और बड़े मान उसका मतलब है कि हमारे पास कम समानता है। फिर से, यह जा रहा है

**07:19** — कुछ ऐसा जो आप देखने जा रहे हैं वेक्टर डेटाबेस दस्तावेज़ों में बहुत बार। तो बस इसके बारे में पता होना जब भी आप शब्द देखें कोसाइन दूरी और कोसाइन समानता। तो अब जब हम कुछ समझते हैं बहुत उच्च स्तर पर इस गणित का, आइए वापस पटरी पर आते हैं। एक बार जब हमें एक टेक्स्ट चंक मिल जाए उपयोगकर्ता के लिए उच्च समानता प्रश्न, हम उपयोगकर्ता का प्रश्न लेने जा रहे हैं, इसे अपने में जोड़ें संकेत और टेक्स्ट चंक जो हम पाया कि सबसे प्रासंगिक है और उसे हमारे संकेत में भी डाल दिया। हम फिर उस संकेत को लें और भेजें इसे क्लाउड को भेजें। और यह बहुत, बहुत में पूरी प्रक्रिया है विस्तार। तो अब जब हम समझते हैं शुरू से अंत तक सब कुछ सभी प्रकार की तकनीक के साथ

[← Precedente](045-text-embeddings.md) · [Successiva →](047-implementing-the-rag-flow.md)
