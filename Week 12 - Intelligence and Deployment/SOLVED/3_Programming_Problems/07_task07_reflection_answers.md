# Week 12 – Task 7: Reflection answers

1. **Why must the assistant reply be added to the messages list after each turn?**
   The model does not remember anything between calls. It only sees the list you send. If the reply is not added, the next question is sent without it, so follow-ups like "explain the second point" make no sense to the model.

2. **What is the practical difference between `stream=True` and `stream=False`?**
   With `stream=False` you wait until the whole answer is finished, then get it in one piece. With `stream=True` the answer arrives in small chunks as it is written, so the page can show the text growing straight away. The user sees something sooner, but the code has to loop over the chunks and join them.

3. **Why should you NEVER send real user passwords or sensitive data to the OpenAI API?**
   Anything you send leaves your system and goes to another company's servers, where it may be logged or kept. You lose control of it, it may break data protection law (GDPR), and a password should never exist in plain text anywhere outside the login form, not even in your own database.

4. **What is LLM hallucination, and why must outputs be validated?**
   Hallucination is when the model writes something that sounds confident and correct but is false or made up, such as a fake statistic, a wrong command or a library function that does not exist. The model predicts likely text; it does not check facts. So answers must be checked against real data or sources before anyone acts on them, especially in security or IT work.
