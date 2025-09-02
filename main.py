import speech_recognition as sr   # Import the speech recognition library

while True:   # Run the program continuously until "bye" is spoken

    r = sr.Recognizer()   # Create a recognizer object
    with sr.Microphone() as source:   # Use the microphone as input source
        print("Listening...") # Added for clarity
        audio = r.listen(source)      # Listen to the user's voice

        try:
            filename = "draft.txt"   # File name where text will be saved
            f = open(filename, "a+") # Open file in append mode

            recognized_text = r.recognize_google(audio)  # Convert speech to text
            print(recognized_text)    # Print the recognized text

            remainder = recognized_text.split()  # Split text into words
            while remainder:   # Keep writing words in groups of 5 per line
                line, remainder = remainder[:5], remainder[5:]
                f.write(' '.join(line) + "\n")   # Write 5 words per line in file

            if recognized_text == 'bye':   # If user says "bye", stop program
                break

        except sr.UnknownValueError:   # If speech not recognized
            print("Google could not understand audio")

        except sr.RequestError as e:   # If there is an error from Google API
            print("Google error: {0}".format(e))
