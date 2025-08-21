quiz_data = [
    {
        "question": "Who holds the record for the most runs in a single World Cup?",
        "options": ["Sachin Tendulkar", "Ricky Ponting", "Matthew Hayden", "Brian Lara"],
        "answer": "Sachin Tendulkar"
    },
    {
        "question": "Which country hosted the first-ever Cricket World Cup?",
        "options": ["India", "England", "Australia", "South Africa"],
        "answer": "England"
    },
    {
        "question": "What is the maximum number of overs in a standard T20 match?",
        "options": ["20", "25", "30", "50"],
        "answer": "20"
    },
    {
        "question": "Who is known as the 'Master Blaster' in cricket?",
        "options": ["Sachin Tendulkar", "Shane Warne", "Virat Kohli", "MS Dhoni"],
        "answer": "Sachin Tendulkar"
    },
    {
        "question": "Which bowler has the most wickets in ODI cricket?",
        "options": ["Shane Warne", "Muttiah Muralitharan", "Wasim Akram", "Anil Kumble"],
        "answer": "Muttiah Muralitharan"
    },
    {
        "question": "Who holds the record for the highest individual score in a T20I match?",
        "options": ["Chris Gayle", "Brendon McCullum", "David Warner", "Eoin Morgan"],
        "answer": "Chris Gayle"
    },
    {
        "question": "Which country won the ICC Cricket World Cup in 2019?",
        "options": ["India", "New Zealand", "Australia", "England"],
        "answer": "England"
    },
    {
        "question": "What is the term used for a ball that bounces twice before reaching the batsman?",
        "options": ["No-ball", "Wide", "Full toss", "Double bounce"],
        "answer": "Double bounce"
    },
    {
        "question": "Who has scored the most runs in Test cricket?",
        "options": ["Sachin Tendulkar", "Ricky Ponting", "Jacques Kallis", "Brian Lara"],
        "answer": "Sachin Tendulkar"
    },
    {
        "question": "Which team won the first ICC T20 World Cup in 2007?",
        "options": ["India", "Pakistan", "Sri Lanka", "Australia"],
        "answer": "India"
    }
]
score=0
for question in quiz_data:
    print("Question:", question["question"])
     
    for i, option in enumerate(question["options"], 1):
        print(f"{i}.{option}")
    
    user_answer=input("Enter your answer : ")
    
    
    
    correct_answer = question["answer"]
    selected_answer = question["options"][int(user_answer) - 1]  
    if correct_answer==selected_answer:
     print("Correct Answer : ")
     score +=1
    else:
        print("Wrong answer : ")
print("Your Final Score is ",score)

