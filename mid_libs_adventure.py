print ("Welcome to Mad Libs Adventure!")
print("Let's create a silly story. Please provide the words below.")
adjective1 = input(" enter an Adjective: ")
adjective2 = input(" enter another Adjective: ")
animal = input(" enter an Animal example lion monkey: ").lower()
verb = input("Enter a verb (ending in -ing): ")
adjective3 = input("Enter one last adjective: ")

story = f"On a beautiful {adjective1} day, I went to the zoo. I saw a funny {adjective2} {animal} {verb} in its enclosure."

if animal in ["lion", "tiger", "monkey"]:
    story += " It let out a mighty ROAR!"
elif animal in ["monkey", "gorilla", "chimp"]:
    story += " It was swinging from the trees and eating a banana!"
else:
    story += " It was just staring at me blankly."
    # Add the final sentence to the story
story += f"\nWhat a wild and {adjective3} experience!"
# --- Display the Final Story ---
print("\n--- Here is your story! ---")
print(story)