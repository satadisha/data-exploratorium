import nbformat as nbf
from brand import callout,header_cell
from nbformat.v4 import new_notebook as N,new_markdown_cell as M,new_code_cell as C
c=[]
m=lambda s:c.append(M(s.strip()))
def k(s,tags=None):
    x=C(s.strip()); 
    if tags: x.metadata['tags']=tags
    c.append(x)
c.append(header_cell("Class 1","Thinking in steps","Week 1, Monday, January 11, 2027"))
m("""
By the end of today you can:
1. write a plan that someone else could follow exactly,
2. find a case that breaks a plan,
3. run your first Python program and predict what it prints.
""")
m("""
## 1. Opener: what will Python do?
""")
k("""
print("Put on shoes")
print("Put on socks")
""")
m(callout("predict","Vote before we run it","""
- **A.** Python notices the mistake and swaps the lines.
- **B.** Python stops with an error.
- **C.** Python prints shoes, then socks.

Talk to your neighbor for one minute, then vote again.
"""))
m("""
## 2. The highest card
A pile of number cards is face down. Say the highest number in the pile.
""")
m(callout("note","The rules","""
- You see one card at a time.
- You can remember only **one** number.
- You can't go back to an earlier card.
"""))
m(callout("turn","Question 1 on your sheet","""
Watch the volunteer. After each card, write down the number they should remember.
"""))
m("""
## 3. How we solve problems in this course

| Step | Ask yourself |
|---|---|
| 1. **Restate** | What goes in? What comes out? What isn't said? |
| 2. **Solve one by hand** | What did I actually do? |
| 3. **Plan** | Could someone else follow my steps exactly? |
| 4. **Choose tests** | What is typical? What is at the edge? What is strange? |
| 5. **Code** | How do I say each step in Python? |
| 6. **Break it** | Which case did I miss? |

""")
m(callout("note","Python only enters at step 5","""
Most of the thinking happens before you type any code. That stays true when AI can type it for you.
"""))
m("""
## 4. Put the plan in order
""")
m(callout("turn","Question 2 on your sheet","""
Write your own steps first, before you look at ours.
"""))
m(callout("howto","Use the Line Shuffler","""
1. Open the [Line Shuffler](../widgets/line-shuffler.html) and choose **1. Highest card**.
2. Put the steps in order.
3. Predict what your plan will say, then run it.
"""))
m("## 5. Break the plan")
m(callout("break","It worked once. Was that luck?","""
Try your order on each pile:

- the highest card is **first**
- the highest card is **last**
- all the cards are the same
- there is only **one** card
- there are **no** cards

Which piles cause trouble? Is the plan wrong, or did the problem leave something out?

Now try **2. Highest card, fixed**.
"""))
m("""
## 6. Your first program
A program is a plan written so that Python can follow it. `print()` shows something on the screen.
""")
k("""
print("OPEN MIC NIGHT")
print("Doors open: 7:00 pm")
print("First act: 7:30 pm")
""")
m(callout("predict","Order and quotation marks","""
1. What changes if we move the last line above to the top? Try it.
2. What will each line below print? What do the quotation marks do?
"""))
k("""
print("2 + 2")
print(2 + 2)
""")
m(callout("break","Programs break, and that's normal","""
The next program has a small mistake. Run it and read the last line of the message.
"""))
k("""
print("Sign up at the door)
""",["raises-exception"])
m(callout("turn","Fix it","""
What is missing? Fix it and run it again. We'll spend Friday on reading error messages.
"""))
m("""
## 7. Write your own program
""")
m(callout("turn","Announce an event","""
Write a program that announces an event of your own in at least three lines. Include one line where Python does some arithmetic.

There is no starter code. Plan it on your sheet first, in **Question 5**.
"""))
k("")
m("""
## 8. Before you go
""")
m(callout("turn","Question 6 on your sheet","""
Look back at your card plan. **Which case would you have missed?**
"""))
m("""
---
### Sources and credits
- The six-step routine builds on Andrew Hilton, Genevieve Lipp, and Susan Rodger, [*The Seven Steps: A Technique for Translation from Problem to Code*](https://adhilton.pratt.duke.edu/sites/adhilton.pratt.duke.edu/files/u37/iticse-7steps.pdf) (poster), Duke University. Accessed December 28, 2026.
- Line-ordering puzzles were introduced by Dale Parsons and Patricia Haden, [*Parson's Programming Puzzles: A Fun and Effective Learning Tool for First Programming Courses*](https://crpit.scem.westernsydney.edu.au/abstracts/CRPITV52Parsons.html), ACE 2006, CRPIT vol. 52, pp. 157-163.
- Voting, discussing and voting again is called peer instruction. For evidence from a first programming course, see Adrian Salguero, Julian McAuley, Beth Simon, and Leo Porter, [*A Longitudinal Evaluation of a Best Practices CS1*](https://doi.org/10.1145/3372782.3406274), ICER 2020.
- Finding the largest value is a standard programming exercise. The card activity, puzzles and examples here were written for this course, with AI assistance.
""")
nb=N(cells=c,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}})
nbf.validate(nb); nbf.write(nb,"Week 01/Class-1-Lecture.ipynb")
