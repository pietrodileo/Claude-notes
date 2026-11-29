# Computer Use

[← Indice del corso](../README.md)

**Sezione:** Agents · **Lezione 79 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276807) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Computer use is a powerful feature that lets Claude interact directly with desktop environments, essentially giving it the ability to control a computer like a human would. This opens up entirely new possibilities for automation, testing, and complex workflows that go beyond simple text generation.

![](../../_assets/image/cb23d90d645dd96a9a46.png)

## What Computer Use Can Do

Instead of just describing what to do or generating code, Claude can actually perform tasks by:

- Taking screenshots to see what's on screen
- Clicking buttons and links
- Typing text into forms and applications
- Navigating between different applications and browser tabs
- Following multi-step processes that require visual feedback

This makes it particularly valuable for tasks like quality assurance testing, where you need to interact with a user interface and verify that everything works as expected.

## Real-World Example: Automated QA Testing

Here's a practical scenario that shows the power of computer use. Imagine you've built a React component with an autocomplete feature - users can type `@` to mention files or resources. The component seems to work fine at first glance, but you want to thoroughly test it for edge cases.

![](../../_assets/image/57435e5a5c774b84789c.png)

Rather than manually testing every scenario yourself, you can set up Claude with computer use to handle the QA process. You provide Claude with specific test cases to run:

1. Verify that typing "Did you read @" displays autocomplete options
2. Test that pressing Enter properly adds a mention to the text area
3. Check that pressing backspace after adding mentions shows the autocomplete list in the correct position

![](../../_assets/image/1a18781bcd174a1765cc.png)

Claude will systematically work through each test case, taking screenshots, interacting with the interface, and documenting what happens. In this example, Claude discovered that while the first two tests passed, the third one failed - the autocomplete dropdown was appearing in the wrong location when users pressed backspace.

![](../../_assets/image/f61c6818ac90d498896f.png)

## How the Testing Process Works

When you give Claude a testing task, it follows a structured approach:

- Opens a browser and navigates to your application
- Executes each test case step by step
- Takes screenshots to verify visual behavior
- Refreshes the page between tests to ensure clean state
- Documents results with specific details about what passed or failed
- Provides a summary report with actionable findings

The key advantage is that Claude can catch issues you might miss during manual testing, and it can run the same tests consistently every time you make changes to your code.

## Setting Up Computer Use

Computer use runs in an isolated environment for security. The typical setup involves:

- A Docker container running a desktop environment
- A browser instance that Claude can control
- A chat interface where you give Claude instructions
- Complete isolation from your main system

This isolation is crucial because it means Claude can interact with applications and websites without any risk to your personal data or system security.

## Best Practices for Computer Use

When working with computer use, keep these guidelines in mind:

- Be specific about what you want Claude to test or accomplish
- Provide clear success criteria for each task
- Break complex workflows into smaller, manageable steps
- Always run computer use in isolated environments
- Review Claude's findings and verify important results manually

Computer use represents a significant step forward in AI capabilities, moving from generating text about tasks to actually performing them. Whether you're doing QA testing, automating repetitive workflows, or exploring complex applications, it can save substantial time while providing consistent, documented results.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/72373f80536448ff6746.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — आइए क्लॉड के अंदर कंप्यूटर उपयोग सुविधा पर एक नज़र डालें। हम इसे तीन अलग-अलग भागों में कवर करने जा रहे हैं। मैं पहले आपको कंप्यूटर उपयोग का एक त्वरित प्रदर्शन दूंगा और आपको यह समझने में मदद करूंगा कि यह क्यों उपयोगी है। फिर हम पर्दे के पीछे की कुछ चीजों पर एक नज़र डालेंगे और समझेंगे कि कंप्यूटर उपयोग कैसे काम करता है। और फिर मैं आपको संदर्भ कार्यान्वयन स्थापित करने का तरीका दिखाऊंगा, ताकि आप अपने दम पर कंप्यूटर उपयोग का परीक्षण कर सकें। तो चलिए शुरू करते हैं। आइए पहले कंप्यूटर उपयोग का एक त्वरित प्रदर्शन करते हैं। कंप्यूटर उपयोग। इस प्रदर्शन के लिए, मैंने एक बहुत छोटा वेब एप्लिकेशन बनाया है। यह केवल एक टेक्स्ट एरिया दिखाता है जो @ प्रतीक का उपयोग करके किसी फ़ाइल या किसी प्रकार के संसाधन का उल्लेख करने की क्षमता का समर्थन करता है। तो अगर मैं टेस्ट और फिर @ दर्ज करता हूं, तो मैं कई अलग-अलग

**00:37** — विकल्पों के माध्यम से स्क्रॉल कर सकता हूं और अंततः उस विशेष विकल्प को चुनने के लिए एंटर दबा सकता हूं। अब, पहली नज़र में, यह चीज़ ठीक काम करती हुई प्रतीत होती है। मैं जितने चाहें उतने अलग-अलग उल्लेख जोड़ सकता हूं। लेकिन अगर हम इसका थोड़ा और उपयोग करते हैं, तो हमें बहुत सारे अजीब व्यवहार दिखाई देने लगेंगे। उदाहरण के लिए, यदि मैं दो उल्लेख जोड़ता हूं और फिर बैकस्पेस कुंजी दबाता हूं, तो, मुझे दिखाई देगा कि मुझे अचानक स्क्रीन के ऊपर बाईं ओर एक पॉप अप मिलता है। स्क्रीन। तो यह स्पष्ट है कि यह चीज़ अपेक्षा के अनुरूप काम नहीं करती है। अब मैं एक सॉफ्टवेयर इंजीनियर के रूप में अपना समय यहाँ बैठकर उन सभी अलग-अलग मामलों का पता लगाने में बिता सकता हूँ जिनमें यह घटक विफल होता है। या वैकल्पिक रूप से, मैं इस कार्य को क्लॉड के कंप्यूटर उपयोग को सौंप सकता हूँ।

**01:15** — उपयोग। मैं आपको दिखाता हूँ कि हम यह कैसे करते हैं। अब मैंने इस विंडो में पहले से ही एक कंप्यूटर उपयोग वातावरण स्थापित कर लिया है। तो यह एक डेमो है जिसे आप और मैं अंततः आपके कंप्यूटर पर स्थापित करने जा रहे हैं आपके कंप्यूटर पर इस अनुभाग के अंदर थोड़ा बाद में। दाईं ओर एक ब्राउज़र है जो एक डॉकर कंटेनर के अंदर चल रहा है। तो यह ब्राउज़र मेरे बाकी सिस्टम से पूरी तरह से अलग है। और फिर बाईं ओर, मेरे पास एक चैट इंटरफ़ेस है जहाँ मैं दे सकता क्लॉड को सीधे निर्देश और क्लॉड को इस ब्राउज़र के साथ किसी विशेष तरीके से इंटरैक्ट करवा सकता हूँ। उस चैट इंटरफ़ेस के अंदर, मैं क्लॉड को एक बड़ा प्रॉम्प्ट दर्ज करने जा रहा हूँ। मैं क्लॉड को बताने जा रहा हूँ कि वह एक

**01:50** — रीएक्ट घटक पर कुछ क्यूए परीक्षण करने जा रहा है जो किसी विशेष पते पर होस्ट किया गया है। फिर मैं क्लॉड के लिए कुछ परीक्षण प्रक्रिया और फिर कुछ अलग-अलग परीक्षण मामले की रूपरेखा बताता हूँ। और अंत में, मैं क्लॉड को एक संक्षिप्त रिपोर्ट लिखने के लिए कह रहा हूँ जो सारांशित करती है इन सभी अलग-अलग परीक्षणों का आउटपुट। तो फिर से, मैं कुछ क्यूए को स्वचालित करने के लिए यहां क्लॉड कंप्यूटर उपयोग का उपयोग कर रहा हूं परीक्षण, बस अपना कुछ समय बचाने के लिए। मैं इस बड़े प्रॉम्प्ट को लेने जा रहा हूं, इसे इस चैट इंटरफ़ेस में दर्ज करने जा रहा हूं। और फिर क्लॉड तुरंत कार्रवाई में आ जाएगा। क्लॉड उन निर्देशों का पालन करने जा रहा है जो मैंने अंदर सूचीबद्ध किए हैं वहां। तो वह उस साइट पर नेविगेट करने की कोशिश करने जा रहा है जहां मैंने इस एप्लिकेशन को होस्ट किया था

**02:26** — और फिर उन अलग-अलग परीक्षण मामलों में से प्रत्येक से गुजरें। पहला परीक्षण मामला केवल यह सत्यापित करेगा कि ऑटो-पूर्ण विकल्प दिखाई देते हैं। दूसरा परीक्षण मामला यह सत्यापित करेगा कि एंटर दबाने से एक उल्लेख डाला जाएगा। और तीसरा यह सुनिश्चित करेगा कि उस बैकस्पेस कुंजी को दबाने से उल्लेख के नीचे ऑटो-पूर्ण विकल्प दिखाई दें और ऊपर बाईं ओर नहीं। सभी परीक्षण मामले चलने के बाद, हमें चैट में कुछ आउटपुट दिखाई देगा विंडो। तो यह मुझे बताता है कि पहला परीक्षण और दूसरा परीक्षण पास हो गया, लेकिन तीसरा विफल हो गया। तो फिर से, यह मेरे लिए एक संकेत है कि मुझे शायद जाकर जांच करनी चाहिए इस परीक्षण मामले की खुद जांच करें और पता करें कि इसे कैसे ठीक किया जाए। किसी भी तरह से, क्लॉड की कंप्यूटर उपयोग कार्यक्षमता ने मुझे,

**03:03** — डेवलपर, को इस क्यूए प्रक्रिया में बहुत समय बचाया।

[← Precedente](078-automated-debugging.md) · [Successiva →](080-how-computer-use-works.md)
