import nltk
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
import re
import json

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

class RegistrationAssistant:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.user_data = {}

    def extract_email(self, text):
        match = re.search(r'[\\w\\.-]+@[\\w\\.-]+', text)
        return match.group() if match else None

    def chat(self):
        print('🤖 Welcome to AI Registration Assistant')
        print('Type "exit" to quit\\n')

        name = input('Enter your name: ')
        email = input('Enter your email: ')
        field = input('Enter your field of study: ')
        experience = input('Enter your experience level: ')

        self.user_data = {
            'name': name,
            'email': email,
            'field': field,
            'experience': experience
        }

        with open('registrations.json', 'w') as f:
            json.dump(self.user_data, f, indent=4)

        print('\\n✅ Registration Successful!')
        print(json.dumps(self.user_data, indent=4))

        while True:
            user = input('\\nYou: ').lower()

            if user == 'exit':
                print('Assistant: Goodbye!')
                break
            elif 'internship' in user:
                print('Assistant: This is a free online AI & Data Science internship.')
            elif 'certificate' in user:
                print('Assistant: Certificate will be issued after successful completion.')
            elif 'help' in user:
                print('Assistant: I can help with registration, eligibility, and internship details.')
            else:
                print('Assistant: I understood your query. Please provide more details.')

assistant = RegistrationAssistant()
assistant.chat()