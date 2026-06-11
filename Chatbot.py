import spacy
nlp=spacy.load('en_core_web_sm')
import datetime
import random
Jokes = [
"Why do programmers prefer dark mode? Because light attracts bugs! ",
"Why did the computer go to the doctor? Because it had a virus! ",
"What do you call a bear with no teeth? A gummy bear! ",
"Why can't your nose be 12 inches long? Because then it would be a foot! ",
]
Motivations = [
"Believe in yourself! You are capable of amazing things! ",
"Every expert was once a beginner. Keep going! ",
"Hard work beats talent when talent doesn't work hard! ",
"You are stronger than you think! ",
]
def getresponse(userinput):
    text=userinput.lower().strip()
    if text in ["bye", "goodbye", "exit", "quit", "see you", "cya", "tata"]:
        return "EXIT"
    elif text in ["hi", "hello", "hey", "howdy", "hii", "helo", "sup", "yo"]:
        return "Hello there! How can I help you today? (type 'help' for commands)"
    elif text in ["good morning", "morning", "gm"]:
        return "Good morning! Hope your day is amazing!"
    elif text in ["good afternoon", "afternoon"]:
        return "Good afternoon! How's your day going?"
    elif text in ["good evening", "evening"]:
        return "Good evening! Hope you had a great day!"
    elif text in ["good night", "goodnight", "gn"]:
        return "Good night! Sweet dreams!"
    elif text in ["how are you", "how are you?", "how r u", "how do you do", "hru"]:
        return "I'm doing awesome, thanks for asking! What about you?"
    elif text in ["i am fine", "i'm fine", "good", "i am good", "fine", "not bad", "alright"]:
        return "Great to hear that! How can I assist you?"
    elif text in ["i am sad", "i'm sad", "i feel bad", "not good", "not well"]:
        return "Aww, I'm sorry to hear that Here's a motivation for you:\n " + random.choice(Motivations)
    elif text in ["what is your name", "what's your name", "who are you", "your name"]:
        return "I'm Alex"
    elif text in ["who made you", "who created you", "who built you"]:
        return "A Python programmer Sufyan created me!"
    elif text in ["how old are you", "what is your age", "your age"]:
        return "I was born the moment this script ran! So I'm just a few seconds old "
    elif text in ["are you human", "are you a robot", "are you real", "are you ai"]:
        return "I'm a bot! 100% made of if-else statements and Python code."
    elif "time" in text:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"The current time is {now}"
    elif "date" in text:
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        return f"Today is {today}"
    elif "weather" in text:
        return "I can't check live weather yet! Try Google for that. I'm just rule-based!"
    elif "joke" in text or "funny" in text or "laugh" in text:
        return " Here's one:\n " + random.choice(Jokes)
    elif "motivat" in text or "inspire" in text or "quote" in text:
        return " Here you go:\n " + random.choice(Motivations)
    elif text in ["thanks", "thank you", "thx", "ty", "thankyou"]:
        return "You're welcome! Anything else I can help with?"
    elif text in ["help", "commands", "what can you do", "options"]:
        return """
Here's what I understand:
Greetings ! hi, hello, good morning, good night
Mood ! how are you, i am fine, i am sad
About me ! who are you, who made you, are you human
Time / Date ! what's the time, what's the date
Jokes ! tell me a joke, say something funny
Motivation ! motivate me, give me a quote
Weather ! what's the weather
Thanks ! thanks, thank you
Exit ! bye, exit, quit
"""
    else:
        return "Hmm, I didn't get that. Type 'help' to see what I can do!"
def main():
    print('WELCOME TO CHATBOT! ')
    while True:
        userinput=input('\n YOU:')
        if not userinput.strip():
            continue
        response=getresponse(userinput)
        if response == "EXIT": 
            print("Bot : Goodbye! Have a wonderful day!")
            break
        print("Bot:", response)
if __name__ == '__main__':
    main()

    



 




 

 

    


 

 



 

 

 



