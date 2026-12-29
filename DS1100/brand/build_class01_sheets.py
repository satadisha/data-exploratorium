from brand import sheet as page, sheet_top, sheet_h as H
def ica(key):
    K=lambda a,b='':f'<span class="k">{a}</span>' if key else b
    trace=[("4","4"),("9","9"),("2","9"),("9","9"),("7","9")]
    rows=''.join(f'<td>{(c if i==0 else K(c,"&nbsp;"))}</td>' for i,(c,_) in enumerate(trace))
    mem=''.join(f'<td>{(r if i==0 else K(r,"&nbsp;"))}</td>' for i,(_,r) in enumerate(trace))
    # the pile itself is given; students fill in the remembered number
    given=''.join(f'<td>{c}</td>' for c,_ in trace)
    steps=["Look at the first card and remember its number.","If no cards are left, skip to step 6.","Turn over the next card.","If it is higher than the number I remember, remember it instead.","Go back to step 2.","Say the number I remember."]
    plan=''.join(f'<div class="w">{i+1}. {K(s)}</div>' for i,s in enumerate(steps))
    T=[("Typical","3, 8, 5","8"),("Highest card first","8, 3, 5","8"),("Highest card last","2, 6, 11","11"),("All the same","5, 5, 5","5"),("One card","6","6"),("No cards","(none)","We must decide")]
    tests=''.join(f'<tr><td>{a}</td><td>{b if i==0 else K(b)}</td><td>{K(c)}</td><td style="width:26%"></td></tr>' for i,(a,b,c) in enumerate(T))
    lines='<div class="w"></div>'
    return f'''{sheet_top("In-Class Activity 1: Thinking in steps"+(" (KEY)" if key else ""),"Week 1, Monday, January 11, 2027")}
<p class="name">Roster name (print clearly): <span class="ln" style="width:4.3in"></span></p>
<p>Work with your neighbor. Everyone hands in their own sheet.</p>
<div class="turn">{H(1,"Solve one by hand","turn")}
<p>Find the highest card. You see one card at a time, remember only one number, and can't go back.</p>
<table><tr><th style="width:36%">Card turned over</th>{given}</tr><tr><th>Number I remember now</th>{mem}</tr></table>
</div><div class="turn">{H(2,"Plan","turn")}
<p>Write steps that work for <b>any</b> pile. Someone who does exactly what you write, and nothing more, must be able to follow them.</p>
{plan}
{'<p class="k">Accept any wording that gives the same behavior. A five-step plan that turns the next card before checking is a good first attempt: it fails only on one card or no cards.</p>' if key else ''}
</div><div class="break">{H(3,"Choose tests, then swap","break")}
<p>Fill in a pile and the right answer for each row. Then swap sheets. Follow your partner's plan <b>exactly</b> and write what happens.</p>
<table><tr><th style="width:24%">Kind of pile</th><th style="width:22%">Cards</th><th style="width:22%">Should say</th><th>What the plan did</th></tr>{tests}</table>
</div><div class="pb"></div>
<div class="predict">{H(4,"What does it print?","predict")}
<p>Write exactly what each program prints. Do this before anyone runs it.</p>
<div class="two"><div class="box fill"><b>Program A</b><pre>print("Lights on")
print("Unlock the door")
print("Lights off")</pre></div><div class="box"><b>Output of A</b><pre class="k" style="min-height:1in">{"Lights on"+chr(10)+"Unlock the door"+chr(10)+"Lights off" if key else ""}</pre></div></div>
<div class="two" style="margin-top:10px"><div class="box fill"><b>Program B</b><pre>print("3 + 4")
print(3 + 4)
print("Total:", 3 + 4)</pre></div><div class="box"><b>Output of B</b><pre class="k" style="min-height:1in">{"3 + 4"+chr(10)+"7"+chr(10)+"Total: 7" if key else ""}</pre></div></div>
</div><div class="turn">{H(5,"Write your first program","turn")}
<p>Announce an event of your own in at least three lines. Make Python do the arithmetic in one of them.</p>
<div class="box" style="min-height:2.7in"><pre class="k">{'print("Chess club meets tonight")'+chr(10)+'print("Room 112, 6:00 pm")'+chr(10)+'print("Boards needed:", 14 / 2)' if key else ''}</pre>{'<p class="k">Sample only. Check for matching quotation marks and parentheses, and for arithmetic outside the quotation marks. This one prints 7.0, because / always gives a decimal: a good question for Week 2.</p>' if key else ''}</div>
</div><div class="turn">{H(6,"Before you go","turn")}
<p>Which kind of pile would you have missed if you hadn't been asked? Why is it easy to miss?</p>
{'<p class="k">Answers vary. Many will say one card or no cards, because we picture a full pile when we plan.</p>' if key else lines*4}</div>
'''
guide=sheet_top("Class 1: Instructor guide and key","Private: do not post")+'''
<p><b>Bring:</b> printed activity sheets, and five large number cards in this order: 4, 9, 2, 9, 7. Open the Line Shuffler in a browser before class.</p>
<table><tr><th style="width:15%">Time</th><th style="width:25%">Do</th><th>Notes</th></tr>
<tr><td>0-5</td><td>Opener vote</td><td>Answer: C. Python follows the order given and has no idea what socks are. Return to this idea all day.</td></tr>
<tr><td>5-13</td><td>Highest card with a volunteer</td><td>Show one card at a time and put each away. After each card, ask the class what number the volunteer should remember. Students fill in Question 1.</td></tr>
<tr><td>13-16</td><td>The six steps</td><td>Keep it short. Point out which steps the class has just done.</td></tr>
<tr><td>16-28</td><td>Plan, then Line Shuffler</td><td>Students write Question 2 first. Then order the steps on the projector from their suggestions.</td></tr>
<tr><td>28-35</td><td>Choose tests and swap</td><td>Question 3. Partners do exactly what is written, even when it is silly.</td></tr>
<tr><td>35-44</td><td>First program</td><td>Live-code notebook section 6. Students do Questions 4 and 5.</td></tr>
<tr><td>44-50</td><td>Review and hand in</td><td>Question 6, then students photograph and return their sheets.</td></tr></table>
<div class="call howto"><b>If time is short:</b> stop after Question 4 and leave Question 5 for the start of Class 2.</div>
<div class="call break"><b>The moment to aim for.</b> In puzzle 1, move "If cards are left, go back..." up to second place. The plan now compares only one card, but it still says 9 for the five-card pile, because the 9 happens to come second. Ask: "It gave the right answer. Is it right?" Then switch to "Highest card is last" and watch it fail.</div>
<p><b>Correct orders</b></p>
<ul><li><b>Puzzle 1:</b> look, turn, compare, go back if cards are left, say. It still gets stuck on one card, which is the point.</li>
<li><b>Puzzle 2:</b> look, check, turn, compare, go back, say. It handles every pile except an empty one.</li>
<li><b>No cards:</b> no plan can fix this alone, because the problem never says what the answer should be. Someone has to decide.</li></ul>
<div class="pb"></div>'''
open("Week 01/Class-1-Activity.html","w").write(page("CS/DS 1100: In-Class Activity 1",ica(False)))
open("Week 01/Class-1-KEY-Instructor-Only.html","w").write(page("CS/DS 1100: Class 1 instructor guide and key",guide+ica(True)))
