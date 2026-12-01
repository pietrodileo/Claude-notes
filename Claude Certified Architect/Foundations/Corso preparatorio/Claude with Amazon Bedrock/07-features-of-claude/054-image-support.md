# Image support

[← Indice del corso](../README.md)

**Sezione:** Features of Claude · **Lezione 54 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276789) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

Claude's vision capabilities allow you to include images in your messages and ask Claude to analyze, compare, count objects, or perform virtually any visual task you can imagine. This opens up powerful possibilities for applications ranging from document analysis to automated assessments.

## Image Handling Basics

When working with images in Claude, you need to understand a few key limitations:

- Up to 20 images across all messages in a single request
- Max size of 3.75MB
- Max height/width of 8000px
- Each image counts as a certain number of tokens: `tokens = (width px × height px) / 750`

![](../../_assets/image/691ed0469b761bb413d1.png)

To include an image, you add it as another type of message part. For each image you want to send, you include one image part in your user message. The structure looks like this:

```
with open("image.png", "rb") as f:
    image_bytes = f.read()

add_user_message(messages, [
    {
        "image": {
            "format": "png",
            "source": {"bytes": image_bytes}
        }
    },
    {"text": "What do you see in this image?"}
])
```

## Multiple Images

You can send multiple images in a single message by adding multiple image parts. Claude can then analyze relationships between images, compare them, or answer questions that require understanding multiple visual inputs.

![](../../_assets/image/9eee1156130201e4cff4.png)

## Prompting Techniques

The most important thing to understand about Claude's vision capabilities is that all the same prompting engineering techniques apply to images. You can dramatically increase Claude's vision accuracy by providing guidelines, analysis steps, or using one-shot/multi-shot examples.

![](../../_assets/image/47067dd175a3903bbc9c.png)

For example, instead of simply asking "How many marbles are in this image?", you can provide a structured approach:

```
Analyze this image of marbles and determine the exact count using this methodology:
1. Begin by identifying each unique marble one at a time. Assign each a number as you identify it.
2. Verify your result by counting with a different method. Start from the bottom-left corner and work row by row, from left to right.
What is the exact, verified number of marbles in this image?
```

![](../../_assets/image/d3274582a5aac41e6fb9.png)

Another effective technique is one-shot prompting, where you provide an example image with the correct analysis before asking Claude to analyze your target image:

![](../../_assets/image/d433d55fde780848d41e.png)

## Real-World Example: Fire Risk Assessments

A practical application of Claude's vision capabilities is automated fire risk assessment for insurance companies. Instead of sending inspectors to each property, companies can use high-resolution satellite imagery and ask Claude to evaluate fire risks.

![](../../_assets/image/c3cdc5adeb0243067d58.png)

The system can analyze several key factors:

- Dense, close-packed trees near the residence
- Difficult access routes for emergency vehicles
- Branches overhanging the residence
- Overall tree density and spacing

Here's how you might structure such an analysis:

```
with open('./images/prop7.png', 'rb') as f:
    image_bytes = f.read()

messages = []

add_user_message(messages, [
    {"image": {"format": "png", "source": {"bytes": image_bytes}}},
    {"text": prompt}
])

response = chat(messages)
```

The key to success with this type of complex visual analysis is providing detailed, structured prompts that guide Claude through specific analysis steps rather than asking for a simple assessment.

Remember: when working with images, don't fall into the trap of using simple prompts. Apply the same prompt engineering techniques you've learned for text-based interactions to dramatically improve Claude's visual analysis accuracy.

#### Downloads

- [002_images.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276789)
- [002_images_completed.ipynb
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276789)
- [images.zip
  (opens in new tab)](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276789)

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/6a1e568f04d94b120aee.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — The next advanced capability of Claude that we are going to investigate is Claude's vision capabilities. Whenever we send a user message off to Claude, we can optionally include images inside of the message. imagine with those images, so we can ask Claude to tell us what is contained inside the image. We can ask Claude to compare different images. We can ask Claude to count different objects. Really, there's a lot of different possibilities here. The first thing I want you to understand around image handling is some of the different restrictions or requirements, so we can send up to 20 images across all the messages inside of a single request. There are some limitations around the size of each image and the

**00:38** — height and width of each as well. And then finally, you need to understand that whenever we send an image off to Claude, that is going to count as some number of tokens that we are going to be charged for. And there is an equation you can use to roughly calculate how many tokens you'll be charged for based upon the height and the width of your image in pixels. Now to include an image itself, this is just yet another type of message part. So inside of our list of parts, we might add into a user message, we're going to add in a new type of image. We are going to include one image part for every image that we want to send to Claude inside of a message. So let me show you what I mean by that.

**01:14** — If we want to include just one single image, that means we'll send a user message with one image part. And if we want to send a message off that has two separate images, those will be two separate image parts. We're just going to keep adding them to that list of parts inside of the user message. So now that we understand some of the technical limitations here and how we send an image off, there's something really important that I want to address right away. Whenever a engineer starts making use of images with Claude, well, I noticed very often they start using prompts that are very simple, even kind of like the prompt I've got in this example right here. The number one way to get a good results out of Claude when you are

**01:50** — making use of images is to continue to have a strong focus on prompting techniques. So if you just throw a image off to Claude and then put in a very simple prompt, very often you are not going to get back a good result. For example, consider the conversation on the right hand side . I put in an image with 12 marbles. I actually tested this by the way, and I asked it very simply how many marbles are in this image. And sure enough, I got back an incorrect count of 13. We can dramatically increase Claude's accuracy when working with images by using the same kind of prompting techniques that we've already learned earlier on inside this course. So

**02:26** — techniques like providing guidelines, providing analysis steps, or by using one shot or even multi shot examples. So let me show you two ways in which we could very easily enhance this prompt and actually get back the correct result. And again, I actually tested this out and made sure that these examples at least for me worked as expected. So the first thing we might do is provide a series of steps for Claude to go through in analyzing the image. Now, of course, this is only really going to work if we kind of already understand the content of the image that we're feeding into Claude. So in this scenario, I might ask Claude to first take a look and try to identify each

**03:01** — individual marble and just count each of them one by one, and then ask it to recount a second time to verify the initial account and provide it a different mechanism or different strategy for counting the number of marbles. And then finally, at the bottom, I ask, okay, now let's kind of compare those two different counts and figure out what the correct answer is. So by providing a more sophisticated prompt, I was able to get results with a correct count of 12 marbles. Another technique we might use here is one shot or multi shot prompting. So here's how that would work. Inside of my user message, I can alternate the presence of a image part and a text part. So in

**03:40** — this scenario, I have a image part up here, a text part underneath it, and then another image, and then a text part. In the initial pair, I provide a image with 11 marbles and then say very plainly, the image above has 11 marbles inside of it. Providing an example like this can easily improve Claude 's accuracy when it goes to tackle your image later on. As usual, I would like to test out this feature in Claude inside of a Jupiter notebook. But this time around, we're going to have a little bit more complicated example. And I want you to understand the scenario that we're going to walk through here inside of our notebook ahead of time by showing you a quick diagram. All right, so

**04:16** — here is a sample use case of how we might use Claude's image support capability. So in case you 're not aware, in many parts of the United States, we have really bad wildfire problems where wildfire fire will begin, sweet through an area, and burn down a ton of houses. And because this is a very common risk, a lot of people want fire insurance to ensure their home in a case it gets burned down. But these insurers are very much aware that a house can absolutely be burned down tomorrow or next year or very shortly. So these insurers will very often require a homeowner who wants to ensure their home

**04:51** — to trim trees or even cut trees down entirely around their house. Now , the insurer needs to actually verify and make sure that the homeowner is taking care of the trees appropriately. But to verify that, they might have to send out a person to inspect each property and probably do that inspection maybe once every year or once every two years. That would become expensive really, really quickly. So one way that we can automate this process is by getting high resolution up to date satellite imagery, and then feed it into Claude and ask Claude for a fire risk assessment. We might ask Claude in particular to try to detect the main residence on the property. So in other words, inside of a satellite image of a property, find the main home

**05:29** — that is presumably insured. And then take a look for maybe tree branches that are overhanging the residence, which is a very common risk of fire. Maybe try to gauge how difficult it is for fire services to actually access the residence. So make sure in other words, there's kind of a clear path to get to the home. And also take a look at the trees around the home and make sure that they are not too closely or tightly packed, which in its own right could be a fire risk as well. All right, so let's go over to notebook and see how we could implement this. I'm inside of a new notebook called 002 images. Inside of here, I have already put together a

**06:04** — starter prompt for us. Now notice that this prompt is highly detailed and walks Claude through different points or different ideas that I want analyzed inside the image. I could have written out a very simple prompt of something like provide a fire risk score based upon the satellite image of this property and just left it there. I can almost guarantee you I would not get a good result. So instead, I applied some of the different prompt engineering techniques we have learned about previously, and I provided a series of different analysis steps for Claude to go through. Step one, first find the actual primary residence inside of the satellite photo. Step two, take a look at the tree density, then take a look at the

**06:42** — ability for fire services to actually access the property. Take a look at how many trees or specifically branches are overhanging the roof, which is a very common fire risk, and then finally assign a fire risk rating based upon all these different qualities. And I provide some criteria on helping it decide whether it should be a one, two, three, or four. And then finally at the very bottom, write a one sentence summary for each with a final score. So that's our prompt. I'm going to make sure I run that cell, and then let's go down here to the bottom, and we're going to write out some code to read in a sample image and feed it into Claude with that

**07:18** — prompt and see what kind of result we get. One other quick item in the same directory as this 002 images notebook, you should find a images directory. And inside there, I have seven different PNG files that are each a satellite photo image of a house that has some trees around it . So we should have one, two has very low fire risk here, and then three, very, very low fire risk. And then we could go through and see some different examples. I think seven is pretty bad. So I would expect to see a very poor fire rating score on number seven, but let's test everything out and see if it works or

**07:54** — not. All right, so inside of our cell down here, I'm going to first open up one of those image files and read it as a series of bytes. So I'm going to get the raw image data. I'll say with open images, and I'll start off with property seven, just because as we saw that one is particularly egregious, I'm going to read the contents of that file into a image bytes variable. I'll then make my list of messages. I'll add a user message. And in this case, I'm going to add in one single image. So

[← Precedente](053-extended-thinking.md) · [Successiva →](055-pdf-support.md)
