football_quiz_data = [
    {
        "question": "Who won the FIFA World Cup in 2018?",
        "options": ["Germany", "Brazil", "France", "Argentina"],
        "answer": "France"
    },
    {
        "question": "Which football club does Cristiano Ronaldo currently play for (as of 2023)?",
        "options": ["Real Madrid", "Juventus", "Manchester United", "Al Nassr"],
        "answer": "Al Nassr"
    },
    {
        "question": "Who holds the record for the most goals scored in a single Premier League season?",
        "options": ["Mohamed Salah", "Alan Shearer", "Erling Haaland", "Harry Kane"],
        "answer": "Erling Haaland"
    },
    {
        "question": "Which country has won the most FIFA World Cup titles?",
        "options": ["Germany", "Brazil", "Argentina", "Italy"],
        "answer": "Brazil"
    },
    {
        "question": "Who is known as the 'Egyptian King' in football?",
        "options": ["Mohamed Salah", "Trezeguet", "Ahmed Hegazi", "Mahmoud Hassan"],
        "answer": "Mohamed Salah"
    },
    {
        "question": "Which club is known as 'The Red Devils'?",
        "options": ["Manchester City", "Manchester United", "Liverpool", "Arsenal"],
        "answer": "Manchester United"
    },
    {
        "question": "Who is the all-time top scorer for Barcelona?",
        "options": ["Luis Suárez", "Lionel Messi", "Samuel Eto'o", "César Rodríguez"],
        "answer": "Lionel Messi"
    },
    {
        "question": "Which country hosted the 2022 FIFA World Cup?",
        "options": ["Russia", "Qatar", "France", "Brazil"],
        "answer": "Qatar"
    },
    {
        "question": "Which footballer won the Ballon d'Or in 2021?",
        "options": ["Lionel Messi", "Robert Lewandowski", "Cristiano Ronaldo", "Karim Benzema"],
        "answer": "Lionel Messi"
    },
    {
        "question": "Which team won the UEFA Champions League in 2021?",
        "options": ["Chelsea", "Bayern Munich", "Manchester City", "Paris Saint-Germain"],
        "answer": "Chelsea"
    }
]
score=0
print("==========Rules===========")
print("One(1) Point for Correct Answer and -ve 0.10 for every Wrong Answer ")
print("Let's Play ")
for question in football_quiz_data:
    print("Question", question["question"])
    
    for i, option in enumerate (question ["options"],1):
        print(f"{i}. {option}")
        
        
    choose=int(input("Enter a option you think that is correct : "))
    
    correct = question["answer"]
    
    selected_answer=question["options"][int(choose)-1]
    
    if correct==selected_answer :
        print("Your Thinking is Correct  ")
        score +=1
    else :
        print("Your answer is wrong :(  mate  ")
        print("Correct Answer is ",correct)
        score -=.10
print("Your Final Score is ",score)
    
    