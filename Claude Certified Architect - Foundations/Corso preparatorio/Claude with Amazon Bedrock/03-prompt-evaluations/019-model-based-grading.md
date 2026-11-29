# Model based grading

[← Indice del corso](../README.md)

**Sezione:** Prompt evaluations · **Lezione 19 di 83**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock/276738) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

When building prompt evaluation workflows, graders provide objective signals about output quality. A grader takes model output and returns some kind of measurable feedback - typically a number between 1-10, where 10 represents high quality and 1 represents poor quality.

## Types of Graders

![](../../_assets/image/4c5b3be0b94ef9b5c0b1.png)

There are three main approaches to grading model outputs:

- **Code graders** - Programmatically evaluate outputs using custom logic
- **Model graders** - Use another AI model to assess quality
- **Human graders** - Have people manually review and score outputs

### Code Graders

Code graders let you implement any programmatic check you can imagine. Common uses include:

- Checking output length
- Verifying output does/doesn't have certain words
- Syntax validation for JSON, Python, or regex
- Readability scores

The only requirement is that your code returns some measurable signal when it runs.

### Model Graders

Model graders make an additional API request to evaluate the original output. This approach offers tremendous flexibility for assessing:

- Response quality
- Quality of instruction following
- Completeness
- Helpfulness
- Safety

### Human Graders

Human graders provide the most flexibility but are time-intensive and tedious. They're useful for evaluating:

- General response quality
- Comprehensiveness
- Depth
- Conciseness
- Relevance

## Defining Evaluation Criteria

![](../../_assets/image/e07d7e530b6ccd855bc9.png)

Before implementing any grader, you need clear evaluation criteria. For a code generation prompt, you might focus on:

- **Format** - Should return only Python, JSON, or Regex without explanation
- **Valid Syntax** - Produced code should have valid syntax
- **Task Following** - Response should directly address the user's task with accurate code

![](../../_assets/image/3770d27edab3925a37e3.png)

The first two criteria work well with code graders, while task following is better suited for model graders due to their flexibility.

## Implementing a Model Grader

Here's how to build a model grader function:

````
def grade_by_model(test_case, output):
    # Create evaluation prompt
    eval_prompt = """
    You are an expert code reviewer. Evaluate this AI-generated solution.
    
    Task: {task}
    Solution: {solution}
    
    Provide your evaluation as a structured JSON object with:
    - "strengths": An array of 1-3 key strengths
    - "weaknesses": An array of 1-3 key areas for improvement  
    - "reasoning": A concise explanation of your assessment
    - "score": A number between 1-10
    """
    
    messages = []
    add_user_message(messages, eval_prompt)
    add_assistant_message(messages, "```json")
    
    eval_text = chat(messages, stop_sequences=["```"])
    return json.loads(eval_text)
````

The key insight is asking for strengths, weaknesses, and reasoning alongside the score. Without this context, models tend to default to middling scores around 6.

## Integrating the Grader

Update your test case function to use the model grader:

```
def run_test_case(test_case):
    output = run_prompt(test_case)
    
    # Get model evaluation
    model_grade = grade_by_model(test_case, output)
    score = model_grade["score"]
    reasoning = model_grade["reasoning"]
    
    return {
        "output": output, 
        "test_case": test_case, 
        "score": score,
        "reasoning": reasoning
    }
```

## Calculating Average Scores

To get an overall performance metric, calculate the average score across all test cases:

```
from statistics import mean

def run_eval(dataset):
    results = []
    
    for test_case in dataset:
        result = run_test_case(test_case)
        results.append(result)
    
    average_score = mean([result["score"] for result in results])
    print(f"Average score: {average_score}")
    
    return results
```

This gives you a concrete, objective metric to track prompt performance over time. While model graders can be somewhat inconsistent, they provide a starting point for measuring and improving your prompts systematically.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/56c17450225bb7a94ee4.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — The next thing we're going to implement inside of our prompt evaluation workflow is a grading system. And as a reminder, a grader is going to take in some output coming from our model. And then our hope is that the grader is going to give us some kind of objective signal. It might be a number or a true or false value. It could be really anything, but very commonly, very frequently you're going to see a number output between one and 10, where 10 means that we got a very high quality output. And one means we got a very low quality output. Again , that's not a requirement. We don't have to get numbers out of these graders, but it's a very common practice you're going to see very often. There's three different kinds of graders that we're

**00:35** — going to discuss in this video, code, model, and human. Let's first figure out what code base graders are all about. With a code base grader, we're going to take the output from our model and feed it into a snippet of code that you and I author. Inside this code, we can do just about any kind of programmatic check you can imagine. So we might verify to make sure that the output from the model was not too long or too short. We might make sure that the output does have or doesn't have certain words. If we are returning JSON or code, we can do syntax validation programmatically. And we can even do more complex checks like implement a readability score, where

**01:11** — we make sure that the generated text is at an appropriate reading level for our particular use case. The only requirement here is that when we run this code, we return some kind of actual signal we can use. And again, usually that's going to be a number between one and 10, but that is not a hybrid requirement. The next kind of grader that you're going to see very often is a model based grader. This is where we take the output from our original model call, so the one that we already made, and we feed it into an additional model. So this is another API request. When we use a model grader, we get a tremendous amount of flexibility. We can ask a model to evaluate a response based

**01:47** — upon its general quality, maybe how well it followed prompt instructions, maybe the completeness of the response, really just about anything you can imagine. Once again, the only real requirement here is that the model gives us back some kind of hard objective signal, usually as a number between one and 10. And then finally, human based grading. With human based grading, we're going to take all the outputs from our model and then put them in front of an actual person. This person is then going to be in charge of evaluating these responses in some particular way. As you can imagine, humans are very flexible, so we can ask them to evaluate responses in just about any fashion or for any metric you can possibly imagine.

**02:23** — The one big downside to human based grading is that it generally does take a lot of time, and it's certainly very tedious work. Now, no matter what style of grading you are using, you need to decide up front what your evaluation criteria is going to be. So in other words, exactly what aspects of these responses are you going to be focusing on? For our particular use case, I've centered on three different evaluation criteria. I think first off, we should evaluate the responses to make sure that we're only getting back Python, JSON, or regular expression without any additional explanation being provided by Claude. Secondly, whenever we get that Python JSON or Reg Reg X, we should

**03:00** — make sure that has some valid syntax so that there should be no typos in there or anything like that. And then finally, we should probably do some general task following and make sure that the model clearly address the user's task and answered it with some generally accurate code that doesn't contain any major errors or logic mistakes. So for these three different evaluation criteria, I think we can evaluate the first two with a code grader. So we can evaluate the format and make sure we got actual Python, JSON, or Reg X with code. And we can also validate the syntax of that code using, well, additional code. And then finally, the

**03:38** — general response and making sure that the user's question was clearly addressed, that would be more appropriate to address through a model grader, given its flexibility. All right, let's start to implement first the model grader, because that's believe or not going to be the easiest one to put together. I'm going to first begin by going back over to my notebook. I'm going to find that to do we had put together right here inside of our run test case function. And then right above that cell, I'm going to add a new cell with a function that I'm going to call grade by model. And I'm going to assume that I'm going to pass in my

**04:15** — test case dictionary. Remember, the test case dictionary is essentially these objects right here, each of these data set values, these are our test cases. I'm also going to pass in the output from our original model call. And then inside of here, we're going to essentially make a call off to a model and ask it to grade the output. So for this, we usually end up writing a fairly long prompt. And again, just to save us a little bit of time, I'm going to copy paste a prompt in. So here we go. I'm going to paste this in. And yes, it is a little bit long, but this is kind of the bare

**04:51** — minimum of what we want. So this prompt is going to set a role. It's then going to ask very clearly for the model to evaluate a AI generated solution. We're then going to print out the task. We 're then going to list out the solution that was generated by the model. And then we're going to provide some directions on exactly how to respond. In this particular case, I'm asking the model to give me a list of strengths and weaknesses of the AI generated solution, along with some reasoning behind that and an actual score. Now we could just ask for a score by itself. But if you do so,

**05:27** — you're going to see very often you tend to get scores of just six. So if you don't ask for any additional strengths or weaknesses or reasoning, you're going to very often just get very middling scores because the model kind of assumes, well, could be better, could be worse, we'll give it a six. By asking the model to provide some reasoning, strengths and weaknesses, you really make it hone in and decide upon a more concrete score. So now we have that prompt in here. I'm going to call our additional grading model. So right underneath it, I'll again make a messages list. I'll add in a user message. And then because we are getting back some

**06:07** — JSON here, we need to once again make sure we extract that cleanly by using a pre-filled assistant message and a stop sequence. So we'll add a assistant message with back ticks JSON. And then I'll get back some eval text. And we'll call chat with messages and a stop sequence or stop sequences of once again, closing back ticks. Now this eval text should be a JSON object with this kind of

**06:42** — structure right here. So I'm going to parse that and just return it. So I'll return a JSON.loads with eval text. Okay, so that is our model grader. That's really all it takes to at least get started. So now we need to make sure we actually call this grader. To call the grader, I'll go down to our to do right here. I'm going to replace score with model grade. And that's going to be coming from our grade by model function. And remember, we have to pass in the test case along with the output from actually running the prompt. And then from this, we're

**07:20** — going to get a score from model grade. And I'm also going to extract from that dictionary that gets returned the reasoning behind the score. Inside of this model grade dictionary that we are returning, there is also going to be the strengths and weaknesses list. You could definitely extract those as well as you want, but it's going to keep our example a little bit more concise. I'm going to take the score and reasoning and put them into this final output dictionary. So I will add in some additional keys here of score. Oh, I already

**07:57** — have score right there. My mistakes. I don't need that. But I do need reasoning. And that will be reasoning. Okay, so that looks good. I'm now going to make sure I run these cells. It's going to run that one update run test case. And then I'm going to rerun my actual evaluation. That is going to take a while to complete. For me, it takes about 22 seconds this time around. And now if I print out those results, let's see what we get. So I've now got the generated output here. And if I scroll down a little bit, I can take a look at

**08:33** — the score that was generated by the model and some reasoning behind that score. So in this case, I got an eight and it's not bad. And that's why I got the eight. And if I keep going down, the next one got a seven. And then finally, I got a six. So last thing we would probably want to do here is take all these scores, add them together, get an average and print that out. So we get a final, very objective score to tell us how well our prompt is currently functioning. So to average all these scores out and print results, I

[← Precedente](018-running-the-eval.md) · [Successiva →](020-code-based-grading.md)
