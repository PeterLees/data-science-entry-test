prompt_a = """
I am a marketing manager at a retail company and we have just finished
a three-month campaign. My team has collected customer feedback through
an online survey and we now have about 500 responses stored in a
spreadsheet. Each response includes the customer's age group, the
product they purchased, their satisfaction rating from 1 to 5, and a
short written comment. I need to present the findings to our CEO next
Friday in a way that is easy to understand. Can you analyse this data
for me, highlight which age groups and products have the lowest
satisfaction scores, identify the most common complaints from the
written comments, and summarise everything in a short paragraph I can
use as an executive summary?
"""

prompt_b = """
Role: You are a data analyst helping a retail marketing team.
Task: Analyse customer survey data from a 3-month campaign.
Data: 500 responses containing age group, product purchased,
satisfaction rating (1-5), and written comments.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the most common themes from the written comments.
3. Summarise findings in an executive summary paragraph.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise and free of technical jargon.
"""


# Task 1
# Read both prompts above carefully, then answer the questions below as comments.

# Q8a: Which prompt do you think will get a better response from an AI?
# My answer: Prompt B will get a better response from an AI.

# Q8b: Give TWO reasons to support your choice.
# My answer (Reason 1): Prompt B clearly assigns a role ("data analyst") and
# breaks the task into numbered, sequential steps. This structure makes it easy
# for the AI to follow each instruction and produce a complete, well-organised
# response without missing any requirement.
# My answer (Reason 2): Prompt B explicitly states the audience (CEO) and the
# constraints (concise, no technical jargon). By separating Role, Task, Data,
# Steps, Audience, and Constraints, the AI receives unambiguous guidance and
# can tailor the tone and depth of the output accordingly.

# Q8c: What is ONE strength of the prompt you did NOT choose?
# My answer: Prompt A provides rich real-world context and a natural narrative
# (the three-month campaign, the spreadsheet, the upcoming CEO meeting on
# Friday), which helps the AI understand the human motivation behind the
# request and respond with more empathetic, business-aware framing.


# Task 2
# Rewrite either prompt by borrowing ONE element from the other
# to make it stronger. Explain what you borrowed and why.
# My answer:
# I borrowed the rich background context from Prompt A and added it
# to Prompt B's structured format. The original Prompt B is efficient but
# slightly impersonal; adding real-world context helps the AI understand the
# stakes (a CEO presentation after a three-month campaign) so it can prioritise
# the most business-relevant insights. The structure of Prompt B is preserved
# so the response remains easy to follow.

prompt_b_improved = """
Context: Our retail company has just completed a three-month marketing
campaign. The marketing team collected ~500 customer survey responses,
and the findings must be presented to the CEO next Friday.

Role: You are a data analyst helping a retail marketing team.
Task: Analyse customer survey data from the 3-month campaign.
Data: 500 responses containing age group, product purchased,
satisfaction rating (1-5), and written comments.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the most common themes/complaints from the written comments.
3. Summarise findings in an executive summary paragraph the marketing
   manager can use directly in the CEO presentation.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise (under 150 words) and free of
technical jargon.
"""
