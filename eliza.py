
import re
import random

class CustomEliza:
    def __init__(self):
        # ============================================
        # MODIFY THESE RULES (5+ required)
        # ============================================
        
        self.rules = [
            # 1. GREETING
            (r'Cordial greetins|hi|hey', [
                "Cordial greertings! How are you feeling today?",
                "Hi there! What's on your mind?",
                "Hey! How can I help you?"
            ]),
            
            # 2. NAME
            (r'my name is (.*)', [
                "It is a delight to meet you, $1. How are you doing?",
                "Hello $1! What brings you here today?"
            ]),
            
            # 3. FEELINGS
            
            (r'i feel (.*)', [
                "Why do you feel $1?",
                "How long have you been feeling $1?",
                "What makes you feel $1?"
            ]),
            
            # 4. TIRED/STRESSED (handles assignment prompts)
            (r'i am (tired|stressed|exhausted)', [
                "Why are you $1? Is it because of exams?",
                "Being $1 is tough. Tell me more.",
                "Have you tried getting more rest?"
            ]),
            
            # 5. FAMILY
            (r'my (mother|father|mom|dad) is (.*)', [
                "How do you feel about your $1 being $2?",
                "Tell me more about your $1.",
                "Does your $1 affect you often?"
            ]),
            
            # 6. NEED
            (r'i need (.*)', [
                "Why do you need $1?",
                "Would getting $1 make you feel better?",
                "What if you never get $1?"
            ]),
            
            # 7. BECAUSE
            (r'because (.*)', [
                "Is that the only reason?",
                "What other reasons might there be?",
                "Does that fully explain it?"
            ]),
            
            # 8. EXAMS (bonus rule for assignment context)
            (r'(.*) exams?', [
                "Exams can be stressful. How are you coping?",
                "Tell me more about these exams.",
                "Are you well prepared for your exams?"
            ]),
            
            # 9. QUIT
            (r'quit', [
                "Goodbye! Take care of yourself.",
                "Stay well!"
            ]),
        ]
        
        # Reflections: swap I/me/my → you/your
        self.reflections = {
            "i": "you",
            "me": "you",
            "my": "your",
            "am": "are",
            "i'm": "you're",
            "was": "were",
            "i'd": "you would",
            "i've": "you have",
            "i'll": "you will"
        }
    
    def reflect(self, text):
        """Convert first-person to second-person"""
        words = text.lower().split()
        reflected = [self.reflections.get(w, w) for w in words]
        return " ".join(reflected)
    
    def respond(self, user_input):
        user_input = user_input.lower().strip()
        
        for pattern, responses in self.rules:
            match = re.search(pattern, user_input)
            if match:
                response = random.choice(responses)
                # Replace $1, $2 with captured groups
                for i, group in enumerate(match.groups(), 1):
                    reflected_group = self.reflect(group)
                    response = response.replace(f"${i}", reflected_group)
                return response
        
        # Default fallback response
        return "Tell me more about that."
    
    def converse(self):
        """Interactive chat loop"""
        while True:
            user = input("> ")
            if user.lower() == "quit":
                print("Goodbye!")
                break
            print(self.respond(user))


# ============================================
# REQUIRED: Function for chat_comparison.py
# ============================================

def get_eliza_response(user_input: str) -> str:
    """This function is called by chat_comparison.py"""
    bot = CustomEliza()
    return bot.respond(user_input)


# ============================================
# MAIN: Run standalone
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("CUSTOM ELIZA Chatbot")
    print("Modified with 9 custom rules")
    print("=" * 50)
    print("Type 'quit' to stop.\n")
    
    bot = CustomEliza()
    bot.converse()